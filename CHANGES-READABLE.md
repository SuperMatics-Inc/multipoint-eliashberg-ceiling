# Readable revision record

- Added a plain-language Overview and a scope-preserving Results at a glance table before the technical introduction. The summary preserves the model hypotheses, certification limits, finite-search scope, and OPEN status of the sharp coupled coefficient and full shifted-versus-centered comparison.
- Added an argument map of the proof structure and an exact-coefficient figure. The argument map is a schematic with no data; the coefficient plot is generated from the formulas in the manuscript.
- The byline uses `davisrens@gmail.com` and retains `% AFFILIATION: confirm with Davis at submission`. `CITATION.cff` also gives this email.
- Pages: 7 in the `origin/main` manuscript build and 9 in the readable build. The reviewed PDF is `_readable/main.pdf`, 157,102 bytes, SHA-256 `5af5fddc5c1a2851ca48bd7c3d57559e20645e2394f70892dbb7f032e0b1fbaa`. No manuscript PDF is tracked by the repository; the reviewed PDF remains untracked.

## Figures and sources

- `paper/figures/argument-map.pdf` and `.png`: proof-flow schematic drawn by `paper/figures/build_figures.py` from the manuscript's argument; it contains no data.
- `paper/figures/ceiling-coefficients.pdf` and `.png`: exact ceiling coefficients generated from the formulas stated in `paper/main.tex`.

## Verbatim and scope checks

The check below extracts theorem, lemma and proposition environments from `origin/main` and the revision, normalizes whitespace, and removes labels and reference targets before comparing the ordered lists.

```sh
python - <<'PY'
import re, subprocess
from pathlib import Path
old=subprocess.check_output(['git','show','origin/main:paper/main.tex'],text=True)
new=Path('paper/main.tex').read_text()
def extract(text):
 out=[]
 pat=r'\\begin\{(theorem|lemma|proposition)\}(.*?)\\end\{\1\}'
 for m in re.finditer(pat,text,re.S):
  body=re.sub(r'\\label\{[^}]*\}','',m.group(2))
  body=re.sub(r'\\(?:ref|eqref)\{[^}]*\}',r'\\ref{<reference>}',body)
  out.append((m.group(1),' '.join(body.split())))
 return out
a,b=extract(old),extract(new)
print(f'origin/main environments: {len(a)}; revised environments: {len(b)}')
print('normalized theorem-like diff: '+('EMPTY' if a==b else 'NONEMPTY'))
if a!=b: raise SystemExit(1)
PY
```

Output:

```text
origin/main environments: 2; revised environments: 2
normalized theorem-like diff: EMPTY
```

The disclosure line was separately compared as a byte-exact match. Neither version contains a separate competing-interest statement.

```text
Disclosure: byte-identical
Competing-interest statement: none in either version
```

The build log contains 0 overfull boxes, 0 underfull boxes, 0 undefined references, 0 undefined citations and 0 missing characters. `SOURCE_DATE_EPOCH` is pinned to `1795046400`; see `BUILD.txt` for the command, version, PDF size and hash. Every page was rendered at 2x and visually reviewed.
