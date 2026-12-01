"""B. Whisper transcripts per clip, word timestamps.  python3 shorts/health/tools/transcribe.py [model] [tag]
Pass 1: medium (names-only prompt, so spellings of Arty/Poom/Zen/Cel are right; no script text is fed in).
Pass 2: small.en with no prompt, used only as an independent check (diff in match.py).
Writes shorts/health/transcripts/<clip>.<tag>.json. Resumable."""
import glob, json, os, sys
import torch, whisper
torch.set_num_threads(int(os.environ.get("THREADS", "3")))
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.path.join(HERE, "../../local_refs/health/work")
OUT = os.path.join(HERE, "transcripts"); os.makedirs(OUT, exist_ok=True)
model_name = sys.argv[1] if len(sys.argv) > 1 else "medium"
tag = sys.argv[2] if len(sys.argv) > 2 else model_name
prompt = "Arty, Poom, Zen and Cel talk about ego, empathy and communication." if tag == "medium" else None
m = whisper.load_model(model_name, device="cpu")
for wav in sorted(glob.glob(os.path.join(WORK, "*_16k.wav"))):
    clip = os.path.basename(wav).replace("_16k.wav", "")
    dst = os.path.join(OUT, f"{clip}.{tag}.json")
    if os.path.exists(dst): continue
    r = m.transcribe(wav, language="en", word_timestamps=True, initial_prompt=prompt, condition_on_previous_text=False,
                     temperature=0.0, no_speech_threshold=0.6, verbose=False)
    segs = [dict(s=round(s["start"], 3), e=round(s["end"], 3), text=s["text"].strip(), no_speech=round(s["no_speech_prob"], 3),
                 logprob=round(s["avg_logprob"], 3),
                 words=[dict(w=w["word"].strip(), s=round(w["start"], 3), e=round(w["end"], 3), p=round(w["probability"], 3))
                        for w in s.get("words", [])]) for s in r["segments"]]
    json.dump(dict(clip=clip, model=model_name, segments=segs), open(dst, "w"), indent=1)
    print(clip, "|", " / ".join(s["text"] for s in segs), flush=True)
