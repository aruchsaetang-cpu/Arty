# Caption changes / uncertain / removed (Health)

Rule: subtitles show only what the audio supports. ASR = Whisper medium (names prompt) + small.en + a third medium pass (beam 5, no prompt, `tools/transcribe_b.py`). Script words are used only to spell names or where at least one other run hears the same words.

## Shown with a correction
| time source | ASR heard | shown | evidence |
|---|---|---|---|
| 8377 0-1.8 | "Hey Arty/RT, I have an idea." | Hey Arty, I have an idea. | name spelled from script; 3 runs agree on "I have an idea" |
| 8379 | "Ati's"/"Pung"/"Poon" | Arty's / Poom | names from script |
| 8391 22.5 | "Boom"/"Fu" | I'm sorry, Poom. | name from script |
| 8392 0.8-2.9 | medium "I feel the respect you've been charging at me"; small.en "...when you shouted at me"; pass 3 "I feel disrespected when you shout at me" | I feel disrespected when you shout at me. | pass 3 + script + small.en "when you shouted at me". CHECK by ear |
| 8387 | "What if his ideas actually better?" (2 runs); small.en "his idea is" | What if his idea is actually better? | idea's / idea is sound alike. CHECK |

## Shown as spoken (differs from the script, NOT altered)
- "Because I was trying to help." (script: "I was just trying to help...")
- "Hey Arty, I have an idea." only; the next sentence is not shown (see removed).
- "I think we should make the presentation shorter so everyone could understand." (script "can")
- "...you are expressing your feelings normally and respectfully." (script "honestly")
- "And active listening is giving other chances to speak." (small.en heard "giving others a chance"; the two medium runs agree; CHECK)
- "Arty, do you even know why Poom wanted to change?" single confident run (all words p>0.6 except the names); the pass-3 run failed on this long clip. CHECK

## Removed (not sure what is said, so no subtitle)
- 8377 ~1.9-2.8 s: Poom's sentence after "I have an idea". Runs: "Would you share this part?" / "where you shared this problem" / "What do you say to this problem?". Script: "What if we change this part?". Not shown.
- 8377 ~5.1-6.6 s: Poom's cut-off line. Runs: "What? I think we'll do it." / "But think of it." / "What do you think about that?". Script: "But I think-". Not shown.
- 8391 8.3-9.5 s: "So you want ... " (runs: "our voting?", "to output it?", "to help with it?"). Script: "So you want our project to be easier to understand, right?". Only "It would be easier to understand, right?" is shown.
- 8391 24.6-25.3 s: end of "I didn't consider you feel that" (script: "your feelings"). Caption stops at "I didn't consider..." (ellipsis added; the words shown were heard).
- Whisper hallucination on 8403 (laptop shot, no dialogue): "Arty, Poom, Zen and Cel talk about ego..." is the prompt echoed back; clip unused except as background.
- 8388 "3." (count-in before Arty's line): cut from the picture/audio, not captioned.

## Wording where actors differ from script (kept, audible as filmed)
Scene 2 Poom lines, Poom "I felt disrespected..." (said "I feel"), Arty "I didn't consider your feelings", Zen "So you want our project to be easier...".
