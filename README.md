# A √(377/250)/(2π) moment-norm ceiling for causal multichannel Eliashberg branches

This paper bounds the linear pairing-onset temperature of a reciprocal reduced Eliashberg model. Under the stated branch and kernel hypotheses, its proved coefficient is $C_{21}=\sqrt{377/250}/(2\pi)$, improving the first-frequency coefficient $C_1=\sqrt{413/250}/(2\pi)$. Two independent exact rational coverings certify the finite inequality behind the proof, while finite normal solves remain numerical evidence only. The coupled optimum and a full shifted-versus-centered comparison remain open; no material measurement or general thermodynamic transition is claimed.

The plot sets $\rho=1$, where $\rho=\lVert\mathcal M\rVert$ is the norm of the attractive pairing envelope's reciprocal retarded moment matrix $\mathcal M$, weighted by the channel density-of-states (DOS) heights.

![Exact bound coefficients at unit moment norm; these are bounds, not measured transition temperatures.](paper/figures/ceiling-coefficients.png)

**Results at a glance**

Here $T$ is temperature, $T_{\rm lin}$ is the linear pairing-onset temperature, and $k_B$ is Boltzmann's constant. Their energy-unit forms are $\tau=k_B T$ and $\tau_{\rm lin}=k_B T_{\rm lin}$. $C_\infty\approx0.18272624777$ is the sharp scalar coefficient used for comparison. PSD means positive semidefinite. At centered Matsubara index $n$, $s_n$ is the width and $w_n=2n+1$ is the frequency weight. For a shifted channel $x$, $Z_x(z)=z-\Sigma_x(z)$, where $z$ is complex frequency, $\Sigma_x$ is the channel self-energy, and $\xi$ is radial energy.

| Result | Conditions | Status and location |
| :-- | :-- | :-- |
| $\tau_{\rm lin}<C_{21}\sqrt{\rho}$, with $C_{21}=\sqrt{377/250}/(2\pi)$ and $0<\rho<\infty$ | Finitely many positive-height channels; each fixed measurable DOS profile lies between zero and its essential height; nonnegative reciprocal positive-energy spectral measures for the attractive pairing envelope; energy-independent radial vertices. The envelope and baseline normal kernel share the same transfer. Actual pairing may be dominated by the envelope. An actual positive reflected branch solves the imaginary equation with the total normal kernel, which must dominate the envelope after odd folding; any increment need only add nonnegative normal cost. Centered even DOS with $s_n/w_n$ nonincreasing and $w_ns_n$ nondecreasing, or shifted channel propagators $[Z_x(z)-\xi]^{-1}$ with holomorphic upper-half-plane self-maps $Z_x$. All normal rows, including zero transfer, are bounded at each tested temperature, but no uniform-in-temperature bound is assumed. Bounded PSD pairing-only subtraction is allowed; symmetry-sector use requires the propagator and envelope to preserve that sector. | **PROVED**; finite covering **CERTIFIED**. Theorem 1; Appendices A, B and C |
| Finite search at $\tau=C_\infty$ and unit moment norm | Centered two-channel solves covering flat profiles, one flat and one box, unequal boxes, shells, and random reciprocal moment matrices. All 160 cases ran at 64/32 (normal/pair cutoffs); only the eight largest coarse gains were refined at 96/48 and 160/80. The equal-flat gain exceeded one only at 64/32, and the sharp flat-DOS theorem rules it out as a counterexample. Cutoff differences are empirical, not rigorous error bounds. Finite Pick positivity is necessary only and does not certify full causality. | **NUMERICAL**. Section 4; Table 2 |
| Optimal coupled coefficient and full shifted-versus-centered comparison | The scalar coefficient gives a lower comparison; the finite search does not establish sharpness. The two-frequency transformation need not preserve DOS integrability, physical transfer, or the imaginary and relative-real equations at all frequencies, so it does not compare actual branches. | **OPEN**. Sections 4 and 5; Appendix D |

[Download the manuscript PDF](paper/main.pdf) (9 pages; 154,146 bytes; SHA-256 `0555f39014fac1515280c6b38ba36b0ad3486df071ca27c41127c3a9abdf3f74`). See [BUILD.txt](BUILD.txt) for the pinned build command.

Research record: [A √(377/250)/(2π) moment-norm ceiling for causal multichannel Eliashberg branches](https://supermatics.io/research/multipoint-eliashberg-ceiling).

`paper/main.tex` and `paper/refs.bib` are the source of the preprint. The paper is [10.5281/zenodo.24374032](https://doi.org/10.5281/zenodo.24374032), with [replay supplement 10.5281/zenodo.24374034](https://doi.org/10.5281/zenodo.24374034) and this [source repository](https://github.com/SuperMatics-Inc/multipoint-eliashberg-ceiling). It strengthens the published predecessor [10.5281/zenodo.24372930](https://doi.org/10.5281/zenodo.24372930) and relies on the sharp scalar result of the finite-band companion [preprint](https://doi.org/10.5281/zenodo.24364879) and its [supplement](https://doi.org/10.5281/zenodo.24364881). The preprint has not been peer reviewed.

## Result and its labels

For a reciprocal reduced Eliashberg model with finitely many positive-height channels, fixed bounded channel densities of states, and a centered normal branch or a shifted branch with a channel-wise causal radial-normal propagator, the linear pairing temperature obeys

`k_B T_lin < sqrt(377/250)/(2*pi) * sqrt(rho)`,

where `rho` is the norm of the attractive pairing envelope's reciprocal moment matrix in height measure, not a smaller signed pairing-only moment. The bound concerns linearized pairing onset on those branches. It is not a bound on the exact thermodynamic transition of a many-body Hamiltonian, and it makes no material or measurement claim.

| Label | Statement | Evidence |
| :-- | :-- | :-- |
| PROVED | The exact bound above under the stated hypotheses | Analytic arguments in the manuscript and `replay/OPTIMUM2/RIGOR.md`, with three byte-pinned inherited inputs in `replay/SHARP-Q2/`, `replay/CENTERED-GAP/` and `replay/GENERAL/` |
| CERTIFIED | The finite rational inequality with certified edge reserve `d_* = 247/1000`, which exceeds the reported reserve `d = 123/500` and gives strict onset | Two exact rational coverings: the primary `replay.py` with 537 leaves and the independent `independent.py` with 437 leaves plus 72 supplementary finite forms. The 72 forms are samples, not universal certificates |
| NUMERICAL | The decimal 0.19544330695411738, the relative gap of about 7.0% to the sharp scalar constant, and a 160-row finite two-channel normal search | Floating-point evaluation and finite solves. They are not interval-certified |
| OPEN | The full coupled sharp endpoint, the full shifted-versus-centered comparison, and any general many-body or material transition ceiling | Not claimed. The two-frequency relaxation in Appendix D does not compare actual branches: its transformation need not preserve DOS integrability, physical transfer, or the imaginary and relative-real equations at all frequencies. |

Normal frequency rows are bounded separately at each tested temperature, not uniformly in temperature. `Finite.lean` checks only finite polynomial identities and rational budgets; it does not formalize the infinite operator, the covering algorithm, the Harnack step, or the Poisson rearrangement.

See the [matched-kernel clarification](replay/OPTIMUM2/RIGOR-CLARIFICATION.md) for the scope of the normal equation in the pinned proof note.

## Layout

| Path | Contents |
| :-- | :-- |
| `paper/` | Manuscript PDF `main.pdf`, source `main.tex`, bibliography `refs.bib`, and figure sources and exports |
| `replay/` | The byte-pinned reviewed source bundle with `PINS.json` and `SOURCE-PINS.json`, plus the separate matched-kernel clarification |
| `replay/OPTIMUM2/` | `replay.py`, `independent.py`, `Finite.lean`, `RIGOR.md`, `closure.json`, the numerical search `search.py` with its `SEARCH.json` and `SEARCH.txt` |
| `replay/SHARP-Q2/`, `replay/CENTERED-GAP/`, `replay/GENERAL/`, `replay/OPTIMUM/` | Inherited analytic inputs and the earlier note that the replays read at these sibling paths |
| `lakefile.toml`, `lake-manifest.json`, `lean-toolchain` | An empty-dependency Lean package pinning Lean 4.35.0 |

`replay/main.tex`, `replay/refs.bib` and `replay/main.pdf` are the admitted pre-DOI source and its build (SHA-256 `17097afada28b456c70a07cecf6aa1ea6fc98b358ff8baa4bd9cb9a7459cce6e`, `c0031a8c9ec50d8c24b538d590fef28a0d21c8d38ad31264ad70c0a12342275e` and `393ab67e5b3918eae19b56553e8c1b8037f73e828c256bf52a047e260b488ca5`); they remain byte for byte so that their admission pins stay valid. `paper/refs.bib` differs from `replay/refs.bib` only by the `dolgov` entry for the cited comparison. The `replay/OPTIMUM2/verify.py` and `clean_copy.py` drivers are Windows-host tools with hard-coded local paths. The commands below are their portable equivalent.

## Replay

The two Python replays use only the standard library. From a **clean checkout** with Python 3.12, Lean 4.35.0 and Tectonic 0.17.0 on `PATH`, run the following from the repository root. Each base replay and the Lean file must exit 0. Each of the 14 named mutants (nine for `replay.py`, five for `independent.py`) must exit 1 with a named `REJECT:` guard. The Tectonic build must exit 0. It uses a temporary output directory unless `PAPER_BUILD_DIR` is set to an absolute path.

```sh
set -eu
export PYTHONDONTWRITEBYTECODE=1
export SOURCE_DATE_EPOCH=1795046400
cd replay/OPTIMUM2

out=$(python -I -B replay.py)
printf '%s\n' "$out"
printf '%s\n' "$out" | grep -q '537 leaves'
printf 'PASS base replay.py (exit 0)\n'
out=$(python -I -B independent.py)
printf '%s\n' "$out"
printf '%s\n' "$out" | grep -q '437 leaves'
printf '%s\n' "$out" | grep -q 'supplementary finite forms: 72'
printf 'PASS base independent.py (exit 0)\n'

count=0
reject_all() {
    file=$1; shift
    for mutation in "$@"; do
        rc=0
        result=$(python -I -B "$file" --mutant "$mutation" 2>&1) || rc=$?
        if [ "$rc" -ne 1 ] || ! printf '%s\n' "$result" | grep -q '^REJECT: '; then
            printf 'Unexpected mutant result: %s %s (exit %s)\n%s\n' "$file" "$mutation" "$rc" "$result" >&2
            return 1
        fi
        printf 'PASS mutant %s %s (exit 1): %s\n' "$file" "$mutation" "$result"
        count=$((count + 1))
    done
}
reject_all replay.py head-square head-denominator moment-sign complement-factor tail-budget far-loss coverage-gap strict-budget edge-factor
reject_all independent.py volume-copy completion-coefficient matrix-gain missing-normal-mass flat-admissibility
[ "$count" -eq 14 ]
printf 'PASS all %s mutant rejections\n' "$count"

lean --version
lean --version | grep -q '4\.35\.0'
lean Finite.lean
printf 'PASS Lean Finite.lean (exit 0)\n'

cd ../../paper
build_dir=${PAPER_BUILD_DIR:-$(mktemp -d)}
mkdir -p "$build_dir"
tectonic -X compile main.tex --keep-logs --outdir "$build_dir"
printf 'PASS Tectonic (exit 0): %s/main.pdf\n' "$build_dir"
```

## Licenses and provenance

Replay code, the finite Lean file, proof documentation, and the figure generator `paper/figures/build_figures.py` are licensed under Apache-2.0. The manuscript sources, bibliographies, PDFs, and PDF and PNG figure exports are licensed under CC-BY-4.0. See [LICENSE](LICENSE) for the exact paths.

AI agents generated proofs, certificates, code, and manuscript drafts and edits under D. Rens' direction and review.
