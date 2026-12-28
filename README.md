# Infinitely many pairs of trees with the same filtered zonotopal Hilbert series for every polynomial

An affirmative answer to the last sentence of Problem 8.5 of B. Shapiro, I. Smirnov and A. Vaintrob, *Hilbert functions of
filtered graphical zonotopal algebras*, preprint, 28 October 2026,
[arXiv:2610.38469v1](https://arxiv.org/abs/2610.38469v1):

> Which graph operations preserve the nondegenerate profile f ↦ H_G^f, and which preserve the all-polynomial profile? Are
> there infinitely many pairs of nonisomorphic trees whose Hilbert series agree for every polynomial f?

Only the second question is answered here. The first one is not.

The article is [`note.pdf`](note.pdf) (source: `note.tex`).

## Statement

Let G be a tree with oriented edges. Give each edge e a variable φ_e, where the variables commute and φ_e² = 0. For a vertex v let X_v be the sum of the
variables of the edges leaving v minus the sum of those entering v. For a polynomial f over a field of characteristic
zero, the coefficient of t^d in the *Hilbert series* H_G^f is the number of new dimensions gained when products of at most
d of the elements f(X_v) are allowed instead of at most d − 1.

**Theorem 1.** For every m ≥ 1 the trees T_m and U_m below are not isomorphic. They have m + 27 vertices and maximum degree
three, and they have the same Hilbert series for every f. So there is such a pair on every number n ≥ 28 of vertices.

**Theorem 2.** For every r ≥ 2 there are at least 2^(r−1) pairwise nonisomorphic trees on 30r vertices, of maximum degree
three, which all have the same Hilbert series for every f.

## The trees

![The four branches A, A', B, B' and the two trees T_m and U_m](figure.png)

Write L for a single vertex, and (X) or (X, Y) for a new root with child X, or children X and Y. A branch is attached to the
rest of the tree by one more edge at its root. Put P = (L) and

    A = (P)                  A' = (L, L)                 3 vertices each
    B = (A', (P, A'))        B' = ((L, P), (L, A'))     10 vertices each

Take a path with m edges, the spine, and attach two branches at each end:

| Tree | one end | other end |
|---|---|---|
| T_m | A, B | A', B' |
| U_m | A, B' | A', B |

For Theorem 2, take r vertices on a path and join each of them to the middle vertex of the spine of a copy of T_2 or U_2.

## Why it works

Since X_v⁴ = 0 at a vertex of degree at most three, only the terms of f up to degree three matter. The constant term and a nonzero scalar factor
do not matter either.

1. **f = u + αu² + βu³ with α ≠ 0.** Replacing A' by A in any subcubic tree does not change the series. After this, T_m and
   U_m are the same tree, read from opposite ends.
2. **f = u + βu³.** Replacing B' by B does not change the series. After this, T_m and U_m are the same tree.
3. **f starts with u² or u³.** Again B' can be replaced by B.
4. **No term of degree one to three.** Both series are 1.

Neither replacement works for every f. Attached to a single vertex, A and A' give 1 + 3t + 3t² + t³ and 1 + 4t + 3t² for
f = u + u³. In the same way, B and B' give series that differ by t³ − t⁴ for f = u + u².

The trees are not isomorphic: the spine edges are the only ones with at least 14 vertices on each side, and the four branches
are different rooted trees, paired differently at the ends. The proofs are in the note. They do not depend on the programs.

## How to run the programs

Python 3.10 or later with assertions enabled (no `-O`). Only `nonisomorphism.py` needs a package:
`pip install -r requirements.txt`. Run them from this folder. Each takes about ten seconds at most.

| Command | What it checks | Last line |
|---|---|---|
| `python verify.py` | the replacements A ↔ A' and B ↔ B', from the local rules, for representative f | `VERIFY OK` |
| `python check_by_definition.py` | the same, from the definitions in the full edge algebra and from all 3¹⁰ partial orientations; the two failures above | `CHECK BY DEFINITION OK` |
| `python note_tables.py` | the rules and tables of the note, the two failures above, and T_m against U_m for m ≤ 5 and six representative f; it also prints the series of T_1 | `NOTE TABLES OK` |
| `python nonisomorphism.py` | T_m and U_m are not isomorphic for m ≤ 50; the number of trees in Theorem 2 for r ≤ 6 | `NONISOMORPHISM OK` |
| `python search.py` | the search through branches with up to 18 vertices that found B and B' (the line starting with `28`) | `SEARCH OK` |

All computations are exact, in integer arithmetic. `check_by_definition.py` shares no code with `verify.py`. In the programs,
`F` and `C` stand for A' and B'. The note can be rebuilt with `tectonic note.tex` or any recent LaTeX.

## What is taken from the paper and what is contributed

**Taken from Shapiro, Smirnov and Vaintrob**
- The definitions, the question, and the first pair of nonisomorphic trees with the same series for every f, on ten vertices
  (their Proposition 6.16).
- The method: the state sums of a branch and the theorem that equal state sums allow a replacement in any tree, the local
  tables, and the description by partial score vectors when f has no linear term.
- The replacement of A' by A when α ≠ 0 can be read off their table (6.7).

The question whether two nonisomorphic graphs can have the same series for every f goes back to G. Nenashev and B. Shapiro
([arXiv:1603.04654v1](https://arxiv.org/abs/1603.04654v1), J. Combin. Theory Ser. A 148 (2017) 316–332).

**Contributed here**
- the pair B, B' and the proof that it can be exchanged whenever f has no quadratic term or no linear term;
- the arrangement of the two partial replacements in one tree, so that every f is covered by one of them;
- the resulting infinite family, and the exponentially large sets of trees with the same series.

We do not claim that 28 vertices or the growth rate is optimal.

We make no claim of priority. We found no earlier answer as of 28 December 2026, but our literature search was limited: it did
not cover MathSciNet or Google Scholar, and some related papers were judged from their abstracts only.

## Use of AI systems

The results were found and checked with AI systems (Claude Opus 5.6, GPT-6.3 Astra). The article and the programs were
written by AI systems too. The article has not been peer reviewed. The programs and the proofs in the note are there so
that nobody has to take this on trust.

## Licence

The programs are under the MIT licence ([`LICENSE`](LICENSE)). The article, its figures and this page are under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)). © 2026 Martin Bonan.
