"""Whisper word-timestamp transcription of the Gatsby film dialogue (ASR copy only; the source stays untouched).
    python3 shorts/gatsby/transcribe.py MODEL [TAG] [--beam]
Reads work/asr16k.wav (16 kHz mono, made by `ffmpeg -i gatsby_src.mov -vn -ac 1 -ar 16000 work/asr16k.wav`),
writes work/whisper_<TAG>.json: [{s, e, text, words: [{w, s, e, p}]}].
Runs on 2 CPU threads (another job renders on this box)."""
import json, os, sys, torch, whisper
torch.set_num_threads(2)
HERE = os.path.dirname(os.path.abspath(__file__))
model_name = sys.argv[1]; tag = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else model_name
beam = "--beam" in sys.argv
# names/context only as a spelling hint for the decoder (it does not force words that are not spoken)
PROMPT = "Nick Carraway, Jay Gatsby, Mr. Wolfsheim, Klipspringer, Henry Gatz, Jimmy, Owl Eyes, the minister. Amen."
m = whisper.load_model(model_name)
kw = dict(language="en", word_timestamps=True, condition_on_previous_text=False, fp16=False, initial_prompt=PROMPT,
          temperature=0.0 if beam else (0.0, 0.2, 0.4, 0.6), no_speech_threshold=0.5, compression_ratio_threshold=2.4)
if beam: kw.update(beam_size=5, best_of=5)
r = m.transcribe(os.path.join(HERE, "work", "asr16k.wav"), **kw)
segs = [dict(s=round(s["start"], 3), e=round(s["end"], 3), text=s["text"].strip(), nsp=round(s["no_speech_prob"], 3),
             lp=round(s["avg_logprob"], 3),
             words=[dict(w=w["word"].strip(), s=round(w["start"], 3), e=round(w["end"], 3), p=round(w["probability"], 3))
                    for w in s.get("words", [])]) for s in r["segments"]]
json.dump(segs, open(os.path.join(HERE, "work", f"whisper_{tag}.json"), "w"), indent=1)
for s in segs: print(f'{s["s"]:7.2f}-{s["e"]:7.2f} {s["text"]}')
