"""Draws the interface art of The Unwritten Duel as vectors and saves it: art/dark/ui/{icons,emblems,gems,badges,frames,rarity,legend,back}.webp.
Usage: python3 tools/ui.py (from the repo root; needs playwright). The cells keep the layout of the owner's pixel sheets (art/ui/icons.png: 8 per row;
art/cards/emblems.png and frames.png: one per school, in SC order), so CSS positions are the same. To add an icon, add a glyph to G and a cell to ICONS."""
import os
from playwright.sync_api import sync_playwright
OUT='art/dark/ui/';os.makedirs(OUT,exist_ok=True)
SC=[('fire','#fff1b8','#ff8a3d','#c7372f'),('water','#e0fbff','#62c8ee','#2f6fd0'),('ice','#ffffff','#bfefff','#7ab8d8'),('storm','#ffffff','#b9c4ff','#5560b8'),('roots','#e4ffb4','#8fd35a','#3f7a34'),('wind','#ffffff','#cfe0e6','#8fa6ad'),('light','#ffffff','#ffe9a8','#d9ad52'),('shadow','#e6d2ff','#a57ae0','#5a3a94'),('claw','#fff0d0','#d8a066','#8a5a30'),('time','#fff6d8','#d8b25c','#7d6230'),('rift','#f4e8ff','#a066ff','#5a2a9a'),('blood','#ffc2b8','#e23a44','#7a1420'),('hallow','#fffdf0','#ffe08a','#9a7434')]
S='fill="none" stroke="url(#g)" stroke-linecap="round" stroke-linejoin="round" stroke-width="%s"'
def st(d,w=1.7):return f'<path d="{d}" {S%w}/>'
def fl(d,x=''):return f'<path d="{d}" fill="url(#g)" {x}/>'
star=lambda x,y,r,q=.2:f'M{x} {y-r}Q{x+r*q*.5} {y-r*q*.5} {x+r} {y}Q{x+r*q*.5} {y+r*q*.5} {x} {y+r}Q{x-r*q*.5} {y+r*q*.5} {x-r} {y}Q{x-r*q*.5} {y-r*q*.5} {x} {y-r}Z'
flake=''.join(f'<g transform="rotate({a} 12 12)">{st("M12 12V2.6M12 6.2l-2.6-2.2M12 6.2l2.6-2.2M12 9l-1.7-1.500M12 9l1.7-1.500",1.35)}</g>' for a in range(0,360,60))
rays=''.join(f'<path d="M12 {1.4 if k%2 else .4}L12.8 5.8H11.2Z" fill="url(#g)" transform="rotate({k*30} 12 12)"/>' for k in range(12))
G={
'fire':fl('M12.600 1.500c.6 4.200 6 6.200 6 12.300A6.600 6.600 0 0 1 12 21.500a6.600 6.600 0 0 1-6.600-7c0-3.400 2.200-5 2.900-7.700 1.500 1 2.200 2.500 2.100 4.200 2.100-2.200 2.900-5.600 2.200-9.500Z')+'<path d="M12.200 12c.4 2 2.600 3 2.600 5.400a2.900 2.900 0 0 1-5.700.1c0-2.200 2.300-2.700 3.100-5.500Z" fill="#fffbe6" opacity=".9"/>',
'water':st('M2.500 19.500h19M2 16.200c4.500.2 5.300-2.700 6.200-5.500C9.500 6.500 12.700 4 16.300 4.600c3.500.6 4.800 3.900 3.300 6-1.300 1.900-4.100 1.700-4.600-.3-.2-1.100.4-2 1.400-2.100-3-1.600-6 1.100-5.800 4.500.1 2.100 1.700 3.500 4.200 3.500h6.700',1.6),
'ice':flake,'storm':fl('M14.200 1 4.800 13.200h5.700L8.200 23 19.200 9.800h-6.100Z'),
'roots':st('M12 21.500C12.300 15 12 10 14.800 4',1.500)+fl('M14.800 4.200C20 2 22 4.300 22.300 8.600 18 10.500 14.400 9 14.800 4.200ZM12.300 13C12 8.500 8 6.200 2.500 8c.8 5 5 7.600 9.800 5Z')+st('M12 18c-2 .3-4 1.200-5.500 3.500M12 18.200c2.300 0 4.500 1 6 3.300',1.2),
'wind':st('M2 9.300h11.500a3.300 3.300 0 1 0-3.200-4.200M2 13h16.300a3.500 3.500 0 1 1-3.300 4.700M4.500 16.700h6a2.500 2.500 0 1 1-2.300 3.400',1.7),
'light':rays+'<circle cx="12" cy="12" r="4.700" fill="url(#g)"/><circle cx="11" cy="11" r="2.200" fill="#fff" opacity=".85"/>',
'shadow':st('M1.800 12C5 6.800 8.300 5 12 5s7 1.800 10.200 7C19 17.200 15.700 19 12 19S5 17.200 1.800 12Z',1.500)+'<circle cx="12" cy="12" r="5" fill="url(#g)"/><path d="M12 6.800c1.300 3.400 1.300 7 0 10.400-1.300-3.400-1.300-7 0-10.400Z" fill="#0a0414"/>'+st('M12 2.200V.9M6.600 3.600 5.900 2.400M17.400 3.600l.7-1.200',1.2),
'moon':fl('M16.500 2.300A10 10 0 1 0 21.700 17 8.600 8.600 0 0 1 16.500 2.300Z')+f'<path d="{star(17.600,8.500,2.800)}" fill="url(#g)"/>',
'claw':fl('M6.500 1.500c3 6 2.700 13.500-3.200 20.500C5.200 14.500 5.700 8 6.500 1.500ZM12.800.8c3.200 6.500 2.800 14.500-3.300 22.200 2-8 2.600-15 3.300-22.200ZM19 1.800c2.900 6 2.500 13-3 20 1.900-7 2.300-13.500 3-20Z'),
'time':st('M5.500 2.500h13M5.500 21.500h13M7 2.800C7 8 11.300 9 11.300 12S7 16 7 21.200M17 2.800C17 8 12.700 9 12.700 12s4.300 4 4.300 9.200',1.6)+fl('M8.700 6.200h6.600c-.8 2-2.400 3-3.300 4.200-.9-1.200-2.500-2.200-3.300-4.200ZM12 15.200c1.900 1 3.300 2.400 3.500 5.200h-7c.2-2.800 1.600-4.200 3.500-5.200Z'),
'rift':fl('M12.800.8 14 7.200l-1 3.300 3 1.800-2.700 2.600 1 3.300-2.700 5L10 17l1-3.500-3-1.800 2.700-2.500-.8-3.400Z')+st('M6.500 4.500C2.500 8.500 2.500 15.500 6.500 19.500M17.700 4.500c4 4 4 11 0 15',1.5),
'blood':fl('M12 1.300c3.700 5.300 6.900 9 6.900 13.300a6.900 6.900 0 0 1-13.800 0C5.100 10.300 8.300 6.600 12 1.300Z')+'<path d="M8.300 13.500c-.3 2.600.8 4.600 2.900 5.400" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="1.4" stroke-linecap="round"/>',
'hallow':'<ellipse cx="12" cy="4.600" rx="6.200" ry="2.500" '+S%1.5+'/>'+fl('M12 8.500l1.500 4.300 4.700.2-3.700 2.900 1.300 4.500L12 17.800l-3.800 2.600 1.300-4.500L5.800 13l4.700-.2Z','transform="translate(0 1)"')+st('M3 11.500c-1 3-.6 6 1.400 8.800M21 11.500c1 3 .6 6-1.400 8.800',1.3),
'motes':fl(star(11,13,9.500))+fl(star(19,5,4)),
'ink':fl('M4 14.500c0-2 2-3.200 4-3.600V8.500h6v2.400c2 .4 4 1.600 4 3.600V22H4Z')+st('M12.500 8 21.500 1.500c-.5 4-3 6.800-7 7.600',1.4)+'<path d="M6 15.500h10v4.800H6Z" fill="#0a0716" opacity=".6"/>',
'deck':st('M7 4.500 17.500 2.500 21 18.500 10.500 21Z',1.2)+'<path d="M3.200 5.500h11.300V21.500H3.200Z" fill="#0a1320" stroke="url(#g)" stroke-width="1.5" stroke-linejoin="round"/>'+fl(star(8.85,13.500,4)),
'disc':'<g opacity=".85"><path d="M8.500 3.200 20.200 6 16.500 21.500 4.800 18.700Z" fill="#0a1320" stroke="url(#g)" stroke-width="1.5" stroke-linejoin="round"/>'+st('M9.500 8.500l6.500 6M16.300 9l-7 5',1.4)+'</g>',
'draw':'<path d="M4 7.500h10.500V22H4Z" fill="#0a1320" stroke="url(#g)" stroke-width="1.5" stroke-linejoin="round"/>'+st('M18.800 15V3.500M15 7l3.800-4L22.500 7',1.7),
'redraw':st('M4.500 11A8 8 0 0 1 19 7.500M19.500 13A8 8 0 0 1 5 16.500',1.6)+st('M19.800 2.800V8h-5.200M4.200 21.200V16h5.200',1.6)+fl(star(12,12,3.500)),
'res':fl(star(8,12.500,7.500,.5))+fl(star(18,8,5.5,.5)),'crown':fl('M2.500 7.500l5 4.300L12 3.500l4.500 8.300 5-4.300-2 11.500H4.500ZM4.800 20.300h14.400v1.700H4.800Z'),
'folio':'<path d="M5 2.500h14V21.500H5Z" fill="#140a26" stroke="url(#g)" stroke-width="1.6" stroke-linejoin="round"/>'+st('M8 2.500v19',1)+fl(star(13.600,12,4.500)),
'open':st('M12 6.500C9.500 4 5.500 4 2 5v14c3.500-1 7.500-1 10 1.500 2.500-2.500 6.500-2.500 10-1.500V5c-3.500-1-7.500-1-10 1.500ZM12 6.500v14',1.5),
'relic':st('M12 1.500v3.200M6 4.500 12 1.500l6 3',1.1)+'<circle cx="12" cy="13.700" r="8" '+S%1.5+'/>'+fl('M12 8.300l3.500 5.400-3.500 5.400-3.500-5.400Z'),
'spark':fl('M13.500 1.500 6 12.700h4.500L8.700 22.500 18.500 10h-5.300Z')+fl(star(4.500,5.500,3))+fl(star(20,18.500,2.800)),
'shield':'<path d="M12 1.800c3 1.700 6 2.500 9 2.600 0 8-2.500 14.500-9 18-6.500-3.500-9-10-9-18 3-.1 6-.9 9-2.600Z" fill="#0a1a26" fill-opacity=".7" stroke="url(#g)" stroke-width="1.7" stroke-linejoin="round"/>'+fl('M10.900 6.200h2.200V10h3.700v2.200h-3.700v6.600h-2.200v-6.600H7.200V10h3.700Z'),
'snap':st('M9.500 14.500 6.700 17.300a3.700 3.700 0 0 1-5.200-5.200L5.300 8.300a3.700 3.700 0 0 1 5.200 0M14.500 9.500l2.800-2.800a3.700 3.700 0 0 1 5.200 5.200L18.700 15.700a3.700 3.700 0 0 1-5.200 0',1.8)+st('M12 5V1.500M8.500 4.500 7 2M12 19v3.500M15.500 19.500 17 22',1.4),
'focus':st('M2 13.500C5 9 8.300 7 12 7s7 2 10 6.500C19 18 15.700 20 12 20s-7-2-10-6.500Z',1.5)+'<circle cx="12" cy="13.500" r="3.700" fill="url(#g)"/><circle cx="11" cy="12.500" r="1.300" fill="#fff"/>'+st('M12 4V1M6 5.200 4.600 2.600M18 5.200l1.400-2.600',1.3)}
C={'motes':('#fff','#bfe9ff','#6fa8e8'),'ink':('#f0e2ff','#b28cff','#6a45b8'),'deck':('#f1f8ff','#9fc6dd','#5b7f9c'),'disc':('#d7dfe8','#8595a8','#566274'),'draw':('#f1f8ff','#a9efe4','#4fb3a6'),'redraw':('#f1fffc','#7de3d6','#3f9c92'),'res':('#fff','#a9efe4','#4fb3a6'),'crown':('#fff','#dbe7f4','#8398b2'),'folio':('#f4eaff','#b28cff','#6a45b8'),'open':('#f1f8ff','#b9cbde','#6f86a0'),'relic':('#fff','#dbe7f4','#8398b2'),'spark':('#fff','#cfd6ff','#7f8cf0'),'shield':('#f1fdff','#8fe0f0','#3f9cc0'),'snap':('#fff0f3','#ff9fb0','#b8506a'),'focus':('#fff','#a9efe4','#4fb3a6'),'hallow':SC[12][1:],'moon':SC[7][1:]}
for n,*c in SC:C.setdefault(n,tuple(c))
ICONS=['motes','ink','deck','disc','draw','redraw','res','crown','folio','open','relic','spark','shield','snap','focus','fire','water','ice','storm','wind','roots','light','moon','blood','rift','hallow']
N=[0]
def uid(x):
    N[0]+=1;k=N[0];return x.replace('id="g"',f'id="g{k}"').replace('url(#g)',f'url(#g{k})').replace('id="f"',f'id="f{k}"').replace('url(#f)',f'"url(#f{k})"').replace('opacity=.6>','opacity=".6">')
def svg(w,h,vb,body,c=('#fff','#dbe7f4','#8398b2'),glow=1):
    return uid(f'<svg width="{w}" height="{h}" viewBox="{vb}" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="24" gradientUnits="userSpaceOnUse"><stop offset=".08" stop-color="{c[0]}"/><stop offset=".5" stop-color="{c[1]}"/><stop offset="1" stop-color="{c[2]}"/></linearGradient><filter id="f" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="1.500"/></filter></defs>{f"<g filter=url(#f) opacity=.6>{body}</g>" if glow else ""}{body}</svg>')
def icon(n):return svg(96,96,'-2.500 -2.500 29 29',G[n],C[n])
def emblem(i):
    n,a,b,c=SC[i]
    ring=f'<radialGradient id="r{i}"><stop offset="0" stop-color="{c}" stop-opacity=".75"/><stop offset=".75" stop-color="#070b14"/><stop offset="1" stop-color="#04060b"/></radialGradient><circle cx="24" cy="24" r="22" fill="url(#r{i})" stroke="{b}" stroke-width="1.600"/><circle cx="24" cy="24" r="19.300" fill="none" stroke="{a}" stroke-opacity=".4" stroke-width=".7"/>'+''.join(f'<path d="M24 .6l1.500 2.200L24 5l-1.500-2.200Z" fill="{a}" transform="rotate({k*90} 24 24)"/>' for k in range(4))
    return svg(96,96,'0 0 48 48',ring+f'<g transform="translate(12.300 12.300) scale(.975)">{G[n]}</g>',(a,b,b),0)
def gem(k):
    c=[('#eef3f8','#93a2b4','#465266'),('#eefcff','#62c8ee','#235a9c'),('#fff8df','#f0c667','#8a5a1c'),('#ffffff','#e6d2ff','#8a5fd8')][k]
    body='<path d="M12 2 20 12 12 22 4 12Z" fill="url(#g)" stroke="#05070c" stroke-width="1.200"/><path d="M12 2 12 22M4 12H20M12 2 8.500 12 12 22 15.500 12Z" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width=".7"/>' if k<3 else fl(star(12,12,11.5,.42))+f'<path d="{star(12,12,5)}" fill="#fff"/>'
    return svg(64,64,'0 0 24 24',body,c)
def badge(k):
    c=[('#dfe6ff','#6a74e8','#241c66'),('#ffd0c8','#d8323c','#4a0a14'),('#dcffb8','#5fae48','#173a18')][k]
    d=['M24 2.500 41 10.500 45.500 24 41 37.500 24 45.500 7 37.500 2.500 24 7 10.500Z','M24 1.500c8 11 17 19 17 28a17 16.500 0 0 1-34 0c0-9 9-17 17-28Z','M24 45C10 35 3 27 3 17A11 11 0 0 1 24 12 11 11 0 0 1 45 17c0 10-7 18-21 28Z'][k]
    return f'<svg width="96" height="96" viewBox="0 0 48 48"><defs><radialGradient id="b{k}" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="{c[1]}"/><stop offset="1" stop-color="{c[2]}"/></radialGradient></defs><path d="{d}" fill="url(#b{k})" stroke="#04060b" stroke-width="3.500"/><path d="{d}" fill="none" stroke="{c[0]}" stroke-opacity=".85" stroke-width="1.300" transform="translate(24 24) scale(.93) translate(-24 -24)"/></svg>'
curl='M0 0C5 1 9 4 9.500 8.500 9.700 11 7 12 6 10.500 5.300 9.300 6.500 8.400 7.300 9M2.200.6C3 4 2 7.500.4 10.500M4.500 1.600C7.500 1 11 1.800 14 .3M9.300 6.800c2 .3 3.500 1.700 5.200 1.500'
def corners(c,w=.45,o=1,k=1):return ''.join(f'<g transform="translate({x} {y}) scale({a*k} {b*k})"><path d="{curl}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" opacity="{o}"/><path d="M7.300 9l1.400-.6-.3 1.500ZM14 .3l1.500.2-1.200.8ZM14.500 8.300l1.500-.3-.9 1.200Z" fill="{c}" opacity="{o}"/></g>' for x,y,a,b in((3.2,3.2,1,1),(68.8,3.2,-1,1),(3.2,100.800,1,-1),(68.800,100.800,-1,-1)))
def wrap(body,w=360,h=520):return f'<svg width="{w}" height="{h}" viewBox="0 0 72 104">{body}</svg>'
def frame(i):
    n,a,b,c=SC[i];d=f'<linearGradient id="fb{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#101827"/><stop offset=".5" stop-color="#090e18"/><stop offset="1" stop-color="#05070c"/></linearGradient><radialGradient id="fg{i}" cx=".5" cy="1" r=".62"><stop offset="0" stop-color="{b}" stop-opacity=".5"/><stop offset="1" stop-color="{b}" stop-opacity="0"/></radialGradient><linearGradient id="fs{i}" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="#f1f8ff"/><stop offset=".35" stop-color="#8398b2"/><stop offset=".6" stop-color="#d9e7f5"/><stop offset="1" stop-color="#5b6d84"/></linearGradient>'
    e=G[n]
    return uid(wrap(d+f'<rect x=".8" y=".8" width="70.400" height="102.400" rx="2.200" fill="url(#fb{i})"/><rect x=".8" y=".8" width="70.400" height="102.400" rx="2.200" fill="url(#fg{i})"/><rect x=".9" y=".9" width="70.200" height="102.200" rx="2.100" fill="none" stroke="url(#fs{i})" stroke-width="1"/><rect x="2.500" y="2.500" width="67" height="99" rx="1.200" fill="none" stroke="{b}" stroke-opacity=".5" stroke-width=".4"/><path d="M6 66.700H29M43 66.700H66M36 65l1.700 1.700L36 68.400l-1.700-1.700Z" stroke="{b}" stroke-opacity=".85" stroke-width=".45" fill="{b}"/><path d="M5 97.500C12 94.500 18 100 26 97.200M67 97.500C60 94.500 54 100 46 97.200" fill="none" stroke="{b}" stroke-opacity=".65" stroke-width=".5"/><circle cx="36" cy="97.700" r="5" fill="#06090f" stroke="{b}" stroke-width=".7"/><g transform="translate(32.300 94) scale(.31)"><linearGradient id="g" x1="0" y1="0" x2="0" y2="24" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>{e}</g>'))
def sheet(cells,cols,gap=0):return f'<div style="display:grid;grid-template-columns:repeat({cols},max-content);line-height:0;width:max-content">{"".join(f"<i>{x}</i>" for x in cells)}</div>'
back=wrap('<radialGradient id="bk"><stop offset="0" stop-color="#1c2f45"/><stop offset="1" stop-color="#05070c"/></radialGradient><rect x=".8" y=".8" width="70.400" height="102.400" rx="2.200" fill="url(#bk)" stroke="#9fb4c9"/><rect x="4" y="4" width="64" height="96" fill="none" stroke="#7de3d6" stroke-opacity=".5" stroke-width=".5"/>'+corners('#b9cbde',.5,.9,1.500)+f'<circle cx="36" cy="52" r="15" fill="#080d16" stroke="#b9cbde" stroke-width=".8"/><circle cx="36" cy="52" r="12.800" fill="none" stroke="#7de3d6" stroke-opacity=".6" stroke-width=".4"/><path d="{star(36,52,11)}" fill="#cfeee9"/>'+''.join(f'<circle cx="36" cy="{52+s*r}" r="{q}" fill="none" stroke="#9fb4c9" stroke-width=".5"/>' for s in(-1,1) for r,q in((21,2.6),(27.500,1.700),(32.500,1))))
SHEETS={'icons':(sheet([icon(n) for n in ICONS],8),768,384),'emblems':(sheet([emblem(i) for i in range(13)],13),96*13,96),'gems':(sheet([gem(k) for k in range(4)],4),256,64),'badges':(sheet([badge(k) for k in range(3)],3),288,96),'frames':(sheet([frame(i) for i in range(13)],13),4680,520),
 'rarity':(sheet([wrap(corners('#a9e6f5',.5,.95)),wrap(corners('#ffe2a0',.6,1,1.25)+'<rect x="2" y="2" width="68" height="100" rx="1.500" fill="none" stroke="#ffe2a0" stroke-opacity=".6" stroke-width=".5"/>')],2),720,520),
 'legend':(sheet([wrap(corners('#efe2ff',.7,1,1.55)+'<rect x="2" y="2" width="68" height="100" rx="1.500" fill="none" stroke="#cfa8ff" stroke-width=".8"/>')],1),360,520),'back':(sheet([back],1),360,520)}
if __name__=='__main__':
    from PIL import Image
    import io
    with sync_playwright() as pw:
        b=pw.chromium.launch()
        for n,(h,w,hh) in SHEETS.items():
            p=b.new_page(viewport={'width':w,'height':hh});p.set_content('<style>*{margin:0;padding:0}body{background:transparent}</style>'+h)
            Image.open(io.BytesIO(p.screenshot(omit_background=True,clip={'x':0,'y':0,'width':w,'height':hh}))).save(OUT+n+'.webp',quality=86,method=6);p.close()
            print(n,os.path.getsize(OUT+n+'.webp'))
