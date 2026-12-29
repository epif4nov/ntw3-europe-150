import numpy as np,wave,zipfile
from pathlib import Path
r=np.random.default_rng(1809);sr=44100
y=np.zeros((sr*9,2))
def shot(at,pan,amp,gun):
 t=np.arange(sr*3)/sr;n=r.normal(size=len(t))
 def smooth(w):
  return np.convolve(n,np.ones(w)/np.sqrt(w),'same')
 a=n*np.exp(-t*95)+smooth(10)*np.exp(-t*22)*.65+smooth(100 if gun else 29)*np.exp(-t*(4 if gun else 11))*.62
 if gun:a+=np.sin(2*np.pi*(44*t+4*(1-np.exp(-21*t))))*np.exp(-t*6)*.78
 for dt,g,p in [(0,1,pan),(.17,.18,-pan),(.37,.1,.4),(.61,.065,-.5)]:
  i=int(sr*(at+dt));y[i:i+len(t)]+=a[:,None]*amp*g*np.sqrt([(1-p)/2,(1+p)/2])
shot(.35,-.35,1,True)
for i in range(32):shot(2.5+r.random()**2*.85,r.uniform(-.95,.95),.14,False)
shot(4.29,.55,.78,True);shot(4.8,-.4,.46,True)
with wave.open('outputs/Volley.wav','wb') as f:
 f.setparams((2,2,sr,0,'NONE',''));f.writeframes((np.tanh(y*.83)*28700).astype('<i2').tobytes())
with zipfile.ZipFile('outputs/Atelier.zip') as z:assert not z.testzip()
