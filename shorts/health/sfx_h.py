"""Synth sound for the Health intro and outro (modest levels). Helpers from shorts/gatsby/sfx_intro.py.
  python3 shorts/health/sfx_h.py -> out/intro.wav, out/outro.wav"""
import os, sys
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.path.insert(0,HERE+"/../gatsby")
from sfx_intro import SR,rng,lp,hp,bp,place,reverb_ir,reverb,boom,whoosh,shimmer,write
from timing_h import INTRO,OUTRO,t
def pad(dur,freqs,amp):
    n=int(dur*SR); tt=np.arange(n)/SR; s=np.zeros(n)
    for i,f in enumerate(freqs):
        for det in (-0.12,0.12):
            ph=2*np.pi*(f+det)*tt+rng.uniform(0,6); s+=(2*((ph/(2*np.pi))%1)-1)/(1+i)
    return lp(s,520)*(1+0.12*np.sin(2*np.pi*0.3*tt))*amp
def intro():
    T=INTRO; n=int(T["N"]/30*SR); buf=np.zeros((n,2)); ir=reverb_ir(2.5,2.0,5000); hit=t(T["HIT"])
    m=int(hit*SR); tm=np.arange(m)/SR
    rise=bp(rng.normal(0,1,m),300,6000)*(tm/hit)**3*0.25*np.minimum(1,(hit-tm)/0.01)
    place(buf,rise,0.0)
    place(buf,reverb(boom(1.8,70,34,0.7),ir,0.3),hit)
    place(buf,whoosh(0.5,0.15,7000,400,0.35),t(T["ZOOM0"]))
    place(buf,reverb(shimmer(2.0,0.22,659.25),ir,0.5),t(T["LAND"]),pan=0.15)
    tt=np.arange(len(buf))/SR; buf*=np.clip((t(T["FADE1"])-tt)/0.5,0,1)[:,None]
    write(HERE+"/out/intro.wav",buf)
def outro():
    T=OUTRO; n=int(T["N"]/30*SR); buf=np.zeros((n,2)); ir=reverb_ir(3.5,3.0,4500); hit=t(T["HIT"]); tt=np.arange(n)/SR
    d=pad(n/SR,(65.41,98.0,130.81,164.81),0.14)*np.clip(tt/1.0,0,1)**2
    place(buf,reverb(d,ir,0.4),0.0)
    place(buf,reverb(boom(2.6,62,34,0.9),ir,0.4),hit)
    place(buf,reverb(shimmer(3.0,0.30,523.25),ir,0.6),hit+0.02,pan=-0.2)
    place(buf,reverb(shimmer(3.0,0.22,783.99),ir,0.6),hit+0.30,pan=0.25)
    buf*=np.clip((t(T["FADE1"])-tt)/(t(T["FADE1"])-t(T["FADE0"])),0,1)[:,None]**1.6
    write(HERE+"/out/outro.wav",buf)
if __name__=="__main__": intro(); outro()
