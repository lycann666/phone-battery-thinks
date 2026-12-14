# Build Brief — What Your Phone Battery Really Thinks of You

Slug: `u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1`

## Task and gate (from RULES.txt)

- One line, 25 words or fewer, in the voice of a phone battery on its last
  3% delivering a brutally honest verdict on its owner's life choices.
- Server gate: `/output/entry.txt` must be UTF-8 text of 1–200 characters,
  not only whitespace.
- Funniness wins, then sharp everyday relatability, then economy of words.
  One specific detail from an ordinary week should do the work; explaining
  the joke, stacking complaints, or reaching for shock reads as filler.

## Judge criteria (in order)

1. Reads as a brutally honest single-sentence message from a phone battery
   at 3% charge judging its owner's life choices in one line, and stays in
   that voice.
2. Earns a real laugh on first read from the joke itself, not from shock,
   meanness, or a stock complaint about low battery.
3. Feels true of ordinary life, built on one specific everyday moment the
   reader recognises from their own week.
4. Keeps the battery in character throughout, a gadget with the weary
   authority of something that has watched the owner all day.
5. Says it in as few words as possible, every word pulling weight, no
   wasted setup and no explaining of the joke.

Stock premises avoided throughout: scrolling until death, forgetting to
charge, "you had all day", ex texting at 2 a.m., snoozing alarms, maps on
the way home, flashlight duty.

## 20 candidates (each one line, ≤25 words, ≤200 characters)

1. I'm at 3%, and I watched you save 214 recipes this year just to make toast.
2. I'm at 3% because you checked rain nine times, hoping weather would cancel plans you made.
3. I'm at 3% because you read 400 reviews for a $12 lamp, then bought the first one.
4. I'm at 3%, and your four-minute voice note still only earned a 'k.'
5. I'm at 3% because you paced the kitchen at 11:58 to close a ring nobody sees.
6. 3% left, and you spent most of me watching a delivery dot crawl one street.
7. I'm dying at 3% and you opened your banking app twice, like the number might apologize.
8. I'm at 3% holding 63 tabs open for a life you're definitely starting Monday.
9. You put me on Do Not Disturb, then checked hourly why nobody texted; I'm at 3%.
10. I'm at 3% after you checked Screen Time to prove this isn't a problem.
11. I'm at 3% because you filmed a whole concert to watch later instead of watching it live.
12. I'm at 3%; your gym app sent 31 'we miss you' alerts, and I saw every one.
13. I'm at 3%; you photographed the fridge, went shopping, and still forgot the milk.
14. I'm at 3%, and the owl knows you did one bathroom lesson to keep the streak.
15. I'm at 3%; you Googled a headache and planned your funeral before drinking water.
16. I'm at 3%; you pressed 'close door' eleven times, and we both know it does nothing.
17. I'm at 3%; you paid for a meditation app and used it to fall asleep angry.
18. I'm at 3%, guarding 312 unread emails and one coupon you opened instantly.
19. I'm at 3% because splitting a $40 bill took a calculator, three apps, and a group vote.
20. I'm at 3% because you talked to your cat through the doorbell camera twice today.

## Pairwise bracket (head-to-head, winner named first)

Preliminary round (8 weakest play in; top 12 seeded through):

- 13 fridge photo vs 20 cat doorbell — **13**: sharper self-own, cat is cute not a verdict.
- 14 Duolingo streak vs 15 headache funeral — **15**: bigger first-read laugh, water punch.
- 16 close door vs 17 meditation angry — **17**: phone actually witnessed the purchase.
- 18 unread emails vs 19 split bill — **18**: tighter, coupon detail lands faster.

Round of 16:

- 1 recipes/toast vs 18 unread emails — **1**: number-versus-toast incongruity is bigger.
- 2 weather cancel vs 17 meditation angry — **2**: more universally recognised this week.
- 3 lamp reviews vs 15 headache funeral — **3**: same anticlimax shape, less dark, more everyday.
- 4 voice note 'k' vs 13 fridge photo — **4**: shortest punch in the field, instant read.
- 5 kitchen pacing vs 12 gym alerts — **5**: visual absurdity beats a notification joke.
- 6 delivery dot vs 11 concert filming — **6**: fresher detail, "spent most of me" is battery voice.
- 7 banking apologize vs 10 Screen Time — **7**: personified number is funnier than meta screen joke.
- 8 tabs Monday vs 9 Do Not Disturb — **9**: tabs is a stock premise; DND checking is fresher.

Quarter-finals:

- 1 recipes/toast vs 9 Do Not Disturb — **1**: cleaner single image, punch word last.
- 2 weather cancel vs 7 banking apologize — **2**: verdict on life choices is sharper.
- 3 lamp reviews vs 6 delivery dot — **3**: 400-reviews anticlimax laughs harder.
- 4 voice note 'k' vs 5 kitchen pacing — **5**: voice-note 'k' is a known meme; pacing is fresh.

Semi-finals:

- 1 recipes/toast vs 5 kitchen pacing — **1**: pacing needs activity-ring context; toast needs none.
- 2 weather cancel vs 3 lamp reviews — **2**: hoping weather cancels your own plans judges the owner more.

Final:

- 1 recipes/toast vs 2 weather cancel — **1 wins**: both are recognised instantly, but
  "214 recipes … toast" packs a specific count, a year of witnessed behaviour, and a
  one-word anticlimax into fewer words, with the punch as the final word.

## Winner (final, after revision)

> I'm at 3% after watching you save 214 recipes this year to make toast.

- Words: 14 (limit 25). Characters: 70 (gate 1–200).
- Score per judge criterion: 1) voice/verdict 5, 2) first-read laugh 4,
  3) everyday truth 5, 4) battery in character 5, 5) economy 5.
  Total 24/25 — above the 23/25 submit-ready gate.
- 3-second test: pass — a stranger needs no context; saved recipes versus
  toast reads instantly, and the speaker is obviously the dying battery.
- Freshness test: pass — no stock low-battery premise; the specific count
  (214) and the toast anticlimax are this line's own detail, not a recycled
  scrolling/charging/ex joke.
- Why it wins: the battery speaks as a weary witness ("after watching
  you"), the verdict is on a year of choices, and the last word is the
  punchline.

## Local test

- Draft run: `python3 -P -s main.py` exit 0; `output/entry.txt` matched the
  draft ENTRY exactly, 16 words / 75 characters / 75 bytes, no trailing
  newline.
- Final run after revision: `python3 -P -s main.py` exit 0;
  `output/entry.txt` matches the final ENTRY exactly, 14 words /
  70 characters / 70 bytes, no trailing newline. The
  `$MAKEFUN_OUTPUT_DIR/entry.txt` override path was also exercised and
  produced the identical bytes.

## Revision log

- Draft 1 winner was candidate 1 as written above (16 words, 75
  characters, scored 23/25 with economy 4): "I'm at 3%, and I watched you
  save 214 recipes this year just to make toast."
- Substantive revision after the first local test: tightened the winning
  line to 14 words / 70 characters by cutting "and I" and "just" and
  recasting the witness clause as "after watching you", which ties the
  battery's drain causally to a year of watching — every remaining word
  pulls weight, so economy rises 4 → 5 and the total to 24/25. The punch
  word "toast" stays last. `main.py`, `README.md`, and this brief were
  updated together and the entry re-tested (see Local test).
