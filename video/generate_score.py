#!/usr/bin/env python3
"""Generate a 25-second original scene-changing instrumental score (stdlib only)."""
import math, random, wave, struct
from array import array
SR=22050; DURATION=25.0; N=int(SR*DURATION); mix=array('f',[0.0])*N; random.seed(41)
def tone(freq,start,dur,amp,kind="sine",decay=2.2):
 a=max(0,int(start*SR)); b=min(N,int((start+dur)*SR))
 if b<=a:return
 phase=0.0; step=2*math.pi*freq/SR
 for i in range(a,b):
  x=(i-a)/SR; env=min(1.0,x*24)*math.exp(-decay*x)
  if kind=="saw":
   v=2*((freq*x)%1)-1; v=.68*v+.32*math.sin(phase)
  elif kind=="tri":v=2*abs(2*((freq*x/2)%1)-1)-1
  else:v=math.sin(phase)
  mix[i]+=v*env*amp; phase+=step
def hit(start,dur=.16,amp=.1,low=False):
 a=max(0,int(start*SR)); b=min(N,int((start+dur)*SR)); last=0.0
 for i in range(a,b):
  x=(i-a)/max(1,b-a); noise=random.uniform(-1,1)
  if not low:noise=(noise-last)*.72
  last=noise; mix[i]+=noise*math.exp(-x*8)*amp
# 0–5: cinematic warm pads and piano-like two-note pulses.
for f in (110,164.81,220,329.63):tone(f,0,5.1,.045,decay=.24)
for beat in (.35,1.25,2.15,3.05,3.95,4.55):
 tone(440,beat,.7,.14,decay=3.4);tone(659.25,beat+.08,.58,.055,decay=3.8)
# 5–11: energetic electronic breakbeat.
for beat in [5+i*.5 for i in range(12)]:
 tone(55,beat,.32,.28,decay=11);hit(beat,.18,.14);hit(beat+.25,.13,.08)
for j in range(24):tone((110,146.83,174.61,220)[j%4],5+j*.25,.19,.045,"saw",7)
# 11–17: glitch arpeggio and digital bass.
scale=(440,523.25,659.25,783.99,987.77,1174.66)
for j in range(48):
 beat=11+j*.12;tone(scale[(j*3+j//4)%len(scale)],beat,.18,.10,"tri",9)
 if j%4==0:hit(beat,.10,.09)
for i in range(12):tone(65.41,11+i*.5,.28,.2,decay=9)
# 17–21: uplifting synthwave lift.
for i in range(8):
 beat=17+i*.5;tone(55,beat,.38,.26,decay=8);tone(220,beat+.12,.3,.10,"saw",6)
 if i%2==0:hit(beat,.15,.12)
for beat in (17,18,19,20):tone(440,beat,.5,.06,decay=5)
# 21–25: cinematic chord resolution.
for f in (130.81,196.0,261.63,392.0,523.25):tone(f,21,3.8,.075,decay=.72)
for beat in (21,22,23,24):
 tone(392,beat,.65,.13,decay=3.5);tone(587.33,beat+.06,.58,.08,decay=3.8)
hit(24.05,.8,.13,low=True)
for boundary in (5,11,17,21):
 a=int((boundary-.42)*SR);b=min(N,int((boundary+.12)*SR))
 for i in range(a,b):
  x=(i-a)/max(1,b-a);mix[i]+=random.uniform(-1,1)*x*x*.045
for i in range(N):
 t=i/SR;fade=min(1.0,t/.35,(DURATION-t)/.72);mix[i]=math.tanh(mix[i]*1.45)*max(0.0,fade)
peak=max(abs(v) for v in mix) or 1;gain=.88/peak
with wave.open("video/chatgpt-intro-score.wav","wb") as w:
 w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);frames=bytearray()
 for v in mix:
  s=max(-32767,min(32767,int(v*gain*32767)));frames+=struct.pack("<hh",s,int(s*.985))
 w.writeframes(frames)
print("Generated 25-second stereo original soundtrack.")
