import numpy as np,colorsys
from PIL import Image
A='art/'  # run from the repo root; writes art/dark/, never touches the originals;hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],float)
B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16+1/32
def ramp(cols,l,x,y):
    n=len(cols)-1;f=np.clip(l,0,.999)*n;i=int(f);return cols[i+1] if f-i>B[y&3,x&3]*.4+.3 else cols[i]
def n2(x,y,s):
    v=np.sin(x*127.1+y*311.7+s*74.7)*43758.5453;return v-np.floor(v)
# cloth ramp (shadow to light), trim, glow
M={'you':(['#05080d','#0b1420','#14283a','#1f4552','#3f8d8c'],'#b9d8dc','#8ffff0'),
 'varn':(['#04060f','#0a1026','#141f47','#243a78','#6f9be0'],'#cfe0ff','#a8d4ff'),
 'brakk':(['#0a0406','#1d080c','#3c0e14','#651a1c','#c0482c'],'#b8a69a','#ff9a4a'),
 'moth':(['#08050f','#150c26','#291743','#46286b','#9a6ad8'],'#d9cbee','#dcb0ff'),
 'hemlock':(['#050805','#0c150e','#182a1a','#2a4528','#7b9a58'],'#b7bfa0','#c8ff8a'),
 'kesh':(['#040304','#0d0a0c','#1c1517','#33262a','#7a4d48'],'#c9b2a6','#ff6a2a'),
 'vane':(['#0b0d14','#20242f','#414858','#7b8494','#dfe7f0'],'#e8d9a8','#fff0b0'),
 'unwritten':(['#0d0d14','#2b2b38','#5a5a6c','#a0a0b2','#f2f3fa'],'#b69cff','#c49bff'),
 'unwritten2':(['#020104','#08060f','#140f22','#251b3f','#6a4fb0'],'#efe9ff','#ffffff'),
 'grenna':(['#070504','#17100c','#2d2018','#4b382a','#a38562'],'#d8cdb8','#b8ff7a'),
 'kell':(['#070604','#16130b','#2d2615','#4d4222','#b59a52'],'#e3cf94','#ffd98a'),
 'crane':(['#0b0305','#22070d','#470c18','#7a1424','#d83a48'],'#e8dcd8','#ff5a6a')}
FACE={'you':(32,25),'varn':(34,24),'brakk':(32,24),'hemlock':(34,24),'kesh':(34,25),'moth':(32,27),'vane':(32,24),'unwritten':(36,15),'unwritten2':(35,15),'grenna':(33,25),'kell':(31,22),'crane':(31,21)}
SK=['#0c0f18','#252b3a','#4d5568','#8b94a6','#c7d0de']
def isskin(h,s,v):return (h<.12 or h>.95) and .1<s<.62 and v>.5
def cellpaint(c,mid,fr,row):
    H,W=c.shape[:2];a=c[...,3]>100;out=np.zeros_like(c);cl,trim,glow=M[mid];cl=[hx(k) for k in cl];trim=hx(trim);glow=hx(glow);sk=[hx(k) for k in SK]
    ys=np.where(a.any(1))[0]
    if not len(ys):return out
    y0,y1=ys[0],ys[-1];hh=y1-y0+1
    P=lambda y,x:0<=y<H and 0<=x<W and a[y,x]
    skin=np.zeros((H,W),bool)
    pale=mid in('vane','unwritten')
    for y in range(H):
        for x in range(W):
            if not a[y,x]:continue
            r,g,b=c[y,x,:3]/255.;h,s,v=colorsys.rgb_to_hsv(r,g,b);l=.3*r+.59*g+.11*b
            u=(y-y0)/max(1,hh)
            if isskin(h,s,v) and not(mid in('vane','crane','brakk') and s>.5):skin[y,x]=1
            # light falls from upper right, robes drown toward the hem
            shade=1.02-.42*u
            if skin[y,x] and mid!='unwritten':col=ramp(sk,l*.82-(.22 if P(y-2,x) and not skin[max(0,y-3),x] else 0),x,y)
            elif s<.16 and v>.72 and not pale:col=trim*(.75+.25*v) if (v<=.93 or mid in('grenna','kell','crane','moth')) else glow
            elif h<.13 and .3<s and v<.55 and mid not in('brakk','kesh','grenna','kell'):col=ramp([hx('#0a0a0f'),hx('#1c1d27'),hx('#3a3d4c'),hx('#6e7486')],l*1.7,x,y)   # wood and leather to black iron
            else:
                q=(l-.03)*(1.55 if not pale else 1.12)
                col=ramp(cl,q*shade,x,y)
            out[y,x,:3]=col;out[y,x,3]=255
    fall=row==4
    # rune stitching: a band above the hem and a thin line down the front
    if not fall:
        for x in range(W):
            col=[y for y in range(H) if a[y,x]]
            if not col:continue
            b=col[-1]
            if b<y1-7:continue
            for dy,mk in((7,(x%2==0)),(9,(x%5 in(0,1,3))),(10,(x%5 in(1,))),(11,(x%5 in(0,1,3))),(13,(x%2==0))):
                y=b-dy
                if y>y0+hh*.5 and P(y,x) and not skin[y,x] and P(y,x-1) and P(y,x+1) and mk:out[y,x,:3]=out[y,x,:3]*.45+trim*.42
    # torn hem and trailing shreds
    if not fall:
        base=out.copy()
        for x in range(W):
            for y in range(max(0,y1-5),y1+1):
                if P(y,x) and n2(x//2,3,ord(mid[0]))*6>(y1-y)+1.2 and n2(x,y,fr)>.25:out[y,x,3]=0
        for y in range(int(y0+hh*.55),y1-1):
            row_=np.where(a[y])[0]
            if not len(row_):continue
            x0=row_[0];ext=int((n2(y//3,fr//2,5)*5+1)*((y-y0)/hh-.5)*2.1)
            for k in range(1,ext+1):
                if x0-k>=0 and n2(k,y,fr)>k/(ext+1.6):out[y,x0-k,:3]=cl[1] if k<3 else cl[0];out[y,x0-k,3]=255
        # soul-smoke at the feet
        for k in range(9):
            sx=int(W/2-14+n2(k,fr,1)*28);sy=int(y1-n2(fr,k,2)*7)
            if 0<=sy<H and 0<=sx<W and not a[sy,sx]:out[sy,sx,:3]=glow*.5+cl[2]*.5;out[sy,sx,3]=255
    # rim: bright toward the duel (right), a faint cold line behind
    vis=out[...,3]>0;V=lambda y,x:0<=y<H and 0<=x<W and vis[y,x]
    r2=out.copy()
    for y in range(H):
        for x in range(W):
            if not vis[y,x]:continue
            u=(y-y0)/max(1,hh)
            if not V(y,x+1) and V(y,x-1):r2[y,x,:3]=out[y,x,:3]*.3+(glow*.62+trim*.2)*(1-.55*u)
            elif not V(y-1,x) and V(y+1,x) and u<.8:r2[y,x,:3]=out[y,x,:3]*.45+trim*.42
            elif not V(y,x-1) and V(y,x+1):r2[y,x,:3]=out[y,x,:3]*.55+hx('#3b4a6b')*.35
    out=r2
    # eyes: two sparks where the face looks
    if not fall:
        fx,fy=FACE[mid];ox=oy=0
        top=[y for y in range(H) if a[y].any()][0]
        if skin[:int(y0+hh*.45)].any():
            sy,sx=np.where(skin[:int(y0+hh*.4)]);
            if len(sy)>3:ex,ey=int(np.percentile(sx,82)),int(np.percentile(sy,38))
            else:ex,ey=None,None
        else:
            hd=np.where(a[y0+int(hh*.16)])[0];ex,ey=(hd[-1]-3,y0+int(hh*.2)) if len(hd) else (None,None)
        if ex and P(ey,ex):
            out[ey,ex,:3]=255*.35+glow*.65
            if P(ey,ex-3):out[ey,ex-3,:3]=glow*.8
            for d in(-1,1):
                if P(ey,ex+d):out[ey,ex+d,:3]=out[ey,ex+d,:3]*.55+glow*.4
    return out
for m in M:
    im=np.array(Image.open(A+m+'.png').convert('RGBA')).astype(float);o=np.zeros_like(im)
    fw,fh=im.shape[1]//5,im.shape[0]//5
    for r in range(5):
        for f in range(5):o[r*fh:(r+1)*fh,f*fw:(f+1)*fw]=cellpaint(im[r*fh:(r+1)*fh,f*fw:(f+1)*fw],m,f,r)
    Image.fromarray(np.clip(o,0,255).astype('uint8')).save(f'art/dark/{m}.png')
# portraits: moonlit skin, half the face in shadow, lit irises, ash hair
for m in('you','varn'):
    im=np.array(Image.open(A+f'portraits/{m}.png').convert('RGBA')).astype(float);o=im.copy();cl,trim,glow=M[m];cl=[hx(k) for k in cl];trim=hx(trim);glow=hx(glow)
    sk=[hx(k) for k in('#0b0e18','#1d2334','#434c62','#8490a6','#c3cede','#eef4fb')];hair=[hx(k) for k in('#07080d','#14161f','#2b2f3d','#565d70','#a9b3c4')]
    for f in range(4):
        for y in range(96):
            for xx in range(96):
                x=f*96+xx
                if im[y,x,3]<60:continue
                r,g,b=im[y,x,:3]/255.;h,s,v=colorsys.rgb_to_hsv(r,g,b);l=.3*r+.59*g+.11*b
                face=18<y<72 and 22<xx<72;sh=np.clip((xx-30)/34,0,1)-.18*(y<40 and m=='you')-.25*np.clip((y-62)/14,0,1)
                eye=30<y<50 and 28<xx<70 and .38<h<.7 and s>.35
                if eye:col=glow*(.55+.45*v) if v>.25 else hx('#04060a')
                elif h<.13 and v>.62 and s<.55 or (h>.94 and face):   # skin
                    col=ramp(sk,.16+l*.62*(.35+.75*sh)+.06,xx,y)
                elif h<.13 and v<.75:
                    col=ramp(hair,l*(.9+.5*sh),xx,y) if not(xx>72) else ramp([hx('#0a0a0f'),hx('#262833'),hx('#6e7486')],l*1.8,xx,y)
                elif s<.2 and v>.8:col=trim if (y<96 and xx<74 and face) else glow*.4+255*.6
                else:col=ramp(cl,(l-.05)*1.5*(.55+.6*xx/96),xx,y)
                if m=='varn' and face and .5<h<.72 and v<.45 and not eye:col=ramp(hair,l*2,xx,y)
                o[y,x,:3]=col
        a=im[:,f*96:(f+1)*96,3]>60
        for y in range(1,95):
            for xx in range(1,95):
                if a[y,xx] and xx<76:
                    X=f*96+xx
                    if not a[y,xx+1]:o[y,X,:3]=o[y,X,:3]*.3+glow*.7
                    elif not a[y-1,xx]:o[y,X,:3]=o[y,X,:3]*.45+trim*.5
        # embroidered runes on the shoulders
        for xx in range(8,88):
            for y,mk in((88,xx%2==0),(90,xx%6 in(0,1,4)),(91,xx%6 in(1,3)),(92,xx%6 in(0,1,4)),(94,xx%2==0)):
                if a[y,xx] and mk:o[y,f*96+xx,:3]=o[y,f*96+xx,:3]*.5+trim*.38
    Image.fromarray(np.clip(o,0,255).astype('uint8')).save(f'art/dark/portraits/{m}.png')
# card frames: obsidian and silver, each keeping its school's light
im=np.array(Image.open(A+'cards/frames.png').convert('RGBA')).astype(float);o=im.copy()
SC=['#ff8a4a','#5fb8f0','#cfefff','#a9b6ff','#9be07a','#cfe0e6','#ffe0a0','#b48aff','#e0b070','#e8c878','#b07aff','#ff5a6a','#fff0c0']
for i in range(13):
    ac=hx(SC[i])
    for y in range(104):
        for xx in range(72):
            x=i*72+xx
            if im[y,x,3]<40:continue
            p=im[y,x,:3]/255;l=.3*p[0]+.59*p[1]+.11*p[2];edge=min(xx,71-xx,y,103-y)
            inner=4<=xx<68 and (56<=y<=64 or 69<=y<=91)
            if inner:col=hx('#070a11')+np.array([4,6,10])*(1-(y%36)/36)
            else:
                base=ramp([hx('#05070c'),hx('#151b28'),hx('#3c485e'),hx('#93a5bd'),hx('#eaf3fc')],l*1.05+.05,xx,y);col=base*(.62)+ac*l*.42
                if edge==0:col=hx('#04060a')
                if edge==1:col=hx('#9fb4c9')*(.9 if (xx+y)%3 else .55)
            o[y,x,:3]=col
Image.fromarray(np.clip(o,0,255).astype('uint8')).save('art/dark/frames.png')
