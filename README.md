# The Fridge Texts at 3AM

![bounty](https://img.shields.io/badge/make.fun-u--jackxyz72--the--fridge--texts--at--3am--9738c6be-blue)
![repo](https://img.shields.io/badge/repo-fridge--texts--7318-lightgrey)
![owner](https://img.shields.io/badge/owner-muhammadaldy198-green)
![license](https://img.shields.io/badge/license-MIT-yellow)

Bounty slug: `u-jackxyz72-the-fridge-texts-at-3am-9738c6be` (paid8, deadline 2026-12-16T12:00Z)

## Entry

> 3am. You stared at the mustard for 40 seconds, then closed me. Was it something I contained?

92 characters, one line, UTF-8.

## Judge study

The judge compares entries blind, in pairs, and picks the one that is funnier and easier to relate to. The brief's ideal is a dry, slightly needy, oddly observant appliance commenting on the kitchen after midnight.

- Relatable: almost everyone has opened the fridge at night, stared, and closed it without taking anything.
- Concrete: mustard and 40 seconds both appear in the first 8 words.
- Needy: "Was it something I contained?" turns "was it something I said" into a fridge-only line.
- One image and one joke, with no second punchline.
- Anchored to the brief with "3am." and a text-message register.

## Evidence

- `work/pool.md` (outside this repo): a cold pool of 67 lines across 12 clusters.
- `work/duel.md` (outside this repo): a pairwise cull, ranked top 5, swap test and pre-mortem.

Top 5 from the duel:
1. Mustard, 40 seconds, "something I contained" (entry)
2. Mustard jealousy ("Is there something between you two?")
3. "Sixth time tonight. The mustard is still just mustard."
4. "The milk expired at midnight. I didn't want you to find out alone."
5. Phone left in the butter drawer

## Checklist

- [x] One line, 1-160 chars, UTF-8 (92 chars)
- [x] Fridge voice, 3am anchor
- [x] Concrete detail in the first 8 words
- [x] One image, no second joke
- [x] Gate check in `main.py`; tests in `test_entry.py`
- [x] Not submitted

## Run

```sh
ENTRY_OUTPUT=./entry.txt python3 main.py   # defaults to /output/entry.txt
python3 -m unittest -v
```

## License

MIT
