"""Builds the painted card sheets art/dark/cards/<school>.webp (4 x 3 cells of 384 x 288) and the painted creatures and effects.
Usage: python3 tools/cards.py cards [school ...]     every card: its painted master if there is one, else the owner's scene repainted (see below)
       python3 tools/cards.py masters [school ...]   only drops new masters into the existing sheets (seconds; use this after painting)
       python3 tools/cards.py creatures              art/creatures/*.png -> art/dark/cr/*.webp, three times the size
       python3 tools/cards.py fx react_chain ...     art/fx_*.png -> art/dark/fx/*.webp, twice the size
A master is art/dark/paint/cards/<card id>.webp (tools/paint.md, stage 2). Without one, the owner's 64 x 48 pixel scene is cleared of its dither, enlarged with
Real-ESRGAN (open weights, on the CPU, no quota), set in one of our painted halls, toned and given a canvas grain. The owner's files are only read.
Needs: pip install --break-system-packages ncnn; and the models: unzip https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesrgan-ncnn-vulkan-20220424-ubuntu.zip
into a folder and set SR=<that folder>/models (default /tmp/sr/z/models)."""
import cv2,numpy as np,sys,os,re,glob
SR=os.environ.get('SR','/tmp/sr/z/models')
HALL={"flame":"forge","tide":"drowned","frost":"sky","storm":"sky","wildwood":"thornwood","gale":"sky","dawn":"court","umbra":"void","blood":"chapel","summoning":"kennel","divinity":"court","dimension":"void","time":"clock"}
_n=None;MODEL="/realesrgan-x4plus"
def up(img):
    """four times larger, BGR uint8"""
    global _n;import ncnn
    if _n is None:_n=ncnn.Net();_n.opt.num_threads=os.cpu_count();_n.load_param(SR+MODEL+".param");_n.load_model(SR+MODEL+".bin")
    p=8;i=cv2.copyMakeBorder(img,p,p,p,p,cv2.BORDER_REFLECT);m=ncnn.Mat.from_pixels(cv2.cvtColor(i,cv2.COLOR_BGR2RGB),ncnn.Mat.PixelType.PIXEL_RGB,i.shape[1],i.shape[0]);m.substract_mean_normalize([],[1/255.]*3)
    ex=_n.create_extractor();ex.input(_n.input_names()[0],m);_,o=ex.extract(_n.output_names()[0]);return cv2.cvtColor(np.clip(np.array(o).transpose(1,2,0)*255,0,255).astype(np.uint8),cv2.COLOR_RGB2BGR)[p*4:-p*4,p*4:-p*4]
def tiled(img,t=160):
    H,W=img.shape[:2];o=np.zeros((H*4,W*4,3),np.uint8);q=10
    for y in range(0,H,t):
        for x in range(0,W,t):
            y0,x0,y1,x1=max(0,y-q),max(0,x-q),min(H,y+t+q),min(W,x+t+q);c=img[y0:y1,x0:x1];h,w=min(t,H-y),min(t,W-x)
            u=up(c) if c.max()>10 else np.zeros((c.shape[0]*4,c.shape[1]*4,3),np.uint8);o[y*4:(y+h)*4,x*4:(x+w)*4]=u[(y-y0)*4:(y-y0+h)*4,(x-x0)*4:(x-x0+w)*4]
    return o
def grain():
    r=np.random.default_rng(3);g=cv2.GaussianBlur(r.normal(0,1,(384,512)).astype(np.float32),(0,0),1.1)+1.8*cv2.GaussianBlur(r.normal(0,1,(384,512)).astype(np.float32),(0,0),sigmaX=5,sigmaY=.8);return g/g.std()
def scene(s,i):
    f=cv2.imread(f"art/cards/{s}.png")[(i//4)*48:(i//4)*48+48,(i%4)*64:(i%4)*64+64];f=cv2.resize(up(cv2.GaussianBlur(f,(0,0),.75)),(512,384),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255
    lum=f.max(2);m=np.maximum(cv2.GaussianBlur(np.clip((lum-.16)/.3,0,1),(0,0),5),np.clip((lum-.14)/.25,0,1))[...,None]
    h=cv2.imread(f"art/dark/h/{HALL[s]}.webp");r=np.random.default_rng(i*7+len(s));x,y=r.integers(0,h.shape[1]-560),r.integers(0,h.shape[0]-420);h=cv2.resize(h[y:y+420,x:x+560],(512,384),interpolation=cv2.INTER_AREA).astype(np.float32)/255;h=h[:, ::-1] if i%2 else h
    t=cv2.GaussianBlur(f,(0,0),60);t/=t.mean(2,keepdims=True)+1e-3;o=f+(.45*h+.55*h.mean(2,keepdims=True)*t)*.76*(1-m);g=o.mean(2,keepdims=True);o=np.clip(g+(o-g)*.84,0,1)
    o=.55*o+.45*cv2.xphoto.oilPainting((o*255).astype(np.uint8),2,1).astype(np.float32)/255;yy,xx=np.mgrid[0:384,0:512];o*=(1+grain()[...,None]*.035)*(1-.42*np.clip(np.hypot((xx-256)/330,(yy-190)/250)-.45,0,1))[...,None]
    o=1-(1-np.clip(o,0,1))*(1-cv2.GaussianBlur(np.clip(o-.55,0,1),(0,0),14)*.7);return cv2.resize((np.clip(o,0,1)**1.12*255).astype(np.uint8),(384,288),interpolation=cv2.INTER_AREA)
def school_of(card):
    """(school id, cell) of a card, asked of the engine itself"""
    import subprocess,json
    js="const s=require('fs').readFileSync('index.html','utf8');const e=s.slice(s.lastIndexOf('/*ENGINE-START*/'),s.lastIndexOf('/*ENGINE-END*/'));console.log(JSON.stringify(new Function(e+';return CARDS.map(c=>[c.id,SCHOOLS[c.school].id,c.art])')()))"
    global _c
    try:_c
    except NameError:_c={a:(b,c) for a,b,c in json.loads(subprocess.run(['node','-e',js],capture_output=True,text=True).stdout)}
    return _c[card]
def masters(sheets):
    for f in glob.glob("art/dark/paint/cards/*.webp"):
        s,i=school_of(os.path.basename(f)[:-5])
        if s in sheets:
            m=cv2.imread(f);h,w=m.shape[:2];c=min(w,h*4//3);x=(w-c)//2;m=m[:, x:x+c];sheets[s][(i//4)*288:(i//4)*288+288,(i%4)*384:(i%4)*384+384]=cv2.resize(m,(384,288),interpolation=cv2.INTER_AREA);print(s,i,f)
def soft(a,k,firm=True):
    """an alpha sheet enlarged: smooth, with a firm edge for beasts and a loose one for light"""
    if not firm:return np.clip(cv2.resize(cv2.GaussianBlur(a,(0,0),1),None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC).astype(np.float32)/255,0,1)
    a=cv2.resize(cv2.GaussianBlur(a,(0,0),.7),None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC).astype(np.float32)/255;return np.clip((a-.5)*2.2+.5,0,1)
def sheet(f,o,k,pre=1,firm=True):
    a=cv2.imread(f,-1)
    if pre>1:a=cv2.resize(a,None,fx=1/pre,fy=1/pre,interpolation=cv2.INTER_AREA)
    al=a[...,3];rgb=a[...,:3].copy();m=(al>0).astype(np.uint8);d=rgb*m[...,None]
    for _ in range(3):g=cv2.dilate(d,np.ones((3,3)));d=np.where(m[...,None]>0,d,g);m=cv2.dilate(m,np.ones((3,3)))
    c=tiled(cv2.GaussianBlur(d,(0,0),.6));c=cv2.resize(c,None,fx=k*pre/4,fy=k*pre/4,interpolation=cv2.INTER_AREA);A=soft(al,k*pre,firm)
    if re.search('forest|overgrowth|colossus|bloodroot',f) and not firm:c=c.astype(np.float32);g=c.mean(2,keepdims=True);c=np.clip((g+(c-g)*.62)*.6,0,255).astype(np.uint8)# leaves and stone: down to the halls' tone
    os.makedirs(os.path.dirname(o),exist_ok=True);cv2.imwrite(o,np.dstack([c,(A*255).astype(np.uint8)]),[cv2.IMWRITE_WEBP_QUALITY,82]);print(o,os.path.getsize(o),flush=True)
if __name__=="__main__":
    w,a=sys.argv[1],sys.argv[2:]
    if w in("cards","masters"):
        sh={}
        for s in a or list(HALL):
            o=f"art/dark/cards/{s}.webp"
            if w=="masters":sh[s]=cv2.imread(o);continue
            src=cv2.imread(f"art/cards/{s}.png",-1);b=np.zeros((864,1536,3),np.uint8)
            for i in range(12):
                c=src[(i//4)*48:(i//4)*48+48,(i%4)*64:(i%4)*64+64]
                if c[...,3].max() and c[...,:3].max()>8:b[(i//4)*288:(i//4)*288+288,(i%4)*384:(i%4)*384+384]=scene(s,i)
            sh[s]=b
        masters(sh);os.makedirs("art/dark/cards",exist_ok=True)
        for s,b in sh.items():
            cv2.imwrite(f"art/dark/cards/{s}.webp",b,[cv2.IMWRITE_WEBP_QUALITY,82])
    elif w=="creatures":
        for f in sorted(glob.glob("art/creatures/*.png")):sheet(f,"art/dark/cr/"+os.path.basename(f)[:-3]+"webp",3)
    elif w=="fx":
        MODEL="/realesr-animevideov3-x4"# light: these sheets are large
        for n in a:sheet(f"art/fx_{n}.png",f"art/dark/fx/{n}.webp",2,1,False)
