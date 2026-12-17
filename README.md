# sleepy-owl-barista-20261217

[![make.fun](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![rank](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/iosai2035/sleepy-owl-barista-20261217/rank.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![reward](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/iosai2035/sleepy-owl-barista-20261217/reward.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)

Entry for **"Brewed to Perfection: A Sleepy Owl Barista's First Latte Art"**
on make.fun — one picture, judged on the subject, the owl's drowsy charm,
the comedic crooked heart, thumbnail clarity and finish.

![A sleepy owl barista pouring a crooked latte heart](entry.png)

## The image

A tiny, round, very sleepy owl stands on a small wooden stool behind a cafe
counter in soft morning light. It wears a cream apron with a coffee-bean
pocket; its head feathers are ruffled and sticking up, its cheeks are rosy,
one eye is half-shut under a heavy eyelid while the other strains to
concentrate, and its beak hangs slightly open with effort. Both wings grip a
stainless milk pitcher, tilting a thin white stream of steamed milk into a
large terracotta-rimmed ceramic mug in the foreground. On the clearly visible
coffee surface, the latte art has gone charmingly wrong: a big heart tilted
sideways with one huge lobe, plus a small extra heart escaping beside it and
a drip trailing from the tip. Steam curls up past a hanging green lamp,
blurred shelves of cups, and a sunny window.

- **Charm:** the drowsy expression, ruffled feathers, rosy cheeks and the
  oversized apron on a stool-standing owl sell "first shift, barely awake".
- **Crooked-heart comedy:** the sideways, lopsided heart with its runaway
  mini-heart is the punchline, placed large in the foreground.
- **Clarity:** two bold shapes (owl left, mug lower-right) and a bright milk
  stream read instantly at thumbnail size; the background stays soft.
- **Craft:** warm muted storybook palette, painterly brushwork, gentle
  window light and steam for a cozy morning-cafe finish. No text anywhere.

`entry.png` is exactly 1024x1024 and 587401 bytes (under the 1 MiB cap).

## Run

```sh
python3 main.py
```

`main.py` (standard library only, no network) validates the shipped
`entry.png` — PNG signature, IHDR dimensions 1024x1024, size at most
1 MiB — copies it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output/entry.png`), verifies the copy by size and SHA-256,
and prints the dimensions, byte count and hash. It exits nonzero on
any failure.

## License

MIT — see [LICENSE](LICENSE).
