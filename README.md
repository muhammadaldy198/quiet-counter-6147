# The Fridge Texts at 3AM

[![make.fun](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![rank](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/muhammadaldy198/quiet-counter-6147/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/muhammadaldy198/quiet-counter-6147/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)

Bounty: <https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be>

A single 3AM text message FROM a refrigerator TO its owner.

## Champion line

> 3am. Frosting, straight from the tub, by my light. Officially, you're asleep.

77 characters, 12 words.

## Judge study

The judge (z-ai/glm-5.3-flash, a comedy editor) scores blind pairwise, both
orders, down a strict criteria order. The earlier criterion decides first:

1. **Is it a text from the fridge, to its owner, at 3AM?** It loses to any line
   that is. — `3am` is word one; `by my light` makes the fridge the speaker.
2. **A real laugh, not a polite smile.** — The owner is officially "asleep,"
   yet the fridge sees them eating frosting from the tub. The joke is that gap,
   held back as the final punch.
3. **Relatable.** — Frosting straight from the tub, in the fridge light, at
   3AM, while someone upstairs thinks you are in bed. Near-universal.
4. **Fresh surprise.** — Not the flooded angles (diet, expired milk, "close the
   door," staring, light bill). The fridge is the sole witness to a small lie
   only a fridge could expose.
5. **Tight.** — One image, concrete object in the first two words, reveal at the
   end, no second joke, nothing explained.

## Pool & duel summary

- `../candidates.md`: 92 candidate lines across 24 labelled mechanism clusters
  (witness-to-a-lie, receipts/counts, dated leftovers, crisper archaeology,
  caught-in-the-light, hiding food, delivery jealousy, hum/seal, and more),
  each shown with its character count, all 1–160 chars.
- `../duel.md`: cull by criteria 1→5 (off-premise, stock, self-explaining,
  second-joke and mean lines removed), a top-12 shortlist, a pairwise bracket
  recording the first differing criterion per pair, a pre-mortem of the
  provisional champion, a round-2 of fresh variants, and a re-duel.

### Why this line beats the field (checklist)

- [x] Criterion 1: fridge → owner, at 3AM, anchored in the first words.
- [x] Criterion 2: a real laugh from the caught lie, not a wink.
- [x] Criterion 3: an instantly recognised late-night habit.
- [x] Criterion 4: fresh mechanism (sole-witness lie), avoids flooded angles.
- [x] Criterion 5: 77 chars / 12 words, one image, reveal at the end.
- [x] Swap test: breaks if moved to a sibling appliance or excuse — uncopyable.
- [x] Gate: writes UTF-8, 1–160 chars, non-whitespace, single line.

## Run

```sh
python3 -P -s main.py              # writes /output/entry.txt, prints the line
ENTRY_OUTPUT=../work/entry.txt python3 -P -s main.py   # custom output path
```

`main.py` writes `LINE + "\n"` as UTF-8 to `$ENTRY_OUTPUT` (default
`/output/entry.txt`), creating the parent directory, and prints the line. It is
stdlib-only and deterministic.

## Test

```sh
python3 -P -s test_entry.py
```

Tests write to temp paths twice and assert the exact line, 1–160 chars, valid
UTF-8, a single line, and the fridge/3AM anchor.

## License

MIT — see [LICENSE](LICENSE).
