import shutil
import numpy as np,subprocess,tempfile,soundfile as sf,os
from pathlib import Path
def stretch(x,s,points):
 # Align overlapping frames by normalized waveform correlation near each target.
 from scipy.signal import correlate
 hop=round(s*.02)
 radius=round(s*.009)
 src,dst=np.array([(round(t*s),round((t+l)*s)) for t,l in points]).T
 y=np.zeros(len(x)+2*hop,dtype='float32')
 buf=np.pad(x,(radius,2*hop+radius))
 ramp=np.sin(np.linspace(0,np.pi/2,hop))**2
 for t in range(0,len(x),hop):
  pos=round(np.interp(t,dst,src))
  if t and pos!=t:
   region=buf[pos:pos+2*radius+hop]
   energy=np.r_[0,np.cumsum(region.astype(float)**2)]
   score=correlate(region,y[t:t+hop],mode='valid')/np.sqrt(energy[hop:]-energy[:-hop]+1e-10)
   pos+=int(np.argmax(score))-radius
  frame=buf[pos+radius:pos+radius+2*hop]
  if t:
   y[t:t+hop]+=ramp*(frame[:hop]-y[t:t+hop])
  else:
   y[:hop]=frame[:hop]
  y[t+hop:t+2*hop]=frame[hop:]
 return y[:len(x)]

def apply(x,s,starts,strength=1):
 if strength==0:return x
 points=[(0,0)]
 for i,t in enumerate(starts):
  if t<1 or t>len(x)/s-1.9 or t<points[-1][0]+.42:continue
  lag=strength*[.075,.023,.049,-.019,.067,.039,.085,.032][i%8]
  points.extend([(t-.4,0),(t,lag),(t+.38,lag*.95),(t+1.34,0)])
  a=int(t*s);b=a+int(.7*s)
  x[a:b]*=10**((1.55 if i%3==0 else .75)*strength*np.sin(np.linspace(0,np.pi,b-a))**2/20)
 points.append((len(x)/s,0))
 if len(points)==2:return x
 if not shutil.which('rubberband'):
  return stretch(x,s,points)
 with tempfile.TemporaryDirectory() as tmp:
  p=Path(tmp)
  np.savetxt(p/'map.txt',[(round(t*s),round((t+l)*s)) for t,l in points[1:]],fmt='%d')
  sf.write(p/'v.wav',x,s,'FLOAT')
  subprocess.run(['rubberband','-q','-3','-t','1','-M',str(p/'map.txt'),str(p/'v.wav'),str(p/'out.wav')],check=True)
  y,sr=sf.read(p/'out.wav',dtype='float32')
  assert sr==s
  return np.pad(y[:len(x)],(0,max(0,len(x)-len(y))))
if __name__=='__main__':
 import sys
 x,s=sf.read(sys.argv[1],dtype='float32')
 a=np.sqrt(np.mean(x[:len(x)//(s//100)*(s//100)].reshape(-1,s//100)**2,1))
 ix=np.flatnonzero(a>np.percentile(a,95)*.12)
 starts=ix[np.diff(ix,prepend=-99)>14]/100
 y=apply(x,s,starts,float(os.getenv('STYLE','0.45')))
 from articulation import apply_parts
 y=apply_parts(y,s,float(os.getenv('PRON','0.7')),float(os.getenv('BREATH','0.65')))
 sf.write(sys.argv[2],y*.92/max(.01,np.max(abs(y))),s,'PCM_24')
