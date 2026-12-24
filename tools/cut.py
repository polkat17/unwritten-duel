"""Cuts a painted master out of its grey studio into the game copies: art/dark/m/<id>.webp and art/dark/f/<id>.webp. Usage: python3 tools/cut.py <id>...
Needs: pip install rembg onnxruntime scipy pillow. It prints the feet line, for MAGE in index.html (master pixels)."""
import sys,numpy as np,os
from PIL import Image
from rembg import remove,new_session
from scipy import ndimage as nd
s=new_session('isnet-general-use')
src='art/dark/paint/mages/';out='art/dark/m/';os.makedirs(out,exist_ok=True)
ids=sys.argv[1:] or [f[:-5] for f in sorted(os.listdir(src))]
for i in ids:
  im=Image.open(src+i+'.webp').convert('RGB')
  a=np.asarray(remove(im,session=s,only_mask=True,post_process_mask=False)).astype(float)/255
  rgb=np.asarray(im).astype(float)/255
  # background: smooth fit from pixels the mask rejects
  h,w=a.shape;yy,xx=np.mgrid[0:h,0:w];X=np.stack([np.ones(h*w),xx.ravel()/w,yy.ravel()/h,(xx.ravel()/w)**2,(yy.ravel()/h)**2,(xx*yy).ravel()/w/h],1)
  m=(nd.binary_dilation(a>.05,iterations=25)==0)&(yy<h*.8);bg=np.stack([X@np.linalg.lstsq(X[m.ravel()],rgb[...,c][m],rcond=None)[0] for c in range(3)],-1).reshape(h,w,3)
  a=np.clip((a-.08)/.84,0,1)
  lum=bg.mean(-1)-rgb.mean(-1);d=np.clip((np.abs(lum)-.13)/.16,0,1)*(yy<h*.86);d=nd.gaussian_filter(d,.8)
  near=nd.binary_dilation(a>.5,iterations=260 if i=='you' else 70);a=np.maximum(a,np.where(near,d,0))
  # un-mix the grey studio from soft edges
  A=np.maximum(a,.08)[...,None];col=np.clip((rgb-bg*(1-A))/A,0,1);e=(a<.98)[...,None];col=np.where(e,col,rgb)
  # keep saturated glow outside the figure (light, not grey)
  g=rgb-bg;sat=(g.max(-1)-g.min(-1));gl=np.clip((sat-.10)*2.2,0,.85)*(nd.distance_transform_edt(a<.5)<90)
  gl=nd.gaussian_filter(gl,1.5);take=(gl>a);gc=np.clip(rgb*1.05-.08,0,1)
  col=np.where(take[...,None],gc,col);a2=np.maximum(a,gl)
  # drop detached crumbs
  lab,n=nd.label(a2>.1);sz=nd.sum(a2>.1,lab,range(1,n+1));keep=np.isin(lab,1+np.where(sz>max(sz)*.004)[0]);a2=np.where(keep|(a2<=.1)&nd.binary_dilation(keep,iterations=3),a2,0)
  o=Image.fromarray((np.dstack([col,a2])*255).astype('uint8'),'RGBA')
  ys=np.where((a>.5).any(1))[0];foot=ys.max()
  o=o.crop((0,0,w,foot+1));print(i,'foot',foot,'top',ys.min(),'x',np.where((a>.5).any(0))[0][[0,-1]])
  # one scale for all: 0.62 px per master px
  k=.44;o=o.resize((round(w*k),round((foot+1)*k)),Image.LANCZOS);o.save(out+i+'.webp',quality=84,alpha_quality=88,method=6);
  F={'you':(449,300),'varn':(387,215),'hemlock':(385,300),'brakk':(449,245),'moth':(395,200),'kesh':(435,200),'vane':(400,250),'unwritten':(430,180),'unwritten2':(425,150),'grenna':(440,240),'kell':(425,200),'crane':(450,170)}
  if i in F:
    full=Image.fromarray((np.dstack([col,a2])*255).astype('uint8'),'RGBA');fx,fy=F[i];r=190;c=full.crop((fx-r,fy-r+70,fx+r,fy+r+70)).resize((300,300),Image.LANCZOS)
    os.makedirs('art/dark/f',exist_ok=True);c.save('art/dark/f/'+i+'.webp',quality=84,method=6)
  print(o.size,os.path.getsize(out+i+'.webp'))
