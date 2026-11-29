// Pico 2 parallel MIDI prototype. MIT; see LICENSE.
// Hardware captures bytes on the trailing edge of /STROBE and raises BUSY.
// Polling that latch is sufficient for this first revision; no PIO required.
#include <cstdint>
#include "pico/stdlib.h"
#include "hardware/uart.h"
#include "hardware/regs/uart.h"

constexpr unsigned BUSY=10, CLR=11, PRE=12, RET0=13, RET1=14, VALID=15, LED=16;
constexpr uint32_t DATA_MASK=0xffu<<2, RETURN_MASK=7u<<13;
// Existing playback engine's nonblocking Arduino-like TX adapter.
// RP2350 UART FIFO is 32 bytes. Return 63 only when FIFO empty, otherwise 0.
// This conservative policy keeps clock/stop latency bounded (one byte queued).
struct MidiTx {
    int availableForWrite() const {
        return (uart_get_hw(uart0)->fr & UART_UARTFR_TXFE_BITS) ? 63 : 0;
    }
    void write(uint8_t b) const { uart_get_hw(uart0)->dr=b; }
} Serial;
#include "midi_engine.h"

// Input is captured independently, but the host may retrieve it only when idle.
// No timestamps or external clock slave in v0.1. Query flags before recording.
static constexpr uint16_t RXCAP=4096;
static uint8_t rx[RXCAP];
static uint16_t rh=0, rt=0, rc=0;
static bool rxLost=false;
static uint8_t cmd=0, response=0, pairIndex=0;
static bool responseValid=false;
static void returnPair(){
    unsigned v=responseValid ? ((response>>(pairIndex*2))&3u)|4u : 0;
    gpio_put_masked(RETURN_MASK,v<<13);
}
static void reply(uint8_t v, bool valid=true){response=v;pairIndex=0;responseValid=valid;returnPair();}
static void collectMidi(){
    // Drain up to 16 UART bytes per pass; detect framing/overrun flags on DR.
    for(unsigned i=0;i<16&&uart_is_readable(uart0);++i){
        uint32_t d=uart_get_hw(uart0)->dr;
        if(d&0xf00u){rxLost=true;uart_get_hw(uart0)->rsr=0;continue;}
        if(rc==RXCAP){rxLost=true;continue;}
        rx[rh]=uint8_t(d);rh=(rh+1)&(RXCAP-1);++rc;
    }
}
static void hostByte(uint8_t b,uint32_t now){
    // F4 is a parallel-only diagnostic command prefix, reserved in idle RAW.
    // A real F6/FC inside normal playback is still handled by the engine.
    if(cmd==2){cmd=0;reply(b);return;} // echo literal, including F4/F6/FC
    if(cmd==1){cmd=0;
        switch(b){
        case 0:cmd=2;reply(0,false);break;
        case 1:if(rc){uint8_t v=rx[rt];rt=(rt+1)&(RXCAP-1);--rc;reply(v);}else reply(0,false);break;
        case 2:if(responseValid&&pairIndex<3){++pairIndex;returnPair();}else reply(0,false);break;
        case 3:reply((rc?1:0)|(rxLost?2:0));break;
        case 4:rh=rt=rc=0;rxLost=false;reply(0);break;
        default:reply(0,false);break;
        }return;
    }
    if(b==0xf4&&state==RAW&&!count&&!panic){cmd=1;return;}
    reply(0,false);receive(b,now);
}
static void clearBusy(){
    // /PRE remains high. The asynchronous clear pulse is shorter than a Z80
    // I/O instruction; no host may issue OUT until BUSY is observed low.
    gpio_put(CLR,0);busy_wait_at_least_cycles(16);gpio_put(CLR,1);
}
int main(){
    // External bias holds /PRE low and /CLR high until GPIOs are configured.
    // Set latches before enabling outputs; release preset before clearing.
    gpio_init(CLR);gpio_put(CLR,1);gpio_set_dir(CLR,GPIO_OUT);
    gpio_init(PRE);gpio_put(PRE,0);gpio_set_dir(PRE,GPIO_OUT);
    for(unsigned pin=2;pin<=BUSY;pin++){gpio_init(pin);gpio_set_dir(pin,GPIO_IN);}
    for(unsigned pin=RET0;pin<=LED;pin++){gpio_init(pin);gpio_put(pin,0);gpio_set_dir(pin,GPIO_OUT);}
    uart_init(uart0,31250);uart_set_format(uart0,8,1,UART_PARITY_NONE);uart_set_fifo_enabled(uart0,true);
    gpio_set_function(0,GPIO_FUNC_UART);gpio_set_function(1,GPIO_FUNC_UART);
    gpio_put(PRE,1);clearBusy();
    bool accepted=false;
    while(true){
        uint32_t now=time_us_32();
        collectMidi();
        service(now);
        // Hold BUSY until the byte has been consumed; keep spare room for a
        // complete frame. Host is paced by LDOS, so long stalls are faults.
        if(gpio_get(BUSY)){
            if(!accepted){
                uint8_t b=uint8_t((gpio_get_all()&DATA_MASK)>>2);
                hostByte(b,now);accepted=true;
            }
            if(count<CAP-256||state==FAULT){clearBusy();accepted=false;}
        }
        now=time_us_32();
        if((state==STREAM||startPending)&&due(now,lastInput+2000000UL))fail();
        gpio_put(LED,state==FAULT||((state==STREAM||state==DRAIN)&&((now>>18)&1)));
        tight_loop_contents();
    }
}
