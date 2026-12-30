# Pieces of the voice -> edl.json (voice), data.json (scene times), sfx.json (one sound for each text). 30 seconds.
# v.wav = the long clip's voice. NEW lines are recorded later (new_voice.txt): until then each is a quiet gap of the guessed length.
# When the recording is there: append it to v.wav and put its (start, end) seconds in NEW instead of the length.
# The ending is held back on purpose: the real plate arrives under a lid and the full clip shows it.
import json
NEW=dict(hook=2.4,name=2.6,stop=2.3)
SEG=dict(hook=0,own=(7.39,10.33),seat=(12.45,13.76),plan=(13.9,18.52),go=(24.46,25.81),gone=(26.16,27.62),many=(36.8,38.03),less=(38.63,39.66),if_=(40.7,41.85),more=(42.38,43.23),end=(43.9,44.14),name=0,eat=(5.64,6.58),mount=(155.46,156.38),plate=(161.12,162.56),stop=0)
PAUSE=dict(end=.2,mount=.2,plate=.08);D=30.0
t=0;at={};edl=[]
for k,q in SEG.items():
    q=q or NEW[k];at[k]=round(t,3)
    if isinstance(q,tuple):a=max(0,q[0]-.04);n=q[1]+.07-a;edl.append([round(a,3),round(a+n,3),round(t,3)])
    else:n=q
    t+=n+PAUSE.get(k,.03)
SC='hook own seat plan go many less if_ name mount plate stop'.split();T=[at[s] for s in SC]+[D]
SND=[(.05,'whoosh_user'),(1.15,'shutter_user'),('own','bloop_user'),(at['own']+1.6,'click_user'),('seat','shutter_user'),(at['seat']+.55,'bloop_user'),('plan','shutter_user'),(at['plan']+1.95,'whoosh_user'),(at['plan']+3,'bloop_user'),('go','whoosh_user'),(at['gone']+.6,'click_user'),('many','shutter_user'),(at['many']+.6,'shutter_user'),('less','bloop_user'),('if_','click_user'),('more','whoosh_user'),('end','bloop_user'),('name','whoosh_user'),(at['name']+1.3,'click_user'),('eat','kaching'),('mount','whoosh_user'),('plate','whoosh_user'),(at['stop']+.4,'shutter_user'),(at['stop']+1.1,'click_user')]
json.dump(edl,open('edl.json','w'));json.dump([[f,at.get(x,x) if isinstance(x,str) else x,-5 if f!='kaching' else -4,1.6] for x,f in SND],open('sfx.json','w'))
json.dump(dict(D=D,at=at,sc=[[s,T[i],T[i+1]] for i,s in enumerate(SC)],cuts=[]),open('data.json','w'));print('voice ends',round(t,2),[(s,round(T[i],1)) for i,s in enumerate(SC)])
