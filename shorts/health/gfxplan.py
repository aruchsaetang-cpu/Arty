"""Plan + render the motion-graphics items (alpha PNG sequences in local_refs/health/gfx) -> out/gfx_manifest.json.
Only concepts the actors say; positions chosen on contact sheets so cards stay off faces (upper-left / upper-right)."""
import json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import gfx
BODY0=4.2
edl=json.load(open(HERE+"/EDL.json"))["segments"]
def tl(clip,t):
    best=None
    for s in edl:
        if s["clip"]=="IMG_"+clip and s["src_in"]-0.3<=t<=s["src_out"]+0.1: best=s
    return BODY0+best["tl_in"]+max(t,best["src_in"])-best["src_in"], best
UL=(60,70); UR=lambda w:(1920-60-w,70)
def card(id,clip,t,dur,pos,**spec): 
    st,_=tl(clip,t); return dict(id=id,start=round(st,3),dur=dur,x=pos[0],y=pos[1],spec=spec)
name=lambda id,clip,t,dur,n,c:card(id,clip,t,dur,UL,title=n,color=c,w=330,h=84,tsize=44,ty=16,anim="slide")
items=[
 name("n_arty","8372",0.25,2.2,"ARTY","coral"),
 name("n_poom","8372",2.6,2.0,"POOM","blue"),
 name("n_cel","8375",6.0,2.2,"CEL","gold"),
 name("n_zen","8380",2.5,2.2,"ZEN","teal"),
 card("c_aggr","8379",4.8,2.0,UL,title="AGGRESSIVE",sub="Arty's way of communicating",icon="bubble_bang",color="coral",w=600,h=118,anim="pop"),
 card("c_pass","8379",8.5,2.0,UL,title="PASSIVE",sub="Poom hides his feelings",icon="bubble_dots",color="blue",w=600,h=118,anim="pop"),
 card("c_active","8391",16.05,5.0,UL,title="ACTIVE LISTENING",icon="ear",color="gold",w=600,h=262,by=108,tsize=38,ty=24,anim="pop",
      bullets=[("Pay attention",17.70-16.05),("Don't interrupt",18.98-16.05),("Check that you understand",19.46-16.05)]),
 card("c_ego","8401",0.3,3.1,UR(740),title="EGO",sub="caring more about winning than understanding",icon="scales",color="coral",w=740,h=118,anim="pop",side="right"),
 card("c_emp","8397",0.3,3.3,UR(700),title="EMPATHY",sub="trying to understand how someone feels",icon="heart",color="teal",w=700,h=118,anim="pop",side="right"),
 card("c_asrt","8399",0.4,3.5,UR(700),title="ASSERTIVE",sub="expressing your feelings respectfully",icon="bubble",color="sky",w=700,h=118,anim="pop",side="right"),
 card("c_al2","8396",0.5,3.4,UR(660),title="ACTIVE LISTENING",sub="giving others a chance to speak",icon="ear",color="gold",w=660,h=118,anim="pop",side="right"),
]
if __name__=="__main__":
    out="/home/user/Arty/local_refs/health/gfx"; os.makedirs(out,exist_ok=True); man=[]
    only=sys.argv[1:]
    for k,it in enumerate(items):
        if only and it["id"] not in only: continue
        man.append(gfx.render_item(it,out,seed=k+1)); print("rendered",it["id"],it["start"],flush=True)
    if not only: json.dump(man,open(HERE+"/out/gfx_manifest.json","w"),indent=1)
