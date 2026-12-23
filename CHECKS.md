# Two results to check

## When can a pattern reverse for the last time?

Place nine nonattacking rooks on a board. Board A has two allowed squares per row and column. Board B has one or two in each, with a shortfall somewhere. Their dimensions may differ. Give each board the same number of allowed squares.

At 26 squares, every B admits more placements than every A. At 28, one B loses by 824. At 30, every B wins again. The last exception for nine rooks is 28.

For every fixed cap $d \ge 2$, the [general theorem](https://github.com/DiscreteAlias/matching-boundary/blob/main/universal/proof/FullPeriod.lean) gives the exact last exception for sufficiently many rooks. After subtracting the quadratic and linear terms, the shortest eventual period is $d^2$ for odd $d$ and $4d^2$ for even $d$. The theorem leaves the general onset and a closed table of optimal residue costs unspecified.

**Try changing one symbol.** At cap five, [allowing equality in the strict cutoff](https://github.com/DiscreteAlias/matching-boundary/blob/main/universal/tools/Contract.lean#L86-L129) would overshoot by at least ten squares infinitely often.

## How much does one extra spin flip cost?

For the spin-1/2 kagome model, one [configuration](https://github.com/DiscreteAlias/kagome-plateau/blob/main/paper/kagome-79.tex#L180-L221) with an extra flipped spin passes the local crystal test in every radius-four window. Set the side length to 69 and the string length to 17. Counting failed windows alone misses it.

The [Lean theorem](https://github.com/DiscreteAlias/kagome-plateau/blob/main/lean/Kagome/Plateau/Result.lean) gives an interval of fields just below saturation where the limiting magnetization on open rectangles is 7/9 of saturation as both sides grow. The exact periodic result requires color compatibility and a shortest center-lattice period of at least $100 \cdot 2^{100}$. The 69-by-69 illustration lies outside that regime.

**A question for physicists.** Does the [Hamiltonian in Lean](https://github.com/DiscreteAlias/kagome-plateau/blob/main/lean/Kagome/Plateau/Pauli.lean) count each nearest-neighbor bond once with the intended sign and normalization? [Review checklist](https://github.com/DiscreteAlias/kagome-plateau/blob/main/lean/NEXT.md)

## Reproduce the finite examples

With Python 3.10 or later, from a local copy of this repository, run

```sh
python3 verify_portfolio.py
```

The [script](./verify_portfolio.py) uses the standard library and runs offline. It enumerates board component types at three sizes, recounts two specific boards by row assignments and checks all 4,761 windows. Move the two defects from 33 steps apart to seven and exactly ten windows fail. These are finite calculations. See the [matching proof checks](https://github.com/DiscreteAlias/matching-boundary/blob/main/universal/docs/Verification.md) and the [physics proof checks](https://github.com/DiscreteAlias/kagome-plateau/blob/main/lean/README.md) for the general results.
