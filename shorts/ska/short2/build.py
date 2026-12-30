# 30 seconds to the owner's script (script.txt) and the owner's voice file (not in this repo). Scene starts and word times follow the voice.
# edl.json: the whole voice from 0. main.js holds the word times inside each scene.
# The ending is held back on purpose: the plate stays under its lid and the full clip shows it.
import json
START=dict(hook=0,open=3.08,hundred=7.56,fame=11.5,problem=15.25,name=17.72,mount=20.5,ask=24.15,stop=27.8)
D=30.0;K=list(START);sc=[[k,START[k],START[K[i+1]] if i+1<len(K) else D] for i,k in enumerate(K)];at=START
SND=[('hook',.05,'whoosh_user'),('hook',1.15,'st_gate'),('hook',2,'shutter_user'),('open',0,'shutter_user'),('open',1.5,'bloop_user'),('hundred',.1,'whoosh_user'),('hundred',1.2,'bloop_user'),('hundred',3.15,'click_user'),('fame',0,'bloop_user'),('fame',2.34,'whoosh_user'),('problem',0,'shutter_user'),('problem',1.3,'bloop_user'),('name',0,'whoosh_user'),('mount',0,'whoosh_user'),('mount',2,'click_user'),('ask',0,'whoosh_user'),('ask',2.15,'bloop_user'),('stop',.1,'shutter_user'),('stop',.95,'click_user')]
json.dump([[0,29.18,0]],open('edl.json','w'));json.dump([[f,round(at[s]+o,3),-5,1.6] for s,o,f in SND],open('sfx.json','w'))
json.dump(dict(D=D,at=at,sc=sc,cuts=[]),open('data.json','w'));print('D',D,[(k,a) for k,a,b in sc])
