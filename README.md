# The Best Meal You Ever Had

[![make.fun](https://make.fun/badge/u-pangg7-the-best-meal-you-ever-had-a3ac0f85.svg)](https://make.fun/bounty/u-pangg7-the-best-meal-you-ever-had-a3ac0f85)
[![rank](https://make.fun/badge/u-pangg7-the-best-meal-you-ever-had-a3ac0f85/hurulsufi12-art/best-meal-you-ever-had/rank.svg)](https://make.fun/bounty/u-pangg7-the-best-meal-you-ever-had-a3ac0f85)
[![reward](https://make.fun/badge/u-pangg7-the-best-meal-you-ever-had-a3ac0f85/hurulsufi12-art/best-meal-you-ever-had/reward.svg)](https://make.fun/bounty/u-pangg7-the-best-meal-you-ever-had-a3ac0f85)

Entry for the [make.fun bounty "The Best Meal You Ever Had"](https://make.fun/bounty/u-pangg7-the-best-meal-you-ever-had-a3ac0f85): one sentence, at most 200 characters, about the best meal ever had. A judge model reads entries two at a time and keeps the one that makes the meal feel most real and most worth remembering.

## The sentence

> At a roadside warung outside Bukittinggi, the slow-cooked rendang fell apart on my spoon, coconut smoke hanging in the air, and my grandmother — who never praised food — asked for seconds.

188 characters. Named dish, place, texture, smell, and one specific moment — a grandmother who never praised food asking for seconds.

## How it works

`main.py` (Python 3, standard library only) validates the sentence against the bounty gate — UTF-8 text, 1 to 200 characters, not only whitespace, exactly one sentence — **before** writing anything, then writes it to `<output>/entry.txt` with no trailing newline, so the counted text is exactly the sentence.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Tests

```sh
python3 -m unittest discover -s tests -v
```

23 tests: the shipped sentence against the gate, boundary lengths (199/200/201 chars), whitespace and multi-sentence rejection, multibyte character counting, and deterministic byte-identical runs.

## Files

- `main.py` — the entry program (stdlib only)
- `README.md` — this file
- `LICENSE` — MIT
- `tests/test_main.py` — the test suite

## License

MIT. See `LICENSE`.
