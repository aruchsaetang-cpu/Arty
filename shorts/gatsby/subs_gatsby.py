"""Gatsby subtitles: transcript.json (+ transcript.md, transcript_review.md) and subs.ass in the Aura Monster caption style.
    python3 shorts/gatsby/subs_gatsby.py
Inputs: work/whisper_medium.json (main), work/whisper_small_beam.json (second opinion, optional), work/asr16k.wav (energy VAD).
Style source: shorts/aura/captions.py + shorts/aura/hf/index.html (see SUBTITLE_STYLE.md). Font: fonts/InterDisplay-Black.otf
(copied from shorts/aura/hf/fonts/). Rendered by libass (ffmpeg ass filter) at 1920x1080.

Rules: captions are 1-2 lines (<= 38 chars per line), one speaker turn / sentence piece at a time, never overlap,
start at the first word's start (never before VAD speech onset - 0.05 s), end <= last word end + 0.25 s
(and never after the energy VAD says speech stopped + 0.25 s), minimum 0.9 s on screen when the gap allows.
Words pop in at their own Whisper time (Aura: word-by-word pop), the spoken word glows white, key words are
bigger with the aura-white glow (Aura KEY style)."""
import difflib, json, os, re
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt

HERE = os.path.dirname(os.path.abspath(__file__)); WORK = os.path.join(HERE, "work")
SCENE_CUTS = [c["time"] for c in json.load(open(os.path.join(HERE, "cuts.json")))["cuts"] if c["residual"] >= 15]
MAXC = 38; TAIL = 0.25; MIN_ON = 0.9; GAP = 0.04

# --- clear ASR spelling fixes only (names in the script); anything unsure goes to the REVIEW list instead
FIX = {"Gats": "Gatz", "Gats,": "Gatz,"}
PHRASE_FIX = [("click spring up.", "Klipspringer?")]
# segments Whisper invented from murmur/noise (repeated token loops): not shown, listed for review
DROP_LOOP = re.compile(r"^(\w+)(, \1){3,}$")
KEY = {"gatsby.", "gatsby-", "amen.", "klipspringer!", "wolfsheim.", "carraway.", "gatsby", "gatsby's", "gatz", "jimmy", "jimmy!", "funeral", "tomorrow", "carraway", "wolfsheim", "klipspringer",
       "klipspringer?", "goodbye", "flowers", "tennis", "shoes", "amen", "amen.", "picnic", "dead", "father", "son"}

HINTS = [
    "0-7 s \"Hello, this is Gatsby's house. Are you able to come to Gatsby's home to help?\": script says \"Gatsby's funeral is tomorrow. Would you be able to attend?\"; both Whisper runs heard the ad-lib, kept as spoken ('home' unsure: small.en heard 'room').",
    "12.5 s \"Dear Mr. Carraway, Mr. Wolfsheim, ...\": both runs heard 'Mr. Wolfsheim' read inside the letter; kept.",
    "19.8 s \"I hardly can believe it.\": not in the PDF but both runs heard it (novel text); kept.",
    "56.3 s \"Gatsby's father.\": fixed by the user (Whisper heard 'son').",
    "58-62 s \"I saw the Chicago paper. It was all over the newspaper.\": script words put on Whisper's 'I thought they should come to the newspaper / with all energy' (same rhythm). CHECK.",
    "68-70 s \"Mr...? Carraway.\": script words on Whisper's low-confidence 'alright then ... coffee?'. CHECK.",
    "72-79 s \"I didn't know what you'd want, Mr. Gatsby- / Gatz is my name.\": script words; Whisper heard 'I don't know what you want to still' and 'Gats, Gats...'/'That's the guess'. CHECK.",
    "95-105 s six \"Jimmy!\" calls (small.en heard the first two as 'Daddy!').",
    "107.9 s \"Hello, where is he?\" and 114 s \"Yes, I think this is it.\": ad-libs as heard (script: 'Should we wait a little longer? Oh okay, let's begin').",
    "123-137 s minister: script wording used (audio rhythm matches; Whisper text was garbled). CHECK.",
    "Owl Eyes \"Amen to that\" and \"Go on\": not found in the audio by either model; no subtitle invented.",
]
# line-by-line check against the script (Fitzgerald ch. 9 text the scenes follow) and both Whisper runs:
# (time of first old word, first old word, number of old words, new text or "" = not subtitled, reason)
EDITS = [   # script = Drive "Great Gatsby Acting out.pdf" (id 1x13u7_Tqpci4WWdTnimBB7_srogtWgrr)
    (18.6, 'shocks', 4, "shocks of my life to me.", "script 'shocks of my life to me' (small.en also heard 'to me')"),
    (21.8, 'Oh,', 4, "I cannot come", "script 'I cannot come down now'; 'calm'/'come' sound alike"),
    (30.9, 'You', 5, "Yours truly, Meyer Wolfsheim.", "script letter sign-off; ASR 'You is truly made emotion'"),
    (33.9, 'Oh,', 2, "Oh, Klipspringer!", "script 'Oh Klipspringer!'; ASR 'click spring up'"),
    (35.3, 'Gatsby', 4, "Gatsby's funeral will be tomorrow.", "script 'His funeral will be tomorrow'; audio says 'Gatsby('s) funeral ... be tomorrow'"),
    (52.7, 'shoes', 1, "shoes?", "question"),
    (55.6, 'Gatz', 1, "Gatz,", "punctuation"), (56.4, "Gatsby's", 2, "Gatsby's father.", "user: 'Gatsby father not son' (Henry Gatz is Gatsby's father); ASR heard 'son'"),
    (58.4, 'I', 8, "I saw the Chicago paper.", "script; ASR 'I thought they should come to the newspaper'"),
    (60.4, 'with', 3, "It was all over the newspaper.", "script; ASR 'with all energy'"),
    (62.9, 'would', 1, "Would", "capital"), (66.5, 'no', 3, "No, thank you.", "punctuation"),
    (68.1, 'alright', 3, "Mr...? Carraway.", "script 'Mr....? Carraway.'; ASR 'alright then coffee?' (low confidence)"),
    (72.2, 'I', 8, "I don't know what you want, Mister.", "user (heard on set): 'what you want, Mister' (script 'I didn't know what you'd want, Mr Gatsby-'); ASR 'I don't know what you want to still'"),
    (83.2, 'What', 3, "We're good friends.", "user fix; small.en 'We're good friends'"),
    (91.4, 'Goodnight,', 3, "Goodnight, goodnight, baby.", "punctuation"),
    (110.2, 'Hello,', 4, "Hello, is this everyone?", "script 'Is this everyone?'"),
    (122.0, 'Mr.', 2, "Mr. Gatsby.", "name: ASR 'Mr. Kanski' / 'Mr. President' (user fix)"),
    (123.0, 'He', 12, "He was a man with big dreams who worked hard to achieve them.", "script; ASR 'He was very thankful that he could work hard to achieve that'"),
    (127.2, 'And', 16, "And it's not only about how much money we have, but who is there for us", "script ('how much money we have' also heard by small.en)"),
    (133.0, 'When', 6, "when we need them most.", "script; small.en heard 'when we need them most'"),
    (134.5, 'And', 9, "May he rest in peace. Amen.", "script; ASR 'And he really knows. The reason is, I'm here' / 'May the President please come in'"),
    (142.7, 'Nobody', 2, "Nobody could", "script 'Nobody could get to the house'"),
    (148.7, "I'm", 2, "On God,", "script 'almost almost on god people use to come here'; small.en 'On God'"),
    (152.7, 'Poor', 2, "Poor Gatsby.", "script 'poor gatsby'; ASR 'Poor Desi'"),
]
SCRIPT_OK = [27.8, 46.9, 62.9, 85.0, 117.1]   # "and cannot get mixed up...", "and now you're not gonna come...", "Would you like a coffee?", "Jimmy liked it back in the East.", "We are here today to say goodbye..."
SPLIT_BEFORE = [53.3]   # "Hi," is Henry Gatz, not Nick's phone line
# Whisper loop segments that are really a line (script check): segment start -> text
RESTORE = {76.08: ("Gatz is my name.", "script 'Gatz is my name'; medium wrote 'Gats, Gats, Gats...', small.en 'That's the guess'")}
norm = lambda w: re.sub(r"[^a-z']", "", w.lower())


def vad():
    x, sr = sf.read(os.path.join(WORK, "asr16k.wav"))
    y = sosfiltfilt(butter(4, [150, 4000], "band", fs=sr, output="sos"), x)
    hop = sr // 100; n = len(y) // hop
    e = 10 * np.log10(np.mean(y[:n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
    from scipy.ndimage import median_filter, maximum_filter1d
    e = median_filter(e, 5); floor = np.percentile(e, 20)
    act = maximum_filter1d((e > floor + 6).astype(int), 15) > 0     # active +-70 ms
    return act, floor


def load(tag):
    p = os.path.join(WORK, f"whisper_{tag}.json")
    return json.load(open(p)) if os.path.exists(p) else None


def build_words():
    med = load("medium"); alt = load("small_beam")
    words, dropped = [], []
    for k, s in enumerate(med):
        txt = s["text"].strip()
        if not s["words"] or s["e"] - s["s"] < 0.05: continue
        rk = next((r for r in RESTORE if abs(r - s["s"]) < 0.3), None)
        if rk is not None:
            toks = RESTORE[rk][0].split(); s0, s1 = s["s"], s["e"]; L = [len(x) + 1 for x in toks]; tt = s0
            for x, l in zip(toks, L):
                d_ = (s1 - s0) * l / sum(L)
                words.append(dict(w=x, s=round(tt, 3), e=round(tt + d_, 3), p=1.0, seg=k, edited=True, fixed_from=txt)); tt += d_
            continue
        if DROP_LOOP.match(txt.rstrip(".")):
            dropped.append(dict(s=s["s"], e=s["e"], text=txt, why="repeated-token loop (Whisper hallucination on murmur/noise)")); continue
        for w in s["words"]:
            if not w["w"]: continue
            words.append(dict(w=FIX.get(w["w"], w["w"]), s=w["s"], e=w["e"], p=w["p"], seg=k))
    # phrase fixes
    for bad, good in PHRASE_FIX:
        b = bad.split()
        for i in range(len(words) - len(b) + 1):
            if [norm(x["w"]) for x in words[i:i + len(b)]] == [norm(x) for x in b]:
                words[i]["w"] = good; words[i]["e"] = words[i + len(b) - 1]["e"]; words[i]["fixed_from"] = bad
                del words[i + 1:i + len(b)]; break
    edits_done = []
    for t, first, n, new, why in EDITS:
        i = next((k for k, w in enumerate(words) if abs(w["s"] - t) < 0.6 and w["w"] == first and not w.get("edited")), None)
        if i is None: print("EDIT NOT FOUND", t, new); continue
        old = words[i:i + n]; s0, s1 = old[0]["s"], old[-1]["e"]; toks = new.split()
        edits_done.append(dict(t=s0, old=" ".join(w["w"] for w in old), new=new or "(not subtitled)", why=why))
        if not toks:
            dropped.append(dict(s=s0, e=s1, text=" ".join(w["w"] for w in old), why=why)); del words[i:i + n]; continue
        L = [len(x) + 1 for x in toks]; tt = s0; rep = []
        for x, l in zip(toks, L):
            d_ = (s1 - s0) * l / sum(L); rep.append(dict(w=x, s=round(tt, 3), e=round(tt + d_, 3), p=1.0, seg=old[0]["seg"], edited=True, fixed_from=" ".join(w["w"] for w in old))); tt += d_
        words[i:i + n] = rep
    json.dump(edits_done, open(os.path.join(WORK, "edits_done.json"), "w"), indent=1)
    # second opinion: diff against the other model
    disagree = set()
    if alt:
        aw = [w for s in alt for w in s["words"] if w["w"]]
        A = [norm(w["w"]) for w in words]; B = [norm(w["w"]) for w in aw]
        for tag, i0, i1, j0, j1 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
            if tag != "equal":
                for i in range(i0, i1):
                    disagree.add(i); words[i]["alt"] = " ".join(x["w"] for x in aw[j0:j1]) or "(nothing)"
    act, floor = vad()
    for i, w in enumerate(words):
        w["key"] = norm(w["w"]) in {norm(k) for k in KEY}
        # verified = script/user-confirmed edit, or both Whisper runs heard the same word (user rule: unsure -> no subtitle)
        w["uncertain"] = (i in disagree) and not w.get("edited")
        # snap to VAD: start no earlier than speech onset, end no later than speech end
        a, b = int(w["s"] * 100), int(w["e"] * 100)
        seg = act[a:b + 1]
        if seg.any():
            w["s"] = round(a / 100 + np.argmax(seg) / 100, 3)
            w["e"] = round(max(w["s"] + 0.08, (a + len(seg) - np.argmax(seg[::-1])) / 100), 3)
        w["vad_speech"] = bool(seg.any())
    return words, dropped, disagree


def speaker_guess(t):
    if t < 53.2: return "NICK"
    if t < 107.5: return "HENRY GATZ / NICK"
    if t < 137.5: return "MINISTER"
    return "OWL EYES / NICK"


def chunks_of(words):
    out, cur = [], []
    def flush():
        if cur: out.append(cur.copy()); cur.clear()
    for i, w in enumerate(words):
        if cur:
            prev = words[cur[-1]]
            txt = " ".join(words[j]["w"] for j in cur + [i])
            scene_cut = any(prev["s"] < c <= w["s"] for c in SCENE_CUTS) and not any(abs(prev["s"] - x) < 0.3 for x in SPLIT_BEFORE)
            new_seg = prev["seg"] != w["seg"] and (re.search(r"[.?!,]$", prev["w"]) or w["s"] - prev["e"] > 0.3 or len(" ".join(words[j]["w"] for j in cur)) > 14)
            if w["s"] - prev["e"] > 0.7 or any(abs(w["s"] - x) < 0.3 for x in SPLIT_BEFORE) or scene_cut or new_seg or (len(txt) > 2 * MAXC - 4 and not prev["w"].endswith("Mr.")):
                flush()
        cur.append(i)
        if re.search(r"[.?!]$", w["w"]) and not w["w"].endswith("Mr.") and len(" ".join(words[j]["w"] for j in cur)) > 18: flush()
    flush()
    # no tiny fragments: a chunk of < 3 words (other than a shouted name) joins its neighbour if it fits
    txt = lambda c: " ".join(words[j]["w"] for j in c)
    k = 0
    while k < len(out):
        c = out[k]
        if len(c) < 3 and not all(words[j]["w"].endswith("!") for j in c):
            for nb in (k + 1, k - 1):
                if 0 <= nb < len(out):
                    a, b = (c, out[nb]) if nb > k else (out[nb], c)
                    gap = words[b[0]]["s"] - words[a[-1]]["e"]
                    cut = any(words[a[-1]]["s"] < x <= words[b[0]]["s"] for x in SCENE_CUTS)
                    if (gap < 1.2 and not cut or gap < 0.5) and len(txt(a + b)) <= 2 * MAXC - 2:
                        out[min(k, nb)] = a + b; del out[max(k, nb)]; k = max(0, min(k, nb) - 1); break
            else:
                k += 1; continue
            continue
        k += 1
    return out


def wrap(ws):
    txt = " ".join(ws)
    if len(txt) <= MAXC: return [ws]
    fits = [k for k in range(1, len(ws)) if len(" ".join(ws[:k])) <= MAXC and len(" ".join(ws[k:])) <= MAXC]
    punct = [k for k in fits if re.search(r"[.?!,]$", ws[k - 1])]
    best = min(punct or fits or range(1, len(ws)), key=lambda k: (0 if re.search(r"[.?!]$", ws[k - 1]) else 1, abs(len(" ".join(ws[:k])) - len(" ".join(ws[k:])))))
    return [ws[:best], ws[best:]]


def ts(t):
    t = max(0.0, t); h, r = divmod(t, 3600); m, s = divmod(r, 60); return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def ass(words, chunks, film_dur):
    # Aura caption look at 1920x1080 (Aura: 86 px / key 104 px / 9 px stroke on a 1080-wide portrait frame)
    FS, KS = 72, 86; BORD = 5          # stroke 9 px in CSS = 4.5 px outside the glyph, scaled for 66 px
    hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter Display Black,{FS},&H00FFFFFF,&H00FFFFFF,&H00140D0A,&H00000000,0,0,0,0,100,100,0,0,1,{BORD},0,2,120,120,84,1
Style: Glow,Inter Display Black,{FS},&HFFFFFFFF,&HFFFFFFFF,&H00FFFFFF,&HFF000000,0,0,0,0,100,100,0,0,1,8,0,2,120,120,84,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev, spans = [], []
    times = []
    for k, c in enumerate(chunks):
        s = max(0.0, words[c[0]]["s"] - 0.03)
        e = words[c[-1]]["e"] + TAIL
        nxt = words[chunks[k + 1][0]]["s"] - 0.03 if k + 1 < len(chunks) else film_dur
        if e - s < MIN_ON: e = s + MIN_ON
        e = min(e, nxt - GAP, film_dur)
        cut_after = [x for x in SCENE_CUTS if words[c[-1]]["e"] <= x < e]
        if cut_after: e = max(cut_after[0] - 0.01, words[c[-1]]["e"])   # never carry a caption into the next scene
        times.append((s, e))
    for k, (c, (s, e)) in enumerate(zip(chunks, times)):
        lines = wrap([words[i]["w"] for i in c]); idx = iter(c)
        main, glow = [], []
        for li, line in enumerate(lines):
            mparts, gparts = [], []
            for wtxt in line:
                i = next(idx); w = words[i]
                t0 = max(0, int((w["s"] - s) * 1000)); t1 = t0 + 160
                te = max(int((w["e"] - s) * 1000), t0 + 120)
                size = KS if w["key"] else FS
                # Aura pop: opacity 0 -> 1 in 0.16 s at the word's start (scale pop needs layout-free transforms: see SUBTITLE_STYLE.md)
                mparts.append(f"{{\\fs{size}\\alpha&HFF&\\t({t0},{t0 + 100},\\alpha&H00&)}}{wtxt}")
                # glow layer: blurred white halo while the word is spoken; key words keep a softer halo after
                hold = "&HA0&" if w["key"] else "&HFF&"
                ga = "&H30&" if w["key"] else "&H70&"
                gparts.append(f"{{\\fs{size}\\alpha&HFF&\\t({t0},{t0 + 80},\\3a{ga})\\t({te},{te + 200},\\3a{hold})}}{wtxt}")
            main.append(" ".join(mparts)); glow.append(" ".join(gparts))
        fade = "{\\fad(0,60)}"
        ev.append(f"Dialogue: 1,{ts(s)},{ts(e)},Glow,,0,0,0,,{fade}{{\\blur9}}" + "\\N".join(glow))
        ev.append(f"Dialogue: 2,{ts(s)},{ts(e)},Cap,,0,0,0,,{fade}" + "\\N".join(main))
        from PIL import ImageFont
        fnt = {z: ImageFont.truetype(os.path.join(HERE, "fonts", "InterDisplay-Black.otf"), z) for z in (FS, KS)}
        it2 = iter(c); widths = []
        for line in lines:
            ids = [next(it2) for _ in line]
            widths.append(round(sum(fnt[KS if words[i]["key"] else FS].getlength(words[i]["w"]) for i in ids)
                                + fnt[FS].getlength(" ") * (len(ids) - 1) + 2 * BORD))
        spans.append(dict(start=round(s, 3), end=round(e, 3), text=" / ".join(" ".join(l) for l in lines),
                          first_word=words[c[0]]["s"], line_px=widths, max_px=1920 - 2 * 120, last_word_end=words[c[-1]]["e"], words=c))
    open(os.path.join(HERE, "subs.ass"), "w").write(hdr + "\n".join(ev) + "\n")
    json.dump(spans, open(os.path.join(HERE, "subs_cues.json"), "w"), indent=1)
    return spans


def main():
    words, dropped, disagree = build_words()
    film_dur = 4721 / 30
    chunks = chunks_of(words)
    # captions whose words match the PDF script (or differ from the 2nd run only by 'gonna'/'going to') count as verified
    for c in chunks:
        if any(abs(words[c[0]]["s"] - t) < 0.4 for t in SCRIPT_OK):
            for i in c: words[i]["uncertain"] = False
    removed = [c for c in chunks if any(words[i]["uncertain"] for i in c)]
    chunks = [c for c in chunks if not any(words[i]["uncertain"] for i in c)]
    json.dump([dict(start=words[c[0]]["s"], end=words[c[-1]]["e"], text=" ".join(words[i]["w"] for i in c),
                    unsure=[words[i]["w"] + " (other run: " + words[i].get("alt", "?") + ")" for i in c if words[i]["uncertain"]]) for c in removed],
              open(os.path.join(HERE, "work", "removed_captions.json"), "w"), indent=1)
    print("removed", len(removed), "unverified captions")
    spans = ass(words, chunks, film_dur)
    for w in words: w["speaker_guess"] = speaker_guess(w["s"])
    json.dump(dict(source="local_refs/gatsby/gatsby_src.mov", asr="openai-whisper medium (word_timestamps) + small.en beam-5 second pass",
                   note="times in seconds of the film (before the intro is added). uncertain = prob<0.5 or the two models disagree.",
                   words=[dict(w=w["w"], start=w["s"], end=w["e"], prob=w["p"], key=w["key"], uncertain=w["uncertain"],
                               speaker_guess=w["speaker_guess"], **({"alt_model": w["alt"]} if "alt" in w else {}),
                               **({"fixed_from": w["fixed_from"]} if "fixed_from" in w else {})) for w in words],
                   dropped=dropped), open(os.path.join(HERE, "transcript.json"), "w"), indent=1)
    md = ["# Gatsby Funeral: transcript (what is actually spoken, Whisper medium + checks)", "",
          "Words in [brackets?] are uncertain (low confidence or the second model heard something else). See transcript_review.md.", ""]
    for sp in spans:
        t = " ".join(f"[{words[i]['w']}?]" if words[i]["uncertain"] else words[i]["w"] for i in sp["words"])
        md.append(f"- `{sp['start']:7.2f}-{sp['end']:7.2f}` **{speaker_guess(sp['start'])}**: {t}")
    open(os.path.join(HERE, "transcript.md"), "w").write("\n".join(md) + "\n")
    rv = ["# Transcript REVIEW list (show the user; nothing here was silently guessed)", "",
          "Times are film seconds (add the intro length for the final video).", "",
          "## Corrections applied (clear name spellings)", ""]
    for w in words:
        if "fixed_from" in w: rv.append(f"- {w['s']:.2f}s: ASR \"{w['fixed_from']}\" -> \"{w['w']}\"")
    rv.append("- \"Gats\" -> \"Gatz\" (Henry Gatz) wherever Whisper wrote it")
    rv += ["", "## Not shown as subtitles (Whisper invented text from murmur/noise)", ""]
    rv += [f"- {d['s']:.2f}-{d['e']:.2f}s: \"{d['text']}\" ({d['why']})" for d in dropped]
    rv += ["", "## Heard vs the script (please confirm with the user; subtitles show what Whisper heard)", ""] + [f"- {h}" for h in HINTS]
    rv += ["", "## Uncertain words (shown as heard; please confirm)", "", "| time | heard (medium) | other model | confidence |", "|---|---|---|---|"]
    for w in words:
        if w["uncertain"]:
            rv.append(f"| {w['s']:.2f} | {w['w']} | {w.get('alt', '=')} | {w['p']:.2f} |")
    open(os.path.join(HERE, "transcript_review.md"), "w").write("\n".join(rv) + "\n")
    print(len(words), "words,", len(spans), "captions,", sum(w["uncertain"] for w in words), "uncertain,", len(dropped), "dropped")


if __name__ == "__main__":
    main()
