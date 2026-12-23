# Mathematics and physics with AI

I want people to be able to check a result even if they distrust the process that produced it. I choose the questions, direct the work and run checks. AI helps develop arguments, write code and formalize proofs.

**[The matching boundary](https://github.com/DiscreteAlias/matching-boundary/tree/main/universal)** · When can an apparent pattern reverse for the last time? With nine rooks and at most two allowed squares per row and column, the last exception occurs at 28 allowed squares. The general result identifies the shortest period of the correction term.

**[The kagome plateau](https://github.com/DiscreteAlias/kagome-plateau/tree/main/lean)** · Over an interval of fields, magnetization tends to 7/9 of saturation as an open rectangle grows in both directions. I’d like physicists to check the [translation of the Hamiltonian](https://github.com/DiscreteAlias/kagome-plateau/blob/main/lean/NEXT.md).

[Check both finite examples](./CHECKS.md) with [one Python script](./verify_portfolio.py). The general theorems have separate Lean proofs.

## A year of research · 2026

In January I was asking what data a forecast could have seen. By November I was asking how to check an answer without repeating the search that found it. These are the public projects you can inspect.

| Work | What to inspect |
| --- | --- |
| July · [Unsplittable flow](https://github.com/DiscreteAlias/unsplittable-flow) | I recorded six formulations from the literature before starting the proofs. The Lean verification uses Dmitry Rybin’s seven-vertex counterexample. |
| August · [Hadamard matrices](https://github.com/DiscreteAlias/hadamard6-adjudication) | I traced which steps of a preprint the authors’ Lean audit covered. My [own test could report a mismatch and still exit successfully](https://github.com/DiscreteAlias/hadamard6-adjudication/blob/main/slag/harness-defects.md#L264-L300). |
| December · [Quantum bases](https://github.com/DiscreteAlias/mub7-assay) | An assumption could be dropped from an abstract graph lemma. The graph relaxation also suggested an extremal counting problem. |
| December · [One-switch rigidity](https://github.com/DiscreteAlias/one-switch-rigidity) | The four-, five- and six-matching problems connected a counting question with projective-plane reconstruction. |
| December · [Matching boundary](https://github.com/DiscreteAlias/matching-boundary) | What happens for every fixed degree? Check the quantifiers of the general theorem and the least period. |
| December · [Kagome plateau](https://github.com/DiscreteAlias/kagome-plateau) | Compare the bulk theorem with the stronger claims in the manuscripts. The exact dimension of the periodic ground space remains a separate question in Lean. |

A useful review can be as small as one definition. I welcome issues that point to a specific implication, a counterexample or a failed replay.
