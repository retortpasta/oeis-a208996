# A ten-period count of five-bead necklaces

Yusuke Saito · 10 December 2026 · AI-assisted with OpenAI Codex · Unrefereed research note

[OEIS A208996](https://oeis.org/A208996) · [Paper](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Verification program](verify.py) · [Collection](https://github.com/retortpasta/integer-sequence-proofs)

**日本語要約**　総和と差に制限のある5玉の首飾りについて、準多項式の最小周期が10、漸化式の最小次数が11と判明。

R. H. Hardin's [OEIS A208996](https://oeis.org/A208996) counts cyclic words of length five on the integers from $-n$ to $n$. Their sum must vanish and consecutive letters must differ by at most $n$ in absolute value, including the last and first letters. Identify rotations only. The entry lists an empirical recurrence and Colin Barker's empirical generating function (7 July 2018).

**Theorem.** Writing $a(n)$ for the count, put

$$
\begin{aligned}
D(x)&=(1-x)^5(1+x)^2(1+x+x^2+x^3+x^4),\\
N(x)&=3x+11x^2+22x^3+36x^4+39x^5\\
&\quad +32x^6+25x^7+14x^8-x^{10}+x^{11}.
\end{aligned}
$$

Then $\sum_{n\ge1}a(n)x^n=N(x)/D(x)$. Its minimal eventual linear recurrence with constant coefficients has order 11. The count is a degree-four quasipolynomial of **least period 10**, even though the rotation group has order five.

## Why fifty values suffice

Include $a(0)=1$. For $y$ in the hyperplane $\sum_{i=0}^4 y_i=0$, define $P$ by $|y_i|\le1$ and $|y_i-y_{i+1}|\le1$ with cyclic indices. Use the integer lattice on the hyperplane, identified with $\mathbb Z^4$ by dropping the last coordinate. The origin is relatively interior, so the dimension is four. Let $L(n)$ count the lattice points of $nP$. Each nonidentity rotation fixes only the all-zero word. Burnside's lemma gives $a(n)=(L(n)+4)/5$.

At a vertex, four independent tight constraints together with the sum equation determine all coordinates. To enumerate them, adjoin a ground node $g$ of value zero. Each tight equation prescribes a difference of $+1$ or $-1$ on an edge of the 5-cycle or on a spoke to $g$. Four independent edges must form a forest, since a cycle gives a row dependence. There are two components. The component of $g$ has forced integer values. Start the other at zero, propagate signed differences, then add a common shift to that component to make the total zero.

The following finite certificate tests all $\binom{10}{4}2^4=3360$ choices of edges and signs. Discard cycles, test all original inequalities and remove duplicates. Up to cyclic shift, reflection and simultaneous sign change the following representatives result.

| Vertex | Orbit size | Denominator |
| --- | ---: | ---: |
| $(-1,0,0,1,0)$ | 10 | 1 |
| $(-1,-1/2,1/2,1,0)$ | 10 | 2 |
| $(-3,2,-3,2,2)/5$ | 10 | 5 |

By [Ehrhart's theorem for rational polytopes](https://www.maths.ed.ac.uk/~v1ranick/papers/beckrobins2.pdf) (Beck and Robins, Section 3.7), $L(n)$ has degree at most four on each residue class modulo 10. The same holds for $a(n)$. The proposed full series $(D+N)/D$ is proper because the highest terms cancel. Its poles are tenth roots of unity of multiplicity at most five. By partial fractions its coefficients likewise have degree at most four on each residue class, starting at zero. Five agreements per class suffice.

## Exact certificate

Fix the first three letters $a,b,c$ satisfying their bounds and the first two adjacency tests. Put $s=a+b+c$. The remaining letters are $d$ and $-s-d$. The five remaining bounds on these letters and adjacent differences say precisely

$$
\begin{aligned}
d&\ge\max(-n,c-n,-s-n,-s-a-n,\lceil(-s-n)/2\rceil),\\
d&\le\min(n,c+n,-s+n,-s-a+n,\lfloor(n-s)/2\rfloor).
\end{aligned}
$$

Add the nonnegative integer interval lengths to obtain $L(n)$. The included Python certificate verifies, using this count alone,

$$
D(x)\sum_{n=0}^{49}a(n)x^n \equiv D(x)+N(x)\pmod{x^{50}}.
$$

This proves the identity for every $n$ by the preceding degree bound. Neither $1$ nor $-1$ is a zero of $D+N$, and the sums of its coefficients in the five residue classes modulo five are not all equal. The latter test excludes divisibility by the irreducible fifth cyclotomic polynomial. Hence there is no cancellation. The reduced denominator gives the least recurrence order, and its poles force every quasiperiod to be divisible by two and five.

## Scope and reproduction

Run `python3 -I -B verify.py` with the standard library. The vertex enumeration and 50 coefficient checks are finite parts of the proof. Hardin's sequence dates to March 2012. A targeted search on 10 December 2026 by identifier, description and formula, including GitHub and indexed proof sites, located the empirical entry and no separate proof of this identity. This does not establish priority.
