## Part B: Concepts

<a id="why-does-float-addition-drift"></a>
### Q. Why does float addition drift?

**In plain words.** A computer stores most decimal fractions as the nearest binary fraction, so tiny errors ride along with every sum.

**Work through the arithmetic.** Adding 0.1 and 0.2 gives the binary neighbours of each, and their sum lands one step above the neighbour of 0.3, so the two do not compare equal.

**Where it breaks.** An equality check on money or on a loop counter silently fails, and you notice when a total is off by a cent or a loop never ends.

**Interview-ready answer.** "Floats store the nearest binary fraction, so sums drift by a tiny amount; compare with a tolerance, and use decimals for money."
