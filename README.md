# Julian Miller · Lunars Research

I’m a systems engineer building Lunars. I want it to get better than I am at deciding what to try next in mathematics and physics.

Today I choose the problems and design the checks. AI helps me develop arguments, write code and formalize proofs.

## Can you beat 456 rectangles?

Mark six cells in every row and column of a 16 × 16 grid. Pick two rows and two columns. Score a point if all four corners are marked.

**The maximum is 456. Every winning grid is the same up to reordering rows and columns.**

![The same 96 marks rearranged to reveal a solid orange six-by-six block.](./rectangles.svg)

[Count them in Python](https://github.com/DiscreteAlias/DiscreteAlias/blob/main/CHECKS.md#count-the-rectangles). My [AI-assisted Lean proof](https://github.com/DiscreteAlias/wanless-squares/blob/39a427b38ac2040460f66bf09be49520a513be1e/degree-six/Wanless/Consequences.lean#L10-L34) of the six-mark case of [Ian Wanless’s 1999 problem](https://github.com/DiscreteAlias/wanless-squares/blob/39a427b38ac2040460f66bf09be49520a513be1e/docs/related-work.md) gives the maximum and all ties for **every square size from 6 × 6 up**.

## How I test the checker

The orange block has 15 pairs of rows and 15 pairs of columns. That makes 225 rectangles. [My test file says 224 on purpose](https://github.com/DiscreteAlias/wanless-squares/blob/39a427b38ac2040460f66bf09be49520a513be1e/degree-six/Negative.lean.in#L3-L10). Lean must refute that claim and seven others. [A crash fails the test](https://github.com/DiscreteAlias/wanless-squares/blob/39a427b38ac2040460f66bf09be49520a513be1e/degree-six/verify.py#L62-L69).

A checker can also discard a true result. In a [matrix audit](https://github.com/DiscreteAlias/hadamard6-adjudication/blob/080036a50f497baac3905c2bafadbb13965fd2c8/slag/harness-defects.md#L132-L165), my code rejected a valid matrix. It mistook “I can’t prove this is zero” for “this is nonzero.” An exact calculation caught the error. The checker can now say **undecided**.

[ExactMDP](https://github.com/DiscreteAlias/exactmdp) catches a change of 1/1,000 to a claimed optimum. [Sextant](https://github.com/DiscreteAlias/sextant-verifier) distinguishes a false entanglement claim from an invalid certificate.

## How do you check a research decision?

Suppose a proof takes me six weeks. I can check the proof. How would I know whether the idea I dropped on Monday would have worked by Friday?

That’s what I want to test with Lunars. We’d each choose a strategy for an unfamiliar problem before seeing the other’s choice. When we disagree, I’d run both with equal budgets and compare what survives independent checking.

[Verification guide for 14 projects](https://github.com/DiscreteAlias/DiscreteAlias/blob/main/CHECKS.md)
