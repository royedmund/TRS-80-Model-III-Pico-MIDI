#!/usr/bin/env python3
"""Deterministic top-view breadboard drawings and wiring list. No CAD autorouting.
Named nets in the drawings are electrically joined using jumper wires listed in
WIRING.csv. Rows refer to 63-strip 830-point breadboards; adapters must expose
standard DIP pin numbering or the labeled pins as described in INTERFACE.md.
"""
from pathlib import Path
from collections import defaultdict
import csv, math, html
P=Path(__file__).parent
pins={}; parts={}; nets=defaultdict(list)
# row strip ID: A/B board, row 1..63, a-e upper or f-j lower.
def pin(ref,n,board,row,hole,net):
 k=f'{ref}.{n}'; assert k not in pins; pins[k]=(board,row,hole,net);nets[net].append(k)
def dip(ref,board,start,n,label,values,reverse=False):
 parts[ref]=(board,start,n//2,label,'dipR' if reverse else 'dip')
 for i in range(1,n+1):
  h=n//2
  if reverse: row=start+(h-i if i<=h else i-h-1); hole='e' if i<=h else 'f'
  else: row=start+(i-1 if i<=h else n-i); hole='f' if i<=h else 'e'
  pin(ref,i,board,row,hole,values.get(i,f'NC_{ref}_{i}'))
def module(ref,board,start,label,values):
 parts[ref]=(board,start,5,label,'module')
 for i in range(1,6):pin(ref,i,board,start+i-1,'h',values.get(i,f'NC_{ref}_{i}'))
# Standard DIP numbering; U2 notch on RIGHT for convenient data flow.
dip('U2','A',4,20,'LVC574A',{1:'GND',10:'GND',11:'CLK',20:'3V3',**{i+2:f'D{i}' for i in range(8)},**{19-i:f'Q{i}' for i in range(8)}},True)
module('U4','A',16,'LVC1G17',{2:'STROBE',3:'GND',4:'CLK',5:'3V3'})
dip('U3','A',23,14,'LVC74A',{1:'CLR',2:'3V3',3:'CLK',4:'PRE',5:'BUSY_Q',7:'GND',10:'3V3',11:'GND',12:'GND',13:'3V3',14:'3V3'})
dip('U5','A',34,14,'AHCT125',{1:'GND',2:'BUSY_Q',3:'BUSY',4:'GND',5:'RET0',6:'PAPER',7:'GND',8:'SELECT',9:'RET1',10:'GND',11:'FAULT',12:'VALID',13:'GND',14:'5V'})
# breakout header strip A upper rows 47..59; labels follow physical host contact number.
parts['J1']=('A',46,14,'Printer breakout','header')
for r,(n,net) in enumerate([(1,'STROBE'),*[(3+2*i,f'D{i}') for i in range(8)],(21,'BUSY'),(23,'PAPER'),(25,'SELECT'),(28,'FAULT'),(2,'GND')],46):pin('J1',n,'A',r,'b',net)
# Pico USB LEFT, physical pins 1..20 lower h; 40..21 upper c.
parts['U1']=('B',4,20,'Pico 2 / USB left','pico')
vals={1:'TX3',2:'RX3',3:'GND',4:'Q0',5:'Q1',6:'Q2',7:'Q3',8:'GND',9:'Q4',10:'Q5',11:'Q6',12:'Q7',13:'GND',14:'BUSY_Q',15:'CLR',16:'PRE',17:'RET0',18:'GND',19:'RET1',20:'VALID',21:'LED_DRV',23:'GND',28:'GND',33:'GND',36:'3V3',38:'GND',40:'5V'}
for i in range(1,41):pin('U1',i,'B',4+i-1 if i<=20 else 4+40-i,'h' if i<=20 else 'c',vals.get(i,f'NC_U1_{i}'))
dip('U6','B',31,14,'AHCT125',{1:'GND',2:'TX3',3:'TX5',4:'5V',5:'GND',7:'GND',9:'GND',10:'5V',12:'GND',13:'5V',14:'5V'})
module('U7','B',40,'LVC1G17',{2:'RX5',3:'GND',4:'RX3',5:'3V3'})
dip('U8','B',50,8,'6N137',{2:'ISO_A',3:'ISO_K',5:'GND',6:'RX5',7:'5V',8:'5V'})
# DIN screw terminals on breakout: real DIN pin numbers, not assumed physical order.
parts['J3']=('B',57,3,'DIN OUT','header');parts['J4']=('B',57,3,'DIN IN','headerlower')
for r,(n,net) in enumerate([(4,'OUT4'),(5,'OUT5'),(2,'GND')],57):pin('J3',n,'B',r,'b',net)
for r,(n,net) in enumerate([(4,'IN4'),(5,'ISO_K'),(2,'ISO_SHIELD')],57):pin('J4',n,'B',r,'i',net)
# Discrete components across spare strips. Lead labels explicitly named.
discrete=[]
def comp(ref,board,r1,r2,hole,v,net1,net2,kind='resistor'):
 discrete.append((ref,board,r1,r2,hole,v,kind));pin(ref,1,board,r1,hole,net1);pin(ref,2,board,r2,hole,net2)
# Keep isolated DIN input on B lower, separate from common rails.
comp('R1','B',25,28,'a','220R','5V','OUT4')
comp('R2','B',25,28,'j','220R','TX5','OUT5')
comp('R3','B',46,49,'j','220R','IN4','ISO_A')
comp('R4','B',30,33,'a','330R','LED_DRV','LED_A') # R4 uses rows 30 & 33; 33 occupied by U6 upper! relocate below
# Reassign R4 to free strip pair on A upper. LED on A upper too, via long signal from B.
for k in ['R4.1','R4.2']:
 net=pins[k][3];nets[net].remove(k);del pins[k]
discrete.pop();comp('R4','A',14,17,'a','330R','LED_DRV','LED_A');comp('LED1','A',18,19,'a','blue LED','LED_A','GND','led')
comp('R5','B',46,49,'a','1k','5V','RX5')
# Bias resistors on unused A strips; top and bottom are independent.
comp('R6','A',20,22,'a','10k','CLR','3V3')
comp('R7','A',43,45,'j','10k','PRE','GND')
comp('R8','A',30,32,'a','10k','RET0','GND')
comp('R9','A',30,32,'j','10k','RET1','GND')
comp('R10','A',41,44,'a','10k','VALID','GND')
comp('R11','B',40,43,'a','10k','TX3','3V3')
comp('R12','A',46,49,'j','10k','STROBE','3V3')
# Antiparallel diode across the isolated LED via its own strip nodes.
comp('D1','B',54,56,'j','1N4148','ISO_K','ISO_A','diode')
# Decouplers go directly between respective IC supply/GND strips (or separate
# rail-connected nodes if those strips are opposite sides). Use marked holes.
# These are pin-to-pin component leads, not shorting jumpers.
caps=[]
for i,(ref,vcc,gnd) in enumerate([('U2',20,10),('U3',14,7),('U4',5,3),('U5',14,7),('U6',14,7),('U7',5,3),('U8',8,5)],1):
 caps.append((f'C{i}',f'{ref}.{vcc}',f'{ref}.{gnd}','100nF'))
# Validate: breadboard strip connectivity must never short two distinct nets.
strips=defaultdict(list)
for k,(b,r,h,n) in pins.items():strips[(b,r,'upper' if h<'f' else 'lower')].append((k,n))
for s,v in strips.items():
 if len(set(n for k,n in v))>1:raise ValueError(f'Strip collision {s}: {v}')
# Endpoints and net labels. NC pins stay floating, shield stays isolated.
def loc(k):
 b,r,h,n=pins[k];return f'{b}:{h}{r}'
with (P/'WIRING.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['Net','Endpoint 1','Hole 1','Endpoint 2','Hole 2','Instruction'])
 for n,ks in sorted(nets.items()):
  if n.startswith('NC_') or n=='ISO_SHIELD':continue
  if n in ('5V','3V3','GND'):
   for k in ks:w.writerow([n,k,loc(k),f'{pins[k][0]} rail {n}','rail','Use a free hole on the same strip as the component lead'])
  else:
   for k in ks[1:]:w.writerow([n,ks[0],loc(ks[0]),k,loc(k),'Jumper between free holes on the specified strips'])
 for c,a,b,v in caps:w.writerow([c,a,loc(a),b,loc(b),f'Install {v} capacitor between these strips; not a jumper'])
 w.writerow(['5V','A +5V rail','','B +5V rail','','Link rails and bridge any split'])
 w.writerow(['3V3','A +3V3 rail','','B +3V3 rail','','Link rails and bridge any split'])
 w.writerow(['GND','A all GND rails','','B all GND rails','','Link all ground rails and bridge any split'])
 w.writerow(['GND','J1 ground contacts','','A GND rail','','Connect all documented ground contacts with ribbon breakout'])
with (P/'PLACEMENT.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['Component pin','Board','Hole','Net']);w.writerows((k,b,f'{h}{r}',n) for k,(b,r,h,n) in pins.items())
# SVG geometry. 63 numbered strips; actual pin pitch consistent in both axes.
W=1700; H=1380; pitch=24; x0=84; ys={'A':260,'B':850}
color={'5V':'#c83737','3V3':'#d97706','GND':'#303846','CLK':'#9956bf','STROBE':'#9956bf','BUSY_Q':'#cc5b18','BUSY':'#cc5b18','CLR':'#cc5b18','PRE':'#cc5b18','RET0':'#147ba8','RET1':'#147ba8','VALID':'#147ba8','PAPER':'#147ba8','SELECT':'#147ba8','FAULT':'#147ba8','TX3':'#006e52','TX5':'#006e52','RX3':'#117ac0','RX5':'#117ac0','ISO_A':'#783bad','ISO_K':'#783bad','IN4':'#783bad','OUT4':'#006e52','OUT5':'#006e52','LED_DRV':'#225ab9','LED_A':'#225ab9'}
buscols=['#7446ac','#2264bd','#0090aa','#118257','#7a8d24','#be8118','#bb522e','#bc3977']
for i in range(8):color[f'D{i}']=color[f'Q{i}']=buscols[i]
def xml(s):return html.escape(str(s))
def X(r):return x0+(r-1)*pitch
def Y(b,h):return ys[b]+{'a':0,'b':1,'c':2,'d':3,'e':4,'f':7,'g':8,'h':9,'i':10,'j':11}[h]*pitch
def xy(k):b,r,h,n=pins[k];return X(r),Y(b,h)
def text(x,y,s,size=16,fill='#162438',anchor='start',weight='normal'):
 return f'<text x="{x}" y="{y}" font-family="DejaVu Sans,Arial,sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{fill}">{xml(s)}</text>'
def rect(x,y,w,h,fill,stroke='#c3cbd4',rx=5):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}"/>'
def line(points,c,w=3,dash=''):
 return '<polyline points="'+' '.join(f'{x},{y}' for x,y in points)+f'" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def board(b):
 y=ys[b];s=[rect(x0-37,y-91,1565,420,'#f1f3f5','#aab4c2',12),rect(x0-20,y+5*pitch,1530,2*pitch,'#dce3e8','#cbd5df',0)]
 for r in range(1,64):
  x=X(r)
  if r%5==0 or r==1 or r==63:s.append(text(x,y-10,r,10,'#546478','middle'))
  for h in 'abcdefghij':s.append(f'<circle cx="{x}" cy="{Y(b,h)}" r="3.1" fill="#919da9"/>')
 for h in 'abcdefghij':s.append(text(x0-23,Y(b,h)+4,h,12,'#48576a','middle'))
 for ry,n,c in [(y-68,'3V3','#d97706'),(y-42,'GND','#303846'),(y+285,'5V','#c83737'),(y+309,'GND','#303846')]:
  s.append(line([(x0,ry),(X(63),ry)],c,2));s.append(text(x0-42,ry+5,n,11,c,'middle','bold'))
  for r in range(1,64):s.append(f'<circle cx="{X(r)}" cy="{ry}" r="2.6" fill="{c}"/>')
 return ''.join(s)
def draw_part(ref):
 b,r,n,label,kind=parts[ref];y=ys[b];x=X(r);w=(n-1)*pitch
 if kind in ('dip','dipR'):
  s=rect(x-9,y+4*pitch-9,w+18,3*pitch+18,'#263442','#1e2937',5)
  notch=x-9 if kind=='dip' else x+w+9
  s+=f'<circle cx="{notch}" cy="{y+5.5*pitch}" r="10" fill="#f1f3f5"/>'
  s+=text(x+w/2,y+5.5*pitch-2,ref,14,'#fff','middle','bold')+text(x+w/2,y+5.5*pitch+15,label,13,'#fff','middle')
 elif kind=='pico':
  s=rect(x-15,y+2*pitch-12,w+30,7*pitch+24,'#247c58','#135c3d',6)
  s+=rect(x-27,y+5.5*pitch-17,45,34,'#b7c2cd','#77899a',3)+text(x+w/2,y+5.5*pitch-5,'U1 • Raspberry Pi Pico 2',22,'#fff','middle','bold')+text(x+w/2,y+5.5*pitch+18,'USB LEFT  •  RP2350',14,'#d4eee3','middle')
 elif kind=='module':
  s=rect(x-10,y+8*pitch-8,w+20,2*pitch+16,'#496b81','#304d60',4)+text(x+w/2,y+8*pitch+12,ref+' '+label,11,'#fff','middle','bold')
 else:
  h='i' if kind=='headerlower' else 'b'; ry=Y(b,h)
  s=rect(x-10,ry-15,w+20,30,'#dfe7ec','#71869a',3)+text(x+w/2,ry-20,ref+' '+label,12,'#25384c','middle','bold')
 for k,(bb,rr,hh,net) in pins.items():
  if k.split('.')[0]!=ref:continue
  xx,yy=xy(k); s+=f'<circle cx="{xx}" cy="{yy}" r="6" fill="#e2c17c" stroke="#735a28"/>'
  num=k.split('.')[1];
  if kind not in ('header','headerlower'):
   dy=-12 if hh<'f' else 17;s+=text(xx,yy+dy,num,10,'#2d3c4b','middle','bold')
  else:s+=text(xx,yy+4,num,9,'#28384a','middle','bold')
 return s
def draw_discrete(d):
 ref,b,r1,r2,h,v,kind=d;x1,x2=X(r1),X(r2);y=Y(b,h);c='#a8834b'
 if kind=='led':s=line([(x1,y),(x2,y)],'#445064',2)+f'<circle cx="{(x1+x2)/2}" cy="{y}" r="11" fill="#3178df" stroke="#194694"/>'
 elif kind=='diode':s=line([(x1,y),(x2,y)],'#445064',2)+rect((x1+x2)/2-14,y-6,28,12,'#d7a260','#714820',3)+line([((x1+x2)/2+6,y-6),((x1+x2)/2+6,y+6)],'#333',3)
 else:
  s=line([(x1,y),(x2,y)],'#445064',2)+rect((x1+x2)/2-17,y-7,34,14,'#e6cc9c','#a8834b',5)
 for x in [x1,x2]:s+=f'<circle cx="{x}" cy="{y}" r="4" fill="#8f7858"/>'
 s+=text((x1+x2)/2,y-12,ref+' '+v,10,'#24364a','middle','bold');return s
# Instead of drawing every power lead across the board, mark rail connections
# directly on each used strip. The netlist is the authoritative wiring list.
def tags(allowed):
 s=[]
 for k,(b,r,h,n) in pins.items():
  if n.startswith('NC_') or n=='ISO_SHIELD' or not allowed(n):continue
  # Free holes: tag just inside component side or at outward edge. Use a tiny
  # vertical leader + rotated text for densely spaced connector/IC pins.
  xx,yy=xy(k);c=color.get(n,'#526176'); dy=-1 if h<'f' else 1
  if h in ('a','j'):dy=-1 if h=='a' else 1
  endy=yy+dy*22
  s.append(line([(xx,yy),(xx,endy)],c,2))
  ylab=endy+dy*3
  s.append(f'<text x="{xx+3}" y="{ylab}" transform="rotate({-60 if dy<0 else 60} {xx+3} {ylab})" font-family="DejaVu Sans,Arial" font-size="10.5" font-weight="bold" fill="{c}" text-anchor="{"start" if dy<0 else "start"}">{xml(n)}</text>')
 return ''.join(s)
# Dedicated wiring-layer graphic: all primary host data and latch-to-Pico wires,
# jumpers connect strip centers, drawn with gentle bends. Pins themselves are
# already occupied; land on any free hole in the indicated 5-hole strip.
def bus_wires():
 s=[]
 for i in range(8):
  a=xy(f'J1.{3+2*i}'); b=xy(f'U2.{2+i}'); c=buscols[i];lane=ys['A']-88-i*6
  s.append(line([a,(a[0],lane),(b[0],lane),b],c,2.3))
  a=xy(f'U2.{19-i}');b=xy(f'U1.{[4,5,6,7,9,10,11,12][i]}');lane=ys['A']+350+i*10
  # Route down through gap and enter Pico from below; colored wire paths are
  # illustrative bends, electrically the labeled endpoints are authoritative.
  s.append(line([a,(a[0],lane),(b[0],lane),b],c,2.5))
 return ''.join(s)
def jumpers(allowed):
 s=[]; number=0; between=0
 for n,ks in sorted(nets.items()):
  if not allowed(n) or n.startswith('NC_') or n=='ISO_SHIELD':continue
  c=color.get(n,'#526176')
  if n in ('5V','3V3','GND'):
   for k in ks:
    b,r,h,_=pins[k];x,y=xy(k);base=ys[b]
    rail=base+285 if n=='5V' else base-68 if n=='3V3' else (base-42 if h<'f' else base+309)
    s.append(line([(x,y),(x,rail)],c,1.7))
   continue
  for k in ks[1:]:
   a=xy(ks[0]);b=xy(k);ba=pins[ks[0]][0];bb=pins[k][0]
   if ba!=bb:
    lane=ys['A']+346+between*10;between+=1
    points=[a,(a[0],lane),(b[0],lane),b]
   else:
    # Same-board signals run diagonally over unoccupied strips rather than
    # implying connections to crossed pins; colored endpoints are explicit.
    dx=b[0]-a[0];dy=b[1]-a[1]
    lane=a[1]+(b[1]-a[1])*.5+(number%3-1)*16
    points=[a,(a[0]+dx*.12,lane),(b[0]-dx*.12,lane),b]
   s.append(line(points,c,2.0));number+=1
 return ''.join(s)
def write_svg(name,title,sub,layer):
 s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="100%" height="100%" fill="#fff"/>',text(58,43,title,31,'#172b43','start','bold'),text(58,70,sub,16,'#546478'),text(58,105,'BOARD A • printer interface and 5 V status returns',20,'#172b43','start','bold'),text(58,ys['B']-119,'BOARD B • Pico 2 and isolated MIDI IN / MIDI OUT',20,'#172b43','start','bold'),board('A'),board('B')]
 # Draw components then bus wires for the selected layer. Net tags give the
 # complete remaining connections, and WIRING.csv supplies exact endpoints.
 for ref in parts:s.append(draw_part(ref))
 for d in discrete:s.append(draw_discrete(d))
 if layer=='bus':s.append(bus_wires());s.append(tags(lambda n:n.startswith('Q') or (n.startswith('D') and n[1:].isdigit())))
 elif layer=='control':
  allowed=lambda n:n in {'CLK','STROBE','BUSY_Q','BUSY','CLR','PRE','RET0','RET1','VALID','PAPER','SELECT','FAULT'}
  s.append(jumpers(allowed));s.append(tags(allowed))
 elif layer=='midi':
  allowed=lambda n:n.startswith(('ISO_','RX','TX','OUT','IN4','LED'))
  s.append(jumpers(allowed));s.append(tags(allowed))
 else:
  allowed=lambda n:n in {'5V','3V3','GND'}
  s.append(jumpers(allowed));s.append(tags(allowed))
 s.append(text(58,1240,'Connect matching net labels. Crossings are NOT junctions. Use a FREE hole in each 5-hole strip.',16,'#172b43','start','bold'))
 s.append(text(58,1266,'WIRING.csv and PLACEMENT.csv are authoritative; fit C1–C7 (100 nF) at each IC supply. Bridge split rails. No ground on MIDI IN pin 2.',14,'#546478'))
 s.append(text(58,1292,'Prototype rev 0.1 — rails are symbolic; bridge actual split rails. Power off to wire; verify before connecting the TRS-80.',14,'#9c4125'))
 s.append('</svg>');(P/name).write_text('\n'.join(s))
write_svg('BREADBOARD-DATA.svg','Pico MIDI • breadboard data wiring','Eight color-coded host data wires and eight latched data wires. Other nets are shown in the companion layers.','bus')
write_svg('BREADBOARD-HANDSHAKE.svg','Pico MIDI • breadboard handshake wiring','Matching labels connect STROBE, CLK, BUSY, CLR, PRE and the four printer status signals.','control')
write_svg('BREADBOARD-MIDI.svg','Pico MIDI • breadboard MIDI wiring','Match TX, RX and ISO net labels; the MIDI IN current loop stays isolated from the power rails.','midi')
write_svg('BREADBOARD-POWER.svg','Pico MIDI • breadboard power wiring','Red = USB 5 V; orange = Pico 3V3 OUT; charcoal = common ground. Match labels to the corresponding rails.','power')
print('Validated',len(pins),'pins across',len(strips),'distinct breadboard strips; wrote four SVG layers and CSV tables.')
