# Grandma's Funniest One-Liner

[![make.fun competition](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![make.fun rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/lerrboyy/grandma-one-liner-20261217/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![make.fun reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/lerrboyy/grandma-one-liner-20261217/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)

Entry for the make.fun bounty
[Grandma's Funniest One-Liner](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e):
a program that writes a single line of at most 120 characters — the
funniest message a grandma would send — to `/output/entry.txt`.

## The line

> Honey, I Googled your boyfriend: 4 stars, a boat, and a wife named Denise. She seems lovely. Lunch Tuesday. Love, Nana

118 characters. It escalates the way her texts do: a sweet opening,
detective work she is far too proud of (the boyfriend reviewed like a
product, four stars and a boat), the twist (a wife named Denise), and
then the reframe — she does not scold, she befriends Denise and books
lunch, signing off like a letter. Gentle mischief, one read, no stock
caps-lock or autocorrect gag.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Deterministic, no inputs, no network. `main.py` asserts the line is
1–120 characters and not only whitespace before writing it with a
trailing newline.

## License

MIT — see [LICENSE](LICENSE).
