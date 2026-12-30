# Pieces of the long clip's voice (v.wav, seconds) -> edl.json (voice), data.json (scene times), sfx.json (one sound for each text).
# The ending is held back on purpose: the real plate arrives under a lid and the full clip shows it.
import json
SEG=dict(shut=(34.66,35.67),name=(64.05,65.84),own=(66.44,68.1),plan=(13.9,18.52),many=(36.8,38.03),less=(38.63,39.66),hear=(151.7,153.43),mount=(155.46,156.38),plate=(161.12,162.56))
PAUSE=dict(shut=.12,own=.12,plan=.1,less=.2,hear=.1,mount=.35,plate=.1);TAIL=0
t=0;at={};edl=[]
for k,(a,b) in SEG.items():a=max(0,a-.04);b+=.07;at[k]=round(t,3);edl.append([round(a,3),round(b,3),round(t,3)]);t+=b-a+PAUSE.get(k,.05)
at['stop']=round(t,3);D=20.0
SC='shut name own plan many less hear mount plate stop'.split();T=[at[s] for s in SC]+[D]
SND=[(0,'whoosh_user'),('name','shutter_user'),(at['name']+.75,'click_user'),('own','bloop_user'),(at['own']+.85,'click_user'),('plan','shutter_user'),(at['plan']+1.95,'whoosh_user'),(at['plan']+3,'bloop_user'),('many','shutter_user'),(at['many']+.62,'shutter_user'),('less','bloop_user'),('hear','whoosh_user'),(at['hear']+.95,'kaching'),('mount','whoosh_user'),('plate','whoosh_user'),(at['stop']+.4,'shutter_user'),(at['stop']+.95,'click_user')]
json.dump(edl,open('edl.json','w'));json.dump([[f,at.get(x,x) if isinstance(x,str) else x,-5 if f!='kaching' else -4,1.6] for x,f in SND],open('sfx.json','w'))
json.dump(dict(D=D,at=at,sc=[[s,T[i],T[i+1]] for i,s in enumerate(SC)],cuts=[]),open('data.json','w'));print('D',D,[(s,round(T[i],1)) for i,s in enumerate(SC)])
