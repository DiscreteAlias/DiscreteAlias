# Julian Miller · Lunars Research

I’m a systems engineer doing independent research in mathematics and physics. I choose the problems and design the checks. I use AI to help develop arguments, write code and formalize proofs.

**I want you to be able to check a result even if you distrust the process that produced it.**

- **[ExactMDP](https://github.com/DiscreteAlias/exactmdp)** · [Check an optimal decision without running the solver](https://github.com/DiscreteAlias/DiscreteAlias/blob/main/CHECKS.md#exactmdp). The checker accepts a 969-byte certificate and rejects it if you add 1/1,000 to the claimed optimum.
- **[Sextant](https://github.com/DiscreteAlias/sextant-verifier)** · [Keep the same four qubits and change one line](https://github.com/DiscreteAlias/DiscreteAlias/blob/main/CHECKS.md#sextant). The checker distinguishes a true entanglement claim, a false one and an invalid certificate.

## Can you beat 456 rectangles?

Mark six cells in every row and column of a 16 × 16 grid. Pick any two rows and any two columns. Score one point if all four corners are marked.

**456 is the maximum. Every winning grid is the same up to reordering rows and columns.**

The [Lean proof](https://github.com/DiscreteAlias/wanless-squares) gives the maximum and all ties for **every square grid from 6 × 6 up** with six marks per row and column. This is the degree-six case of [Ian Wanless’s 1999 square problem](https://github.com/DiscreteAlias/wanless-squares/blob/39a427b38ac2040460f66bf09be49520a513be1e/docs/related-work.md).

[![Two arrangements of the same 96 marks. Reordering rows and columns gathers the 36 orange dots into a solid six by six block.](./rectangles.svg)](https://github.com/DiscreteAlias/DiscreteAlias/blob/main/CHECKS.md#count-the-rectangles)

[Count them in Python](https://github.com/DiscreteAlias/DiscreteAlias/blob/main/CHECKS.md#three-examples-with-python) · [Read the Lean statement](https://github.com/DiscreteAlias/wanless-squares/blob/39a427b38ac2040460f66bf09be49520a513be1e/degree-six/Wanless/Finite.lean#L10-L50) · [See the build](https://github.com/DiscreteAlias/wanless-squares/actions/runs/52445154062/job/162237528417) · [Rebuild the proof](https://github.com/DiscreteAlias/wanless-squares/blob/39a427b38ac2040460f66bf09be49520a513be1e/degree-six/README.md#run-the-checks)

## Three more results in Lean

| Result | Where to check |
| --- | --- |
| [Monomer–dimer signs](https://github.com/DiscreteAlias/monomer-dimer-virial) · On three periodic lattices, the virial coefficients take **both signs infinitely often**. So do the entropy corrections. Positivity on the usual hypercubic grids is a separate question. | [Three theorems](https://github.com/DiscreteAlias/monomer-dimer-virial/blob/5e37cc2cfc80928a7f7f98fc92a2875f3db7ee70/lean/Virial/CanonicalThermodynamics.lean#L14-L77) · [Build](https://github.com/DiscreteAlias/monomer-dimer-virial/actions/runs/52442467320/job/162228637652) |
| [Kagome magnet](https://github.com/DiscreteAlias/kagome-plateau) · For an interval of fields in the spin-½ Heisenberg model, ground-state magnetization tends to **7/9 of saturation** as both sides of an open rectangle grow. | [Theorem](https://github.com/DiscreteAlias/kagome-plateau/blob/134660152fe7447650a9f17acf45048b853a271c/lean/Kagome/Plateau/Result.lean#L44-L56) · [Replay](https://github.com/DiscreteAlias/kagome-plateau/actions/runs/51518457608/job/159216312510) |
| [Nine rooks](https://github.com/DiscreteAlias/matching-boundary) · Allow at most two squares per row and column. A board with two everywhere can beat one with a shortfall by **824 nonattacking placements** at 28 allowed squares. That’s the last reversal. | [Example](https://github.com/DiscreteAlias/DiscreteAlias/blob/main/CHECKS.md#nine-rooks) · [General period](https://github.com/DiscreteAlias/matching-boundary/blob/3cacabb6ee390ad40765c2e793a7b4c9cdca06c8/universal/proof/FullPeriod.lean#L44-L60) · [Replay](https://github.com/DiscreteAlias/matching-boundary/actions/runs/50949445790/job/157285427175) |

**[Run three finite examples offline](https://github.com/DiscreteAlias/DiscreteAlias/blob/main/CHECKS.md)** with [one Python file](https://github.com/DiscreteAlias/DiscreteAlias/blob/main/verify_portfolio.py). The guide links each example to its general proof.

## What happens when my checker is wrong?

During a [Hadamard matrix audit](https://github.com/DiscreteAlias/hadamard6-adjudication), my code rejected a valid matrix. It treated “I can’t prove this is zero” as “this is nonzero.” [The failing example and the fix](https://github.com/DiscreteAlias/hadamard6-adjudication/blob/080036a50f497baac3905c2bafadbb13965fd2c8/slag/harness-defects.md#L132-L165) show why the checker now has a third answer, **undecided**.

## More public work

- **Mathematical physics** · [Strong spatial mixing on the cubic lattice](https://github.com/DiscreteAlias/cubic-hard-core) through activity 0.97770048, [kagome plateau width](https://github.com/DiscreteAlias/kagome-endpoint) and [conditional SU(3) plaquette bounds](https://github.com/DiscreteAlias/su3-plaquette-bounds).
- **Graphs and probability** · [Recovering a spectrum from one matching count](https://github.com/DiscreteAlias/DiscreteAlias/blob/main/CHECKS.md#one-matching-count), [independent-set boundaries](https://github.com/DiscreteAlias/independent-set-boundary), [one-switch rigidity](https://github.com/DiscreteAlias/one-switch-rigidity) and [the MUB7 graph lemma](https://github.com/DiscreteAlias/mub7-assay).
- **Formalization** · [Six versions of the unsplittable-flow conjecture](https://github.com/DiscreteAlias/unsplittable-flow) tested against Dmitry Rybin’s seven-vertex counterexample.

[Verification guide for 14 projects](https://github.com/DiscreteAlias/DiscreteAlias/blob/main/CHECKS.md) · A useful review can be as small as one definition. I welcome issues with counterexamples, failed checks or a mismatch between a question and its formal statement.
