# Background music, composed here and played with sampled instruments (FluidR3, MIT licence), so it is free to use.
# music.py out.wav [end]   one tune per chapter; it stops just before a punch line and comes back after it (HOLE)
import json,sys,subprocess,os,tempfile,random,wave,numpy as np,mido
o=sys.argv[1];D=json.load(open('data.json'));END=float(sys.argv[2]) if len(sys.argv)>2 else D['D'];SR=48000
C=D['cuts'];at=lambda a:next(c['s'] for c in C if c['a']==a);en=lambda a:next(c['e'] for c in C if c['a']==a)
N={n:i for i,n in enumerate('C C# D Eb E F F# G Ab A Bb B'.split())};Q={'':(0,4,7),'m':(0,3,7),'7':(0,4,10),'m7':(0,3,10),'M7':(0,4,11),'d':(0,3,6)}
def ch(s):
    r=s[:2] if s[1:2] in('#','b') else s[:1];return N[r],Q[s[len(r):]]
# tune: bpm, chords (one a bar), swing, layers. motif = (beat, scale step or None, length) over 2 bars, answered by a variation
SC={'maj':(0,2,4,5,7,9,11),'min':(0,2,3,5,7,8,10)}
T={
 'curious':dict(bpm=96,key=('A','min'),ch='Am Am F E7 Am Dm E7 Am'.split(),pluck=45,bass=32,lead=(71,72),kit='shaker',m=[(0,0,.5),(.5,2,.5),(1.5,4,.5),(3,3,.5),(4,2,.5),(5,1,.5),(6,0,1)],sw=.0),
 'game':dict(bpm=116,key=('C','maj'),ch='C Am F G C Em F G'.split(),pluck=12,bass=33,lead=(80,84),kit='pop',m=[(0,4,.5),(.5,4,.5),(1.5,2,.5),(2,4,1),(3.5,5,.5),(4,4,.5),(5,2,.5),(6,1,1.5)],sw=.0),
 'hustle':dict(bpm=104,key=('F','maj'),ch='F Dm Bb C7 F Dm Gm C7'.split(),pluck=45,bass=32,lead=(71,65),kit='snap',m=[(0,2,.5),(1,2,.5),(1.5,3,.5),(2,4,.5),(3,0,.5),(4,1,.5),(4.5,2,.5),(5.5,1,.5),(6,-3,1)],sw=.16),
 'sleepy':dict(bpm=84,key=('D','min'),ch='Dm Dm Gm A7 Dm Bb Gm A7'.split(),pluck=11,bass=32,lead=(70,60),kit='tick',m=[(0,0,1),(1.5,-1,.5),(2,0,1),(4,2,1),(5,1,.5),(6,-3,1.5)],sw=.2),
 'packs':dict(bpm=112,key=('G','min'),ch='Gm Eb Bb F Gm Eb Cm D7'.split(),pluck=45,bass=33,lead=(12,74),kit='pop',m=[(0,4,.5),(.5,3,.5),(1,2,.5),(2,4,.5),(3,6,.5),(4,4,1),(6,2,.5),(6.5,1,.5)],sw=.0),
 'table':dict(bpm=100,key=('G','maj'),ch='GM7 Em7 Am7 D7 GM7 CM7 Am7 D7'.split(),pluck=24,bass=32,lead=(11,66),kit='bossa',m=[(0,4,1),(1.5,2,.5),(2.5,1,1),(4,2,.5),(4.5,1,.5),(5.5,-1,.5),(6,0,1.5)],sw=.0),
 'warm':dict(bpm=88,key=('C','maj'),ch='C G Am F C G F G'.split(),pluck=0,bass=32,lead=(11,62),kit='shaker',m=[(0,2,1),(1.5,4,.5),(2,4,1),(4,3,1),(5.5,2,.5),(6,1,1.5)],sw=.0)}
PLAN=[(None,'curious'),('19','game'),('31','hustle'),('69','sleepy'),('102','packs'),('122','table'),('151','curious'),('160','warm'),('178','game'),('204','sleepy'),('214','hustle'),('246','warm')]
HOLE=[('1','1'),('7','7'),('30','30')] # music stops for these shots (first, last)
def tune(name,sec):
    t=T[name];R=random.Random(name);bpm=t['bpm'];k0=N[t['key'][0]];sc=SC[t['key'][1]];ev=[];bars=int(sec*bpm/240)+3
    def note(c,b,p,l,v):b+=(t['sw']/2 if abs(b%1-.5)<.01 else 0)+R.gauss(0,.006);ev.append((max(0,b),1,c,p,max(1,min(127,int(v+R.gauss(0,4))))));ev.append((max(0,b)+l*.92,0,c,p,0))
    deg=lambda d,base:base+k0+12*(d//7)+sc[d%7]
    for i in range(bars):
        r,q=ch(t['ch'][i%8]);b=i*4;sec8=(i//8)%4;full=i>=2;br=sec8==2 # third eight bars: thinner, so it breathes
        lo=36+(r if r<8 else r-12)
        for bb,p,v in([(0,0,84),(2,7 if q[2]!=6 else 6,74)]+([(3.5,0,52)] if full and i%2 else [])):note(0,b+bb,lo+p,.8,v)
        chord=[60+(r+x)%12 for x in q]
        if t['kit']=='bossa':pat=[(0,1),(1,1),(1.5,1),(2.5,1),(3.5,1)]
        elif name in('game','packs'):pat=[(x*.5,0) for x in range(8)]
        elif name=='warm':pat=[(x*.5,0) for x in range(0,8)]
        else:pat=[(.0,0),(1,1),(2,0),(3,1),(3.5,0)]
        for j,(bb,whole) in enumerate(pat):
            if br and j%2:continue
            if whole:[note(1,b+bb,p,.4,56) for p in chord]
            else:note(1,b+bb,sorted(chord)[(0,1,2,1)[j%4]]+(12 if j%8==6 else 0),.45,60)
        if full and not br:
            if t['kit']!='tick':
                for bb in(x*.5 for x in range(8)):note(9,b+bb,82 if t['kit'] in('shaker','bossa') else 42,.2,(40 if bb%1 else 28) if t['kit']!='pop' else(34 if bb%1 else 44))
            if t['kit']=='pop':[note(9,b+bb,p,.3,v) for bb,p,v in((0,36,78),(1,37,56),(2,36,70),(2.5,36,50),(3,37,60))]
            if t['kit']=='snap':[note(9,b+bb,p,.3,v) for bb,p,v in((0,36,60),(1,39,40),(2,36,54),(3,39,46))]
            if t['kit']=='tick':[note(9,b+bb,p,.2,v) for bb,p,v in((0,76,34),(1,77,28),(2,76,32),(3,77,28))]
            if t['kit']=='bossa':[note(9,b+bb,37,.2,40) for bb in((0,1.5,3) if i%2 else(1,2.5))]
        if i%2==0 and i>=2 and sec8!=2: # the tune: two bars said, two bars answered, sometimes left out
            v=(i//2)%4
            if v!=3:
                ld=2 if sec8%2==0 else 3
                for bb,d,l in t['m']:
                    d2=d+(0,0,1)[v] if v!=1 or bb<4 else d-1
                    n=deg(d2,60 if t['lead'][0] in(70,) else 72);r2,q2=ch(t['ch'][(i+int(bb//4))%8]);tones=[(r2+x)%12 for x in q2]
                    if l>=1 or bb%4==0:n=min(range(n-3,n+4),key=lambda y:(y%12 not in tones,abs(y-n))) # long notes sit in the chord
                    note(ld,b+bb,n,l,62)
        if name in('sleepy','warm','packs') and full:[note(4,b,p-12*(p>66),3.9,34) for p in chord] # soft pad
    mf=mido.MidiFile(ticks_per_beat=480);tr=mido.MidiTrack();mf.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(bpm)))
    for c,p,vol,pan in((0,t['bass'],96,64),(1,t['pluck'],84,44),(2,t['lead'][0],74,82),(3,t['lead'][1],62 if t['lead'][1]<80 else 44,82),(4,48,70,64)):
        tr.append(mido.Message('program_change',channel=c,program=p));tr.append(mido.Message('control_change',channel=c,control=7,value=vol));tr.append(mido.Message('control_change',channel=c,control=10,value=pan));tr.append(mido.Message('control_change',channel=c,control=91,value=40))
    tr.append(mido.Message('control_change',channel=9,control=7,value=70));last=0
    for b,on,c,p,v in sorted(ev):
        x=int(b*480);tr.append(mido.Message('note_on' if on else 'note_off',channel=c,note=p,velocity=v,time=x-last));last=x
    d=tempfile.mkdtemp();mf.save(d+'/a.mid');subprocess.run(['fluidsynth','-ni','-q','-g','.7','-r',str(SR),'-F',d+'/a.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',d+'/a.mid'],check=True,capture_output=True)
    w=wave.open(d+'/a.wav');a=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2)[:int(sec*SR)].astype('f4')/32768;return a/np.sqrt((a**2).mean())*.1
if __name__=='__main__':
    m=np.zeros((int(END*SR)+SR,2),'f4');P=[(0 if a is None else at(a),n) for a,n in PLAN]
    P=[p for p in P if p[0]<END]
    for i,(s,n) in enumerate(P):
        e=P[i+1][0] if i+1<len(P) else END;a=tune(n,e-s+.5);f=int(.5*SR);a[-f:]*=np.linspace(1,0,f)[:,None];a[:480]*=np.linspace(0,1,480)[:,None];j=int(s*SR);k=min(len(a),len(m)-j);m[j:j+k]+=a[:k]
    g=np.ones(len(m),'f4')
    for a,b in HOLE:
        s,e=at(a),en(b)
        if s<END:i,j=int(s*SR),int(e*SR);f=int(.12*SR);g[i-f:i]*=np.linspace(1,0,f);g[i:j]=0;g[j:j+2400]=np.linspace(0,1,len(g[j:j+2400]))
    m=(m*g[:,None])[:int(END*SR)];w=wave.open(o,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(m,-1,1)*32767).astype('<i2').tobytes());print(o,P,'peak %.2f'%abs(m).max())
