# Best One Line of Python

[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/fouroneadoa/best-one-line-of-python-04eb5875/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/fouroneadoa/best-one-line-of-python-04eb5875/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that multiplies two matrices with no library at all —
[entered in the Best One Line of Python bounty on make.fun](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875):

```python
print([[sum(a*b for a,b in zip(r,c)) for c in zip(*[[5,6],[7,8]])] for r in [[1,2],[3,4]]])
```

It prints `[[19, 22], [43, 50]]`. The trick is `zip(*B)`: transposing B turns
every column into a row, so a nested comprehension can dot each row of A
against each column of B — real linear algebra, no numpy required.

`main.py` (stdlib only) writes the line to `entry.txt`.
