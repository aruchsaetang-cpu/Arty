# 30 seconds to the owner's script (script.txt). The voice is not recorded yet: scene lengths are guesses and edl.json is empty.
# When the recording is there: put (start, end) seconds of each line in v.wav into edl.json and match SC to them.
# The ending is held back on purpose: the plate stays under its lid and the full clip shows it.
import json
SC=dict(hook=3.4,open=4.0,hundred=3.8,fame=4.0,problem=3.0,name=3.0,mount=2.8,ask=3.0,stop=3.0)
t=0;sc=[]
for k,n in SC.items():sc.append([k,round(t,3),round(t+n,3)]);t+=n
D=30.0;assert abs(t-D)<.01;at={k:a for k,a,b in sc}
SND=[('hook',.05,'whoosh_user'),('hook',.55,'shutter_user'),('hook',1.45,'st_gate'),('open',0,'shutter_user'),('open',.9,'bloop_user'),('open',1.4,'click_user'),('hundred',.1,'whoosh_user'),('hundred',1.6,'bloop_user'),('hundred',1.9,'click_user'),('fame',0,'bloop_user'),('fame',1.6,'whoosh_user'),('problem',0,'shutter_user'),('problem',.5,'shutter_user'),('problem',.9,'bloop_user'),('name',0,'whoosh_user'),('mount',0,'whoosh_user'),('mount',.9,'click_user'),('ask',0,'whoosh_user'),('ask',1.1,'bloop_user'),('stop',.1,'shutter_user'),('stop',.7,'click_user')]
json.dump([],open('edl.json','w'));json.dump([[f,round(at[s]+o,3),-5 if f!='kaching' else -4,1.6] for s,o,f in SND],open('sfx.json','w'))
json.dump(dict(D=D,at=at,sc=sc,cuts=[]),open('data.json','w'));print('D',D,[(k,a) for k,a,b in sc])
