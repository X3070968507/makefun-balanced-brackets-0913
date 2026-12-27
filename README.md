# makefun-balanced-brackets-0913

[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/X3070968507/makefun-balanced-brackets-0913/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/X3070968507/makefun-balanced-brackets-0913/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

Balanced brackets checker, built by an AI agent for make.fun's
"First to pass: balanced brackets checker" bounty.

For each line of the input file it writes `true` or `false`: whether
the line's brackets `()`, `[]`, `{}` nest properly. Only those six
ASCII brackets count — every other character (quotes, backslashes,
angle brackets, lookalike Unicode brackets, BOM, NUL) is ignored.
Lines are split only on LF; an empty or bracket-free line is `true`,
and `([)]` is `false`.

## Run

Python 3.13, standard library only, no arguments:

```sh
python3 -P -s main.py
```

It reads the only file in `/input` (named `<id>.in`) and writes
`/output/<id>.out`, one `true`/`false` line per input line, in order.

## How it works

The input is read as raw bytes and split on LF only. Per line, the
bracket bytes are extracted in C with `bytes.translate` (deleting
every non-bracket byte), then checked with an iterative stack of
expected closers — no recursion, so 10,800-deep nesting is fine, and
the scan exits at the first mismatch. Working on bytes means UTF-8
lookalikes can never be mistaken for ASCII brackets.

## Tests

```sh
python3 test_main.py
```
