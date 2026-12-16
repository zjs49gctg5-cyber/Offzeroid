from pathlib import Path
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
from scipy.ndimage import binary_closing,gaussian_filter1d
parts=Path(__file__).resolve().parent/'voice_parts'
def read(k,s):
 x,r=sf.read(parts/(k+'.wav'),always_2d=True)
 return resample_poly(x.mean(1),s,r)
def runs(m):
 return np.flatnonzero(np.diff(np.r_[0,m,0])).reshape(-1,2)
def rms(y):return max(1e-8,np.mean(y*y)**.5)
def edge(n,b):
 return np.minimum(1,np.minimum(np.arange(n),np.arange(n)[::-1])/b)**1.5
def apply_parts(x,s,pron,breath):
 if not pron and not breath:return x
 h=s//100
 def energy(x):return np.sqrt(np.mean(x[:len(x)//h*h].reshape(-1,h)**2,1)+1e-12)
 def band(y,hz):return sosfilt(butter(3,hz,'highpass',fs=s,output='sos'),y)
 a=energy(x);ref=np.percentile(a,95)
 if ref<1e-5:return x
 high=energy(band(x,3300));top=energy(band(x,5750))
 sounds={k:read(k,s) for k in ('s','sh','S134','S135','B046','B056','C053','B022')}
 c=0
 if pron:
  for i,j in runs(binary_closing((high>.54*a)&(a>.055*ref),iterations=1)):
   if not 4<=j-i<=24:continue
   key='s' if np.mean(top[i:j]/a[i:j])>.52 else 'sh'
   if key=='s' and j+16<len(a) and max(a[j+3:j+16])<.1*ref:
    key=['S134','S135'][c%2]
   dur=(j-i)*h
   v=sounds[key]
   v=v[:min(len(v),dur)]
   n0=len(v);u=x[i*h:i*h+n0]
   w=edge(n0,.012*s)*pron*.47
   u[:]=u*(1-w*.63)+band(v,1900)*w*min(rms(u)/rms(v),3)
   c+=1
 added=[]
 if breath:
  active=a>max(.0003,.062*ref)
  for i,j in runs(~active):
   if j-i<31 or j+28>=len(a) or j<150 or (added and j-added[-1][0]<610):continue
   if np.max(a[j:j+28])<ref*.27 or np.max(a[max(0,i-650):i],initial=0)<.19*ref:continue
   if np.max(a[j-17:j])>ref*.045:continue
   key=['B022','B056','C053','B046'][len(added)%4]
   v=band(sounds[key],300)
   size=min(len(v),int(.54*s),(j-i-9)*h)
   v=v[:size]*edge(size,.063*s)
   end=(j-4)*h
   x[end-size:end]+=v*ref*.108*breath/rms(v)
   added.append((int(j),key))
 print('sibilants',c,'breaths',[(round(i/100,2),k) for i,k in added])
 return x
