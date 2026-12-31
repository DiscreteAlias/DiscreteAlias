# How to check the results

[Back to the profile](https://github.com/DiscreteAlias) · Project names link to the latest work. Links into the research code and proof guides point to specific commits. To rerun one, check out the commit in its link before following the instructions. A passing build tells you what the checker accepted. The first question is whether the definitions capture the problem you had in mind.

[Three finite examples](#three-examples-with-python) · [ExactMDP](#exactmdp) · [Sextant](#sextant) · [More results and checks](#more-results-and-checks)

## Three examples with Python

Use Python 3.10 or later. [Inspect the script](https://github.com/DiscreteAlias/DiscreteAlias/blob/main/verify_portfolio.py) or [download just that file](https://raw.githubusercontent.com/DiscreteAlias/DiscreteAlias/main/verify_portfolio.py). It uses the standard library and runs offline. From a terminal you can also get it with Git.

~~~sh
git clone --depth 1 https://github.com/DiscreteAlias/DiscreteAlias.git
cd DiscreteAlias
python3 verify_portfolio.py
~~~

Expect 13 lines beginning with `PASS`. The script stops on a mismatch.

| Example | What the script checks | What needs a proof |
| --- | --- | --- |
| [Rectangles](#count-the-rectangles) | 456 in each arrangement, 454 after a switch | The maximum and all ties at every order |
| [Nine rooks](#nine-rooks) | A reversal at 28 between wins at 26 and 30 | The last possible reversal and the general period |
| [Kagome](#one-extra-spin-flip) | All 4,761 windows pass, then ten fail when the string is shortened | A positive field interval in the bulk |

## Count the rectangles

[Wanless squares](https://github.com/DiscreteAlias/wanless-squares) · [Original problem and attribution](https://github.com/DiscreteAlias/wanless-squares/blob/39a427b38ac2040460f66bf09be49520a513be1e/docs/related-work.md) · [Argument and formula](https://github.com/DiscreteAlias/wanless-squares/blob/39a427b38ac2040460f66bf09be49520a513be1e/docs/degree-six.md)

![Reordering the same grid to reveal a six by six block of 36 orange marks.](./rectangles.svg)

**Check it by hand.** Pick two rows. If they share marks in four columns, those rows contribute six rectangles, one for each pair of shared columns. The six orange rows contribute 15 × 15 = **225**. The other ten rows have nine pairs sharing six marks, twelve sharing four and twenty-four sharing two. That adds 9 × 15 + 12 × 6 + 24 = **231**. Rows of different colors share no marked columns.

**Try to break it.** In the right grid, number rows from the top and columns from the left, starting at 1. Move the marks at (11, 11) and (15, 15) to (11, 15) and (15, 11). Every line still has six marks. The score drops to **454**. The script tests all 14,400 choices of two rows and two columns and independently counts row overlaps.

**Check the theorem.** The [finite definition](https://github.com/DiscreteAlias/wanless-squares/blob/39a427b38ac2040460f66bf09be49520a513be1e/degree-six/Wanless/Finite.lean#L10-L50) allows any two distinct rows and columns. [The proof](https://github.com/DiscreteAlias/wanless-squares/blob/39a427b38ac2040460f66bf09be49520a513be1e/degree-six/Wanless/Consequences.lean#L10-L34) characterizes all maximizing grids up to independent row and column permutations for every size at least six. Two inductions share lemmas. At size 16, a grid without a solid 6 × 6 component has [at most 454 rectangles](https://github.com/DiscreteAlias/wanless-squares/blob/39a427b38ac2040460f66bf09be49520a513be1e/degree-six/Wanless/Extract.lean#L79-L80). The switch above leaves the component intact.

With Git, Make, Python 3.11+ and Elan installed, run these commands in a fresh directory.

~~~sh
git clone https://github.com/DiscreteAlias/wanless-squares.git
cd wanless-squares
git checkout --detach 39a427b38ac2040460f66bf09be49520a513be1e
elan toolchain install leanprover/lean4:v4.19.0
make six
~~~

[Build instructions](https://github.com/DiscreteAlias/wanless-squares/blob/39a427b38ac2040460f66bf09be49520a513be1e/degree-six/README.md#run-the-checks) · [Recorded run](https://github.com/DiscreteAlias/wanless-squares/actions/runs/52445154062/job/162237528417) · The checker also gives Lean [eight false claims](https://github.com/DiscreteAlias/wanless-squares/blob/39a427b38ac2040460f66bf09be49520a513be1e/degree-six/Negative.lean.in#L3-L10), including 224 rectangles in a solid 6 × 6 grid. [It requires eight specific refutations](https://github.com/DiscreteAlias/wanless-squares/blob/39a427b38ac2040460f66bf09be49520a513be1e/degree-six/verify.py#L62-L69). A syntax error fails the test.

**Beyond degree six.** The [work near three eighths](https://github.com/DiscreteAlias/wanless-squares/blob/39a427b38ac2040460f66bf09be49520a513be1e/docs/around-three-eighths.md) and the [two linked intervals](https://github.com/DiscreteAlias/wanless-squares/blob/39a427b38ac2040460f66bf09be49520a513be1e/docs/paired-transfer.md) are separate computer-assisted arguments for review. The latter reduces the problem, including all ties, to a smaller instance whose optimum may still be unknown. Run `make three-eighths` and `make paired-transfer` for the [supporting calculations](https://github.com/DiscreteAlias/wanless-squares/blob/39a427b38ac2040460f66bf09be49520a513be1e/intervals/paired-transfer/README.md). Some earlier interval certificates lie outside the public replay. The unrestricted question remains open.

## Nine rooks

[Matching boundary](https://github.com/DiscreteAlias/matching-boundary) · [Degree-two formula](https://github.com/DiscreteAlias/matching-boundary/blob/3cacabb6ee390ad40765c2e793a7b4c9cdca06c8/degree-two/proof/Clock.lean#L118-L142) · [General theorem](https://github.com/DiscreteAlias/matching-boundary/blob/3cacabb6ee390ad40765c2e793a7b4c9cdca06c8/universal/proof/FullPeriod.lean#L44-L60) · [Reproduce](https://github.com/DiscreteAlias/matching-boundary/blob/3cacabb6ee390ad40765c2e793a7b4c9cdca06c8/universal/README.md#replay-locally) · [Recorded replay](https://github.com/DiscreteAlias/matching-boundary/actions/runs/50949445790/job/157285427175)

Place nine nonattacking rooks. Give board A two allowed squares per row and column. Give B one or two in each, with a shortfall somewhere. Use the same total number of allowed squares. The dimensions may differ.

| Allowed squares | Most placements on A | Fewest on B | Difference, B minus A |
| ---: | ---: | ---: | ---: |
| 26 | 46,400 | 46,618 | +218 |
| 28 | 164,416 | 163,592 | −824 |
| 30 | 468,704 | 488,852 | +20,148 |

The script enumerates component types and recounts the pair at 28 by assigning rooks directly to rows. The degree-two theorem makes 28 the **last** exception, counting ties.

For every fixed cap $d \ge 2$, the general theorem gives the exact last exception for sufficiently many rooks. After subtracting the quadratic and linear terms, the shortest eventual period is $d^2$ for odd $d$ and $4d^2$ for even $d$. It leaves the general starting index unspecified. At cap five, [allowing equality in a strict cutoff](https://github.com/DiscreteAlias/matching-boundary/blob/3cacabb6ee390ad40765c2e793a7b4c9cdca06c8/universal/tools/Contract.lean#L86-L98) overshoots by at least ten squares infinitely often.

## One extra spin flip

[Kagome plateau](https://github.com/DiscreteAlias/kagome-plateau) · [Lean theorem](https://github.com/DiscreteAlias/kagome-plateau/blob/134660152fe7447650a9f17acf45048b853a271c/lean/Kagome/Plateau/Result.lean#L44-L56) · [Reproduce](https://github.com/DiscreteAlias/kagome-plateau/blob/134660152fe7447650a9f17acf45048b853a271c/lean/README.md#run-the-verification) · [Recorded replay](https://github.com/DiscreteAlias/kagome-plateau/actions/runs/51518457608/job/159216312510)

One [configuration](https://github.com/DiscreteAlias/kagome-plateau/blob/134660152fe7447650a9f17acf45048b853a271c/paper/kagome-79.tex#L179-L221) with an extra flipped spin passes the local crystal test in every radius-four window. Set the side length to 69 and the string length to 17. Shorten the string to four. The endpoints are now seven steps apart instead of 33. Ten windows fail. Counting failed windows alone can miss an extra spin flip.

For the nearest-neighbor spin-½ kagome Heisenberg antiferromagnet, Lean gives an interval of fields just below saturation where the limiting magnetization on open rectangles is 7/9 of saturation as both sides grow. The exact periodic theorem requires color compatibility and a shortest center-lattice period of at least $100 \cdot 2^{100}$. The 69 × 69 example lies outside that regime.

**A question for physicists.** Does the [Hamiltonian in Lean](https://github.com/DiscreteAlias/kagome-plateau/blob/134660152fe7447650a9f17acf45048b853a271c/lean/Kagome/Plateau/Pauli.lean#L74-L94) count each nearest-neighbor bond once with the intended sign and normalization? [Review checklist](https://github.com/DiscreteAlias/kagome-plateau/blob/134660152fe7447650a9f17acf45048b853a271c/lean/NEXT.md)

## Monomer–dimer signs

[Monomer–dimer models](https://github.com/DiscreteAlias/monomer-dimer-virial) · [Three Lean theorems](https://github.com/DiscreteAlias/monomer-dimer-virial/blob/5e37cc2cfc80928a7f7f98fc92a2875f3db7ee70/lean/Virial/CanonicalThermodynamics.lean#L14-L77) · [Build and axiom audit](https://github.com/DiscreteAlias/monomer-dimer-virial/blob/5e37cc2cfc80928a7f7f98fc92a2875f3db7ee70/lean/README.md#check-this-revision) · [Recorded build](https://github.com/DiscreteAlias/monomer-dimer-virial/actions/runs/52442467320/job/162228637652)

Each of three connected, regular, vertex-transitive periodic bipartite graphs has infinitely many positive and infinitely many negative virial coefficients. The same holds for the analytic entropy corrections. To assess the implication for Federbush’s positivity questions, compare [the definition of lattice used here](https://github.com/DiscreteAlias/monomer-dimer-virial/blob/5e37cc2cfc80928a7f7f98fc92a2875f3db7ee70/README.md) with the one you intend. These examples in four and six dimensions leave the sign question for ordinary hypercubic grids open.

## One matching count

In a random lift of a fixed finite connected simple regular bipartite graph of known degree $d \ge 3$, can a single matching count recover its base spectrum?

[The Lean theorem](https://github.com/DiscreteAlias/monomer-dimer-virial/blob/5e37cc2cfc80928a7f7f98fc92a2875f3db7ee70/lean/Virial/RandomLiftCatalogue.lean#L40-L49) uses the number $n$ of vertices per side, the order $k$ and the supplied exact count of size-$k$ matchings. When $k$ grows and $k/n$ tends to zero, the probability of recovering the base adjacency characteristic polynomial tends to one. [The guarantee](https://github.com/DiscreteAlias/monomer-dimer-virial/blob/5e37cc2cfc80928a7f7f98fc92a2875f3db7ee70/lean/README.md#one-count-spectral-recovery) is pointwise in the fixed base and makes no efficiency claim. Cospectral graphs have the same target.

For [two candidate bases after random edge deletion and rematching](https://github.com/DiscreteAlias/monomer-dimer-virial/blob/5e37cc2cfc80928a7f7f98fc92a2875f3db7ee70/lean/README.md#the-noisy-two-base-test), distinguish the [optimal error in the small logarithmic range](https://github.com/DiscreteAlias/monomer-dimer-virial/blob/5e37cc2cfc80928a7f7f98fc92a2875f3db7ee70/lean/Virial/RandomNoiseOptimal.lean#L34-L57) from [recovery at growing sublinear orders](https://github.com/DiscreteAlias/monomer-dimer-virial/blob/5e37cc2cfc80928a7f7f98fc92a2875f3db7ee70/lean/Virial/RandomNoiseSublinear.lean) under the spectral condition. Below threshold, optimality beyond the logarithmic range remains open.

## ExactMDP

[ExactMDP](https://github.com/DiscreteAlias/exactmdp) · [July 2026 commit](https://github.com/DiscreteAlias/exactmdp/commit/1fd19cda3ab14b55626bf9ae4c0036bf8166b9f5) · [Certificate](https://github.com/DiscreteAlias/exactmdp/blob/0c2ebd6e7056620bdb52ce59e0c4889fb3590375/examples/threshold.json) · [Checker](https://github.com/DiscreteAlias/exactmdp/blob/0c2ebd6e7056620bdb52ce59e0c4889fb3590375/exact/certify.py) · [Recorded tests](https://github.com/DiscreteAlias/exactmdp/actions/runs/52879746038)

**Is a single cutoff optimal here?** In this [four-state model](https://github.com/DiscreteAlias/exactmdp/blob/0c2ebd6e7056620bdb52ce59e0c4889fb3590375/verify_example.py), a policy like `0111` takes action 0 in the first state and action 1 in the other three. A cutoff allows at most one switch from 0 to 1 and no switch back. Starting at state 0, the best cutoff, `0111`, earns about **1.0588** in expected discounted reward. The optimal policy, `0100`, earns about **1.0951**.

Run this in a fresh directory with Git and Python 3.12 or 3.13. The check runs offline after checkout and needs only the standard library.

~~~sh
git clone https://github.com/DiscreteAlias/exactmdp.git
git -C exactmdp checkout --detach 0c2ebd6e7056620bdb52ce59e0c4889fb3590375
python3 exactmdp/verify_example.py
~~~

Expect `CERTIFICATE VERIFIED` and then `Altered certificate (+1/1000 at state 0) rejected.` The JSON field `claim` names the conjecture the certificate **refutes**. All five cutoff policies fall short.

The checker uses exact fractions to substitute the proposed values into the Bellman equations and checks that every cutoff policy appears exactly once. The [isolation test](https://github.com/DiscreteAlias/exactmdp/blob/0c2ebd6e7056620bdb52ce59e0c4889fb3590375/tests/test_independence.py) runs the example with the solver and certificate generator removed.

## Sextant

[Sextant](https://github.com/DiscreteAlias/sextant-verifier) · [August 2026 origins and December release](https://github.com/DiscreteAlias/sextant-verifier/blob/4b6fe492b43fb6dd5bba614d7897433e25e3dda0/README.md#origin-and-scope) · [Seven-line certificate](https://github.com/DiscreteAlias/sextant-verifier/blob/4b6fe492b43fb6dd5bba614d7897433e25e3dda0/examples/ghz4.cert) · [Checker](https://github.com/DiscreteAlias/sextant-verifier/blob/4b6fe492b43fb6dd5bba614d7897433e25e3dda0/amecert.py) · [Recorded tests](https://github.com/DiscreteAlias/sextant-verifier/actions/runs/52884791790)

**If every qubit is maximally mixed, is every pair maximally mixed too?** The [demo](https://github.com/DiscreteAlias/sextant-verifier/blob/4b6fe492b43fb6dd5bba614d7897433e25e3dda0/demo.py) uses an equal superposition of `0000` and `1111`. Only the claim line changes. Run it with Git and Python 3.12 or 3.13 in a fresh directory. It needs no additional packages.

~~~sh
git clone https://github.com/DiscreteAlias/sextant-verifier.git
git -C sextant-verifier checkout --detach 4b6fe492b43fb6dd5bba614d7897433e25e3dda0
python3 sextant-verifier/demo.py
~~~

| Claim line | Verdict | Check it by hand |
| --- | --- | --- |
| `claim uniform 1` | **PASS** | Each qubit is maximally mixed. Its two outcomes have equal weight and the discarded strings are orthogonal. |
| `claim ame` | **FAIL** | For a pair, only `00` and `11` occur. A maximally mixed pair would give equal weight to all four outcomes. |
| `claim uniform 2` | **REJECT** | For four qubits, the [format](https://github.com/DiscreteAlias/sextant-verifier/blob/4b6fe492b43fb6dd5bba614d7897433e25e3dda0/FORMAT.md#encoding-rules) requires `ame` for the strongest claim. This verdict concerns the file alone. |

For a case where **every pair passes**, try [four qutrits](https://github.com/DiscreteAlias/sextant-verifier/blob/4b6fe492b43fb6dd5bba614d7897433e25e3dda0/examples/four-qutrits.cert). Each qutrit has three possible values. Any two positions determine the other two, and each pair takes all nine values exactly once.

~~~sh
python3 sextant-verifier/amecert.py sextant-verifier/examples/four-qutrits.cert
~~~

Expect `PASS` and `3 required subsets maximally mixed`. Each of the three partitions accounts for two complementary pairs. The [comparison tests](https://github.com/DiscreteAlias/sextant-verifier/blob/4b6fe492b43fb6dd5bba614d7897433e25e3dda0/crosscheck.py) run 47 cases through two Python programs and one C program. All three must return the expected verdict and exit code. They could still share a mistake in the specification.

## More results and checks

| Project | What to inspect |
| --- | --- |
| [Cubic hard-core model](https://github.com/DiscreteAlias/cubic-hard-core) | Computer-assisted strong spatial mixing on finite induced subgraphs of the cubic lattice through uniform activity 0.97770048. [Rebuild the certificate](https://github.com/DiscreteAlias/cubic-hard-core/blob/11001aad18dc9760fec7728a2384a10b485c0395/mixing/README.md#reproduce-the-certificate) with `python3 verify.py mixing`. The [unit-activity calculation](https://github.com/DiscreteAlias/cubic-hard-core/blob/11001aad18dc9760fec7728a2384a10b485c0395/radii/six/README.md) concerns finite influence. Mixing at one remains open here. |
| [Kagome endpoint](https://github.com/DiscreteAlias/kagome-endpoint) | The [Lean certificate and physics](https://github.com/DiscreteAlias/kagome-endpoint/blob/22868b35b2bc1783b1f87392591b76308d5dc964/PROOFS.md#reproduce) bound the Heisenberg bulk energy-density agreement width below 0.1275 on the specified tori. The [four-mark comparison](https://github.com/DiscreteAlias/kagome-endpoint/blob/22868b35b2bc1783b1f87392591b76308d5dc964/research/matched-cutoffs/four/README.md) is a separate computation with a cutoff. Unrestricted binding remains open. |
| [SU(3) plaquettes](https://github.com/DiscreteAlias/su3-plaquette-bounds) | [Replay the finite inequalities](https://github.com/DiscreteAlias/su3-plaquette-bounds/blob/db81999ef385e431864b949c46d615cd295d2cf8/REPRODUCING.md) at couplings 6 and 6.4. Applying them to the four-dimensional Wilson measure depends on [analytic arguments](https://github.com/DiscreteAlias/su3-plaquette-bounds/blob/db81999ef385e431864b949c46d615cd295d2cf8/beta64/proofs/README.md) still under review. |
| [Independent sets](https://github.com/DiscreteAlias/independent-set-boundary) | The manuscript gives 16,980 vertices as the last cubic exception at set size 108. [Replay the arithmetic](https://github.com/DiscreteAlias/independent-set-boundary/blob/87d2e5dacf11ff2d85e4840e696433fd4d3361d8/docs/verification.md#reproduce-the-results) with `python3 -B replay.py --standard-only` for a first check. The general proof is in the manuscript. |
| [One-switch rigidity](https://github.com/DiscreteAlias/one-switch-rigidity) | Check the [rectangle gap and unique repair](https://github.com/DiscreteAlias/one-switch-rigidity/blob/ac83df0eab0990698d49b1cdb81b4161a434bad8/docs/verification.md) and the [separate six-matching replay](https://github.com/DiscreteAlias/one-switch-rigidity/blob/ac83df0eab0990698d49b1cdb81b4161a434bad8/docs/six-verification.md). |
| [MUB7](https://github.com/DiscreteAlias/mub7-assay) | Five rules suffice for the graph lemma. In a separate bipartite graph problem, the two smallest three-matching counts at ten edges are [20 and 22](https://github.com/DiscreteAlias/mub7-assay/blob/5cfc2cb2dd84bc074df995c888945923d155cd21/levels/README.md). [Lean replay and negative tests](https://github.com/DiscreteAlias/mub7-assay/blob/5cfc2cb2dd84bc074df995c888945923d155cd21/levels/Replay.md) |
| [Hadamard audit](https://github.com/DiscreteAlias/hadamard6-adjudication) | Trace which parts of the classification argument Lean checked. See [the findings and my summary of the authors’ response](https://github.com/DiscreteAlias/hadamard6-adjudication/blob/080036a50f497baac3905c2bafadbb13965fd2c8/slag/verdict.md#L247-L288). My own checker [wrongly discarded a valid matrix](https://github.com/DiscreteAlias/hadamard6-adjudication/blob/080036a50f497baac3905c2bafadbb13965fd2c8/slag/harness-defects.md#L132-L165). Compare the [three-way decision](https://github.com/DiscreteAlias/hadamard6-adjudication/blob/080036a50f497baac3905c2bafadbb13965fd2c8/checks/lib/hadamard.py#L265-L293) and [regression test](https://github.com/DiscreteAlias/hadamard6-adjudication/blob/080036a50f497baac3905c2bafadbb13965fd2c8/checks/lib/hadamard.py#L599-L604). |
| [Unsplittable flow](https://github.com/DiscreteAlias/unsplittable-flow) | [Six Lean refutations](#six-formulations-of-the-flow-conjecture) using **Dmitry Rybin’s** counterexample. See the [successful run](https://github.com/DiscreteAlias/unsplittable-flow/actions/runs/52903939338) and [Jason Hickey’s comparison](https://github.com/jyh/dinitz-verify/blob/f3610482e8b25c7537ebbba24334dfdbe38b75a5/README.md#L161-L192). |

## Six formulations of the flow conjecture

Each of the three terminals has two possible paths. Four of the eight routings meet the load bound. The cheapest of those costs **60**. The fractional flow costs **58**. Any convex combination of those four routings costs at least 60, so it cannot reproduce the fractional flow.

The [Lean 4.32.2 run](https://github.com/DiscreteAlias/unsplittable-flow/actions/runs/52903939338) checked each proof against the corresponding statement, audited its dependencies and replayed all eight project modules. MSS cost and the ALM footnote give the same proposition under the chosen cost convention. The two convex combination statements also agree.

| Statement | Checked refutation | Reported dependencies |
|---|---|---|
| [TVZ](https://github.com/DiscreteAlias/unsplittable-flow/blob/38fb7f72ff1a46b2f12e7e355215dd4e74a06e77/UnsplittableFlow/Statement.lean#L320) | [`not_goemans_TVZ`](https://github.com/DiscreteAlias/unsplittable-flow/blob/38fb7f72ff1a46b2f12e7e355215dd4e74a06e77/UnsplittableFlow/Counterexample.lean#L163) | Standard three + `PolyTime` |
| [STVZ](https://github.com/DiscreteAlias/unsplittable-flow/blob/38fb7f72ff1a46b2f12e7e355215dd4e74a06e77/UnsplittableFlow/Statement.lean#L333) | [`not_goemans_STVZ`](https://github.com/DiscreteAlias/unsplittable-flow/blob/38fb7f72ff1a46b2f12e7e355215dd4e74a06e77/UnsplittableFlow/Real.lean#L157) | Standard three + `PolyTime` |
| [MSS cost](https://github.com/DiscreteAlias/unsplittable-flow/blob/38fb7f72ff1a46b2f12e7e355215dd4e74a06e77/UnsplittableFlow/Statement.lean#L294) | [`not_goemans_MSS_cost`](https://github.com/DiscreteAlias/unsplittable-flow/blob/38fb7f72ff1a46b2f12e7e355215dd4e74a06e77/UnsplittableFlow/Real.lean#L167) | Standard three |
| [ALM footnote](https://github.com/DiscreteAlias/unsplittable-flow/blob/38fb7f72ff1a46b2f12e7e355215dd4e74a06e77/UnsplittableFlow/Statement.lean#L362) | [`not_goemans_ALM_footnote`](https://github.com/DiscreteAlias/unsplittable-flow/blob/38fb7f72ff1a46b2f12e7e355215dd4e74a06e77/UnsplittableFlow/Real.lean#L175) | Standard three |
| [MSS convex combination](https://github.com/DiscreteAlias/unsplittable-flow/blob/38fb7f72ff1a46b2f12e7e355215dd4e74a06e77/UnsplittableFlow/Statement.lean#L306) | [`not_goemans_MSS_convexComb`](https://github.com/DiscreteAlias/unsplittable-flow/blob/38fb7f72ff1a46b2f12e7e355215dd4e74a06e77/UnsplittableFlow/Real.lean#L250) | Standard three |
| [ALM convex combination](https://github.com/DiscreteAlias/unsplittable-flow/blob/38fb7f72ff1a46b2f12e7e355215dd4e74a06e77/UnsplittableFlow/Statement.lean#L348) | [`not_goemans_ALM_convexComb`](https://github.com/DiscreteAlias/unsplittable-flow/blob/38fb7f72ff1a46b2f12e7e355215dd4e74a06e77/UnsplittableFlow/Real.lean#L255) | Standard three |

The standard three are `propext`, `Classical.choice` and `Quot.sound`. The two algorithmic statements also mention [`PolyTime`](https://github.com/DiscreteAlias/unsplittable-flow/blob/38fb7f72ff1a46b2f12e7e355215dd4e74a06e77/UnsplittableFlow/Statement.lean#L233), an uninterpreted predicate. Both proofs rule out a suitable output regardless of running time.

The [sealed file](https://github.com/DiscreteAlias/unsplittable-flow/blob/38fb7f72ff1a46b2f12e7e355215dd4e74a06e77/UnsplittableFlow/Statement.lean#L373-L383) preserves six conjecture placeholders. **None of the refutations depends on `sorryAx`.** [Reproduce the checks](https://github.com/DiscreteAlias/unsplittable-flow/blob/38fb7f72ff1a46b2f12e7e355215dd4e74a06e77/README.md#how-to-reproduce) with `python3 check.py --brute` and run `LEAN_NUM_THREADS=1 lake env leanchecker -v UnsplittableFlow` for the kernel replay.

For a discrepancy, please open an issue in the relevant repository with the commit, the statement or command, and the smallest example that shows the problem.
