// Whiteboard kit: every mark is a wobbly marker stroke or handwriting that draws itself.
// Colours carry meaning: green = gain, red = take care, blue = the main point, ink = everything else.
const K={ink:'#1E2230',blue:'#1B5FCC',green:'#12884A',red:'#D8322B'};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ease=x=>x<.5?2*x*x:1-(-2*x+2)**2/2;
let seed=1;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647-.5};
function wob(p,j=5,closed){const q=[];const n=closed?p.length:p.length-1;for(let i=0;i<n;i++){const a=p[i],b=p[(i+1)%p.length],L=Math.hypot(b[0]-a[0],b[1]-a[1]),m=Math.max(1,Math.round(L/70));for(let k=0;k<m;k++)q.push([a[0]+(b[0]-a[0])*k/m+rnd()*j,a[1]+(b[1]-a[1])*k/m+rnd()*j])}
 if(closed)q.push([q[0][0]+8,q[0][1]-6]);else q.push(p[p.length-1]);let d=`M${q[0]}`;for(let i=0;i<q.length-1;i++){const a=q[Math.max(0,i-1)],b=q[i],c=q[i+1],e=q[Math.min(q.length-1,i+2)];d+=`C${b[0]+(c[0]-a[0])/9},${b[1]+(c[1]-a[1])/9} ${c[0]-(e[0]-b[0])/9},${c[1]-(e[1]-b[1])/9} ${c}`}return d}
const ring=(x,y,rx,ry=rx,over=.35)=>{const p=[];for(let i=0;i<=26;i++){const a=-2.1+i/24*(Math.PI*2+over*.6);p.push([x+Math.cos(a)*rx*(1+i*.0025),y+Math.sin(a)*ry*(1+i*.0025)])}return p};
const curve=(a,c,b,n=10)=>[...Array(n+1).keys()].map(i=>{const t=i/n,u=1-t;return[u*u*a[0]+2*u*t*c[0]+t*t*b[0],u*u*a[1]+2*u*t*c[1]+t*t*b[1]]});
// one marker stroke / one line of handwriting. at = output second, d = drawing time
const L=(at,d,p,c=K.ink,w=11,o={})=>({at,d,path:wob(p,o.j??5,o.closed),c,w,fill:o.fill});
const TX=(at,d,t,x,y,size,c=K.ink,o={})=>({at,d,text:t,x,y,size,c,rot:o.rot??-2,halo:o.halo});
const tint=c=>({[K.green]:'#DDF3E5',[K.red]:'#FBE0DD',[K.blue]:'#DCE8FB'})[c]||'#ECEEF2';
const smile=(x,y,at,c,s=1)=>[L(at,.16,ring(x,y,34*s),c,8,{j:2}),L(at+.12,.05,[[x-11*s,y-8*s],[x-11*s,y-2*s]],c,9,{j:0}),
 L(at+.15,.05,[[x+11*s,y-8*s],[x+11*s,y-2*s]],c,9,{j:0}),L(at+.18,.08,curve([x-15*s,y+9*s],[x,y+24*s],[x+15*s,y+9*s],4),c,7,{j:1})];
// ICONS: (at, colour, P) where P moves a point from the 1:1 drawing around (0,0) to its place on the board.
// To add one, draw it here with L / ring / curve and add its name to ICONS in plan.py.
const ICONS={
 megaphone:(at,c,P)=>[L(at,.4,P([[-90,-15],[80,-120],[86,120],[-90,40]]),c,13,{closed:1,fill:tint(c)}),L(at+.38,.14,P([[-42,64],[-28,136],[12,134],[4,82]]),c,12,{j:2}),
  L(at+.5,.1,P(curve([120,-50],[152,0],[122,50],5)),c,12),L(at+.6,.12,P(curve([162,-80],[212,0],[164,82],6)),c,12)],
 crowd:(at,c,P)=>[[-16,-120],[30,0],[-12,122]].flatMap(([x,y],i)=>{const [q]=P([[x,y]]);return smile(q[0],q[1],at+i*.16,c,P.s)}),
 shield:(at,c,P)=>[L(at,.4,P([[-112,-110],[0,-154],[112,-110],[104,30],[0,152],[-106,30]]),c,13,{closed:1,fill:tint(c)})],
 crack:(at,c,P)=>[L(at,.35,P([[6,-150],[-34,-60],[28,-4],[-26,68],[4,148]]),c,14,{j:2})],
 coin:(at,c,P)=>{const [q]=P([[0,0]]);return[L(at,.28,ring(q[0],q[1],92*P.s),c,13,{fill:'#fff'}),TX(at+.2,.14,'$',q[0],q[1]+50*P.s,140*P.s,c,{rot:6})]},
 question:(at,c,P)=>{const [q]=P([[0,0]]);return[L(at,.45,ring(q[0],q[1],96*P.s),c,15),TX(at+.35,.2,'?',q[0],q[1]+56*P.s,170*P.s,c,{rot:5})]},
 person:(at,c,P)=>{const [q]=P([[0,-92]]);return[...smile(q[0],q[1],at,c,P.s*1.3),L(at+.24,.12,P([[0,-46],[0,50]]),c,12),L(at+.34,.14,P([[-62,-4],[0,-24],[62,-4]]),c,12),
  L(at+.46,.16,P([[-48,130],[0,50],[48,130]]),c,12)]},
 bulb:(at,c,P)=>[L(at,.4,P(ring(0,-30,82,86)),c,13,{fill:tint(c)}),L(at+.36,.1,P([[-34,62],[34,60]]),c,12),L(at+.44,.1,P([[-28,88],[28,86]]),c,12),
  ...[[-128,-96],[0,-166],[128,-96]].map(([x,y],i)=>L(at+.54+i*.06,.06,P([[x*.82,y*.84],[x*1.05,y*1.05]]),c,12,{j:1}))],
 tick:(at,c,P)=>[L(at,.24,P([[-70,4],[-18,62],[80,-70]]),c,20,{j:3})],
 cross:(at,c,P)=>[L(at,.14,P([[-62,-62],[62,62]]),c,20,{j:3}),L(at+.16,.14,P([[62,-62],[-62,62]]),c,20,{j:3})]};
function arrow(m,c){const [a,b]=[m.via||m.from,m.to],n=Math.atan2(b[1]-a[1],b[0]-a[0]),h=q=>[b[0]-72*Math.cos(n+q),b[1]-72*Math.sin(n+q)];
 return[L(m.at,m.for||.4,curve(m.from,m.via||[(m.from[0]+b[0])/2,(m.from[1]+b[1])/2],b),c,15),L(m.at+(m.for||.4)*.92,.12,[h(.62),b,h(-.62)],c,15,{j:2})]}
function expand(m){const c=K[m.color||'ink'],s=m.scale||1,P=Object.assign(p=>p.map(q=>[m.x+q[0]*s,m.y+q[1]*s]),{s});
 if(m.draw=='text')return[TX(m.at,m.for||.45,m.t,m.x,m.y,m.size||98,c,{rot:m.rot,halo:m.on=='video'})];
 if(m.draw=='line')return[L(m.at,m.for||.3,curve(m.from,m.via||[(m.from[0]+m.to[0])/2,(m.from[1]+m.to[1])/2],m.to),c,m.width||14)];
 if(m.draw=='arrow')return arrow(m,c);
 if(m.draw=='ring')return[L(m.at,m.for||.4,ring(m.x,m.y,m.r,m.ry||m.r),c,m.width||14)];
 if(m.draw=='box')return[L(m.at,m.for||.4,[[m.x,m.y],[m.x+m.w,m.y-3],[m.x+m.w+3,m.y+m.h],[m.x-3,m.y+m.h+3]],c,m.width||13,{closed:1,j:7})];
 return ICONS[m.draw](m.at,c,P)}
