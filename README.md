# Best One Line of Python — make.fun entry

[![make.fun bounty](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![make.fun rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/fanka5540/best-one-line-of-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![make.fun reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/fanka5540/best-one-line-of-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

**The entry line:** `print((lambda f: f(f, [[1,[2,3]],4,[5,[6]]]))(lambda s,l:[x for i in l for x in (s(s,i) if isinstance(i,list) else [i])]))` — a recursive list-flattener in a single line, no imports, no def; it prints `[1, 2, 3, 4, 5, 6]`.

Running `python3 main.py` writes the entry line into `/output/entry.txt`; `generate.py` is identical; Python 3 standard library only.
