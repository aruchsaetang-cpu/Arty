"""Third pass: medium, beam 5, no prompt, VAD-free, on the clips whose wording was uncertain."""
import json, os, sys, torch, whisper
torch.set_num_threads(2)
W="/home/user/Arty/local_refs/health/work"; O="/home/user/Arty/shorts/health/transcripts"
m=whisper.load_model("medium",device="cpu")
for c in sys.argv[1:]:
    dst=f"{O}/IMG_{c}.medium_b.json"
    if os.path.exists(dst): continue
    r=m.transcribe(f"{W}/IMG_{c}_16k.wav",language="en",word_timestamps=True,beam_size=5,best_of=5,
        temperature=(0.0,0.2,0.4),condition_on_previous_text=False,initial_prompt=None,verbose=False)
    segs=[dict(s=round(s["start"],3),e=round(s["end"],3),text=s["text"].strip(),
      words=[dict(w=w["word"].strip(),s=round(w["start"],3),e=round(w["end"],3),p=round(w["probability"],3)) for w in s.get("words",[])]) for s in r["segments"]]
    json.dump(dict(clip=c,model="medium_b",segments=segs),open(dst,"w"),indent=1)
    print(c,"|"," / ".join(s["text"] for s in segs),flush=True)
