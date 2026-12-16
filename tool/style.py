import os,sys,runpy,numpy as np
from pathlib import Path
from patterns_build import runs,sm
sys.path.insert(0,os.getcwd())
from rvc.infer.pipeline import Pipeline
root=Path(__file__).resolve().parent
data=np.load(root/'patterns.npz')
strength=float(os.getenv('STYLE','0.45'))
old=Pipeline.get_f0
def style(self,*args):
 c,y=old(self,*args)
 t=np.arange(len(y))*.01-self.x_pad
 starts=data['starts'];ends=data['ends'];holds=data['holds']
 starts=starts[(starts[:,0]<-1.15)&(starts[:,0]>-3.1)]
 ends=ends[(ends[:,-1]<-.55)&(ends[:,-1]>-2.7)]
 change=np.zeros_like(y);n=0;last=0
 for i,j in runs(y):
  gap=i-last;last=j
  if j-i<17 or t[i]<-.1:continue
  n+=1
  a=starts[(7*n)%len(starts)]
  w=min(20,(j-i)//2)
  q=np.linspace(0,19,w)
  delta=change[i:j]
  if gap>=6 or n%3==0:
   delta[:w]+=np.interp(q,np.arange(20),sm(a,1.6))*(1-q/25)*(.95 if gap>=10 else .62)
  if j-i>=28 and (n%3!=1 or j-i>55):
   b=ends[(13*n)%len(ends)]
   delta[-w:]+=np.interp(q,np.arange(20),sm(b,1.4))*(q/19)*.86
  if j-i>32:
   for h in range(0,len(delta)-5,28):
    v=holds[(n*31+h*3)%len(holds)]
    k=min(38,len(delta)-h)
    delta[h:h+k]+=.97*v[:k]*np.minimum(1,np.minimum(np.arange(k),np.arange(k)[::-1])/5)
  if j-i>42:delta+=.24*np.sin(2.4*n)*np.sin(np.linspace(0,np.pi,len(delta)))
 change=sm(change,1.15).clip(-2.9,1.4)*strength
 y*=2**(change/12)
 c[:]=np.clip(np.rint((1127*np.log(1+y/700)-self.f0_mel_min)*254/(self.f0_mel_max-self.f0_mel_min)+1),1,255)
 print('Styled vocal segments:',n,flush=True)
 return c,y
Pipeline.get_f0=style
runpy.run_module('rvc.infer.infer',run_name='__main__')
