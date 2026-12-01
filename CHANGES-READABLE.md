# Readable revision record

- Added a plain-language Overview and a scope-preserving Results at a glance table before the technical introduction. The summary preserves the model hypotheses, certification limits, finite-search scope, and OPEN status of the sharp coupled coefficient and full shifted-versus-centered comparison.
- Added an argument map of the proof structure and an exact-coefficient figure. The argument map is a schematic with no data; the coefficient plot is generated from the formulas in the manuscript.
- The byline uses `davisrens@gmail.com` and retains `% AFFILIATION: confirm with Davis at submission`. `CITATION.cff` also gives this email.
- The overview figures and results table stay with their discussion. The proof map separates the normal weights in the folded edge inequality from the moment norm fixed by the spectral measures and channel heights.
- The search summary distinguishes 160 coarse solves at 64/32 from eight refinements at 96/48 and 160/80. The equal-flat excess occurred only at 64/32. It is not a counterexample by the sharp flat-DOS theorem; cutoff differences and finite Pick positivity do not certify an infinite-frequency result or causal continuation. The replay inputs and outputs are unchanged.
- The proved row now states the two-sided DOS profile bound, and the overview and README define their symbols before the results table. The limited search dates and no-priority qualification remain in the paper.
- CI writes PDF text to a file and checks the extraction exit status before grepping for the same citation. Rebuilds use a temporary output directory, separate from the shipped PDF.
- Pages: 7 in the `origin/main` manuscript build and 9 in the shipped manuscript. `paper/main.pdf` is tracked (153,170 bytes; SHA-256 `844e0abbb4092196875e586347a66703cd0482b549223b4b376cda6cadf09b02`). The pre-DOI PDF `replay/main.pdf` is unchanged. Page renders are local only.

## Figures and sources

- `paper/figures/argument-map.pdf` and `.png`: proof-flow schematic drawn by `paper/figures/build_figures.py` from the model and folded form in Section 3 and the edge-to-onset argument in Appendix C; it contains no data.
- `paper/figures/ceiling-coefficients.pdf` and `.png`: exact ceiling coefficients generated from the formulas stated in `paper/main.tex`.

## Verbatim and scope checks

The command compares the multiset of theorem-like environments, including titles, to `origin/main` after normalizing whitespace and cross-reference commands. Run it from the repository root.

```sh
python - <<'PY'
import re, subprocess
from pathlib import Path
old = subprocess.check_output(['git', '-C', '.', 'show', 'origin/main:paper/main.tex']).decode('utf-8')
new = Path('paper/main.tex').read_text(encoding='utf-8')
env = re.compile(r'\\begin\{(theorem|lemma|proposition|corollary|conjecture|definition)\}(.*?)\\end\{\1\}', re.S)
ref = re.compile(r'\\(?:label|ref|eqref|autoref)\{[^{}]*\}')
def extract(text):
    return sorted((kind, ' '.join(ref.sub('', body).split()))
                  for kind, body in env.findall(text))
a, b = extract(old), extract(new)
print(f'origin/main environments: {len(a)}; revised environments: {len(b)}')
print('normalized theorem-like diff: ' + ('EMPTY' if a == b else 'NONEMPTY'))
if a != b:
    raise SystemExit(1)
PY
```

Output:

```text
origin/main environments: 2; revised environments: 2
normalized theorem-like diff: EMPTY
```

The manuscript and README disclosures were separately compared byte for byte. Neither version contains a separate competing-interest or funding statement.

```text
Manuscript and README disclosures: byte-identical
Competing-interest and funding statements: none in either version
```

## Statement corrections

None. The headline theorem stays in the main text, and the two-frequency Poisson proposition and its proof are in Appendix D. The full ceiling proof and its two independent rational coverings are in Appendices A, B and C.

## Build and visual checks

The build log contains 0 overfull boxes, 0 underfull boxes, 0 undefined references, 0 undefined citations and 0 missing characters. `SOURCE_DATE_EPOCH` is pinned to `1795046400`; see `BUILD.txt` for the command, version, PDF size and hash. Every page was rendered at 2x and visually reviewed.
