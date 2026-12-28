# Pick wolf footage for every wolf cut in data.json: forward only, camera far from the face, never the same bit twice in a row.
# wide.py data.json voice_cut16.wav   (each build.py calls this last)
import json,sys,wave,hashlib
W={'09_open_palm':(.2,9.9),'10_push_in_closeup':(.2,3.2),'02_hands_together':(.2,2.8),'08_point_at_you':(.2,4.4),'07_count_123':(.2,9.85),'01_wave':(.3,7)} # seconds where the head is still small
def wide(f,wav):
    D=json.load(open(f));w=wave.open(wav);sr=w.getframerate();a=w.readframes(w.getnframes());used={};n=0;pv=None
    for c in D['cuts']:
        if c['n']!='W':continue
        L=c['e']-c['s'];n+=1;own=c.get('want',c['clip']);c['want']=own;best=None
        for k,(lo,hi) in W.items():
            if k!=own and k in('07_count_123','01_wave'):continue # gestures only where the script asks
            touch=pv and abs(pv['e']-c['s'])<.01;s=lo
            if touch and k[:2]=='08':hi=9
            if touch and pv['clip']==k and pv['hi']+L<=hi:s=pv['hi'] # the take simply runs on
            while s+L<=hi+1e-6:
                b=range(int(s*4),int((s+L)*4)+1);b=list(b);v=sum(min(n-used.get((k,i),-9),6) for i in b)/len(b)
                if touch and pv['clip']==k:v+=4 if abs(s-pv['hi'])<.01 else -5
                if k!=own and k[:2]=='08':v-=1.5
                v+=(4 if k==own and k[:2] in('07','01','08') else .5 if k==own else 0)
                if best is None or v>best[0]+1e-6:best=(v,k,s)
                s+=.25
        assert best,(c['s'],L);_,k,s=best
        for i in range(int(s*4),int((s+L)*4)+1):used[k,i]=n
        pv=c;c['clip'],c['lo'],c['hi'],c['z']=k,round(s*24)/24,round(s*24)/24+L,1
        if c.get('d') is not None or 'd' in c:c['d']=k[:2]+'_'+hashlib.md5(a[int(c['s']*sr)*2:int(c['e']*sr)*2]+json.dumps(['v3',c['box'],k,c['lo'],round(L,3),c['s']]).encode()).hexdigest()[:10]
    json.dump(D,open(f,'w'),ensure_ascii=False,separators=(',',':'));return D
if __name__=='__main__':
    from collections import Counter
    D=wide(*sys.argv[1:]);print(Counter(c['clip'] for c in D['cuts'] if c['n']=='W'))
