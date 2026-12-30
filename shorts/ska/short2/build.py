# Pieces of the long clip's voice (v.wav, seconds) -> edl.json (voice), data.json (scene times), sfx.json (one sound for each text).
# The ending is held back on purpose: the real plate arrives under a lid and the full clip shows it.
import json
SEG=dict(p=(0,1.76),name=(2.26,5.33),eat=(5.64,6.58),own=(7.39,10.33),big=(10.86,12.22),seat=(12.45,13.76),plan=(13.9,18.52),go=(24.46,25.81),gone=(26.16,27.62),sign=(28.37,29.52),bye=(30.1,31.36),fan=(31.95,34.07),shut=(34.66,35.67),many=(36.8,38.03),less=(38.63,39.66),if_=(40.7,41.85),more=(42.38,43.23),end=(43.9,44.14),why=(45.09,46.05),same=(46.98,48.99),four=(49.22,50.95),f1=(52.17,52.68),f2=(53.38,54.35),f3=(55.04,55.83),f4=(56.28,57.62),see=(58.46,60.67),diff=(61.29,62.32),not_=(62.61,63.64),ask=(150.65,151.27),hear=(151.7,153.43),head=(153.85,154.74),mount=(155.46,156.38),tall=(156.84,158.97),plate=(161.12,162.56))
PAUSE=dict(eat=.25,plan=.2,shut=.3,end=.3,why=.3,f4=.15,not_=.3,head=.2,tall=.25,plate=.1);TAIL=3.6
t=0;at={};edl=[]
for k,(a,b) in SEG.items():a=max(0,a-.04);b+=.07;at[k]=round(t,3);edl.append([round(a,3),round(b,3),round(t,3)]);t+=b-a+PAUSE.get(k,.05)
at['stop']=round(t,3);D=round((t+TAIL)*24)/24
SC='p own big plan go sign fan many if_ why same see ask mount plate stop'.split();T=[at[s] for s in SC]+[D]
SND=[(0,'kaching'),('eat','whoosh_user'),('own','bloop_user'),(at['own']+1.7,'click_user'),('big','shutter_user'),('seat','bloop_user'),(at['plan']+2.9,'whoosh_user'),('go','whoosh_user'),(at['gone']+.7,'click_user'),('sign','bloop_user'),('bye','click_user'),('fan','shutter_user'),('shut','whoosh_user'),('many','bloop_user'),('less','click_user'),('if_','bloop_user'),('more','whoosh_user'),('end','click_user'),('why','bloop_user'),('same','shutter_user'),('four','bloop_user'),('f1','click_user'),('f2','click_user'),('f3','click_user'),('f4','click_user'),('see','whoosh_user'),('not_','bloop_user'),('hear','bloop_user'),('head','click_user'),('mount','whoosh_user'),(at['tall']+1,'bloop_user'),('plate','whoosh_user'),(at['stop']+.55,'shutter_user'),(at['stop']+1.15,'click_user')]
json.dump(edl,open('edl.json','w'));json.dump([[f,at.get(x,x) if isinstance(x,str) else x,-5 if f!='kaching' else -4,1.6] for x,f in SND],open('sfx.json','w'))
json.dump(dict(D=D,at=at,sc=[[s,T[i],T[i+1]] for i,s in enumerate(SC)],cuts=[]),open('data.json','w'));print('D',D,[(s,round(T[i],1)) for i,s in enumerate(SC)])
