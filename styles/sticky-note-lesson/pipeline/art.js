// Lesson Style illustration kit: flat shapes, no outlines, one palette
const C={ink:'#22304F',cream:'#FFF4DC',sun:'#FFD23F',pink:'#FF6FA3',teal:'#2BB3A3',sky:'#BFE6E8',coral:'#FF5A4E',skin:'#E9B18A',skin2:'#D99A72',white:'#fff',wood:'#D98E4F'};
const arm=(d,c,w=34)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const hand=(x,y,s=C.skin)=>`<circle cx="${x}" cy="${y}" r="19" fill="${s}"/>`;
function head(x,y,{hair='short',look=0,mood='smile',tilt=0}={}){const e=look*7;
 const h=hair=='long'?`<path d="M-68 80C-84-10-74-86 0-88S84-10 68 80C50 92 40 60 44 6H-44C-40 60-50 92-68 80Z" fill="#3B2438"/>`:'';
 const f=hair=='long'?`<path d="M-54 2C-52-50-20-70 6-68S54-40 54 2C36-6 14-24 4-40-10-16-34-4-54 2Z" fill="#3B2438"/>`:`<path d="M-58 6C-70-54-40-88 6-86 52-88 70-48 58 6 52-10 48-22 40-30 14-22-20-24-36-36-46-24-54-12-58 6Z" fill="#1D2233"/>`;
 const m={smile:'M-15 32Q0 47 15 32',big:'M-18 28Q0 58 18 28Z',flat:'M-12 36H12'}[mood];
 return `<g transform="translate(${x} ${y}) rotate(${tilt})">${h}<rect x="-15" y="38" width="30" height="42" rx="12" fill="${C.skin2}"/><ellipse rx="52" ry="58" fill="${C.skin}"/>${f}
 <g transform="translate(${e} ${mood=='flat'?6:0})">${mood=='flat'?`<path d="M-27 6h16M11 6h16" stroke="${C.ink}" stroke-width="6" stroke-linecap="round"/>`:`<circle cx="-19" cy="4" r="6.5" fill="${C.ink}"/><circle cx="19" cy="4" r="6.5" fill="${C.ink}"/>`}
 <path d="${m}" fill="${mood=='big'?'#fff':'none'}" stroke="${C.ink}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g></g>`}
const torso=(x,y,c,w=150,h=190)=>`<path d="M${x-w/2} ${y+h}V${y+62}Q${x-w/2} ${y} ${x-w/2+62} ${y}H${x+w/2-62}Q${x+w/2} ${y} ${x+w/2} ${y+62}V${y+h}Z" fill="${c}"/>`;
const phone=(x,y,r=0,s=1)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})"><rect x="-24" y="-42" width="48" height="84" rx="10" fill="${C.ink}"/><rect x="-18" y="-33" width="36" height="64" rx="4" fill="${C.sky}"/></g>`;
const coin=(x,y,r=34)=>`<g transform="translate(${x} ${y})"><circle r="${r}" fill="#F2A516"/><circle r="${r*.78}" fill="${C.sun}"/><text y="${r*.36}" text-anchor="middle" font-family="PX" font-weight="800" font-size="${r}" fill="#B86E00">K</text></g>`;
const heart=(x,y,s,c=C.pink)=>`<path transform="translate(${x} ${y}) scale(${s})" d="M0 18C-34-6-20-32 0-14 20-32 34-6 0 18Z" fill="${c}"/>`;
const card=(x,y,w,h,bg,inner,r=0)=>`<g transform="translate(${x} ${y}) rotate(${r})"><rect x="${-w/2}" y="${-h/2}" width="${w}" height="${h}" rx="26" fill="${bg}"/>${inner}</g>`;
const play=(s=1,c='#fff')=>`<path transform="scale(${s})" d="M-16-22Q-16-30-8-26L22-6Q30 0 22 6L-8 26Q-16 30-16 22Z" fill="${c}"/>`;
