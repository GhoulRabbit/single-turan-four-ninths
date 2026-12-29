# A right neighborhood of 4∕9 in the closure of the single Turán spectrum

Zirun Nie · Qiuzhen College, Tsinghua University · Version 1.0, 29 December 2026

[Paper](https://ghoulrabbit.github.io/single-turan-four-ninths/paper.pdf) · [Repository PDF](paper.pdf) · [Source](paper.tex) · [Paper page](https://ghoulrabbit.github.io/single-turan-four-ninths/) · [Version 1.0](https://github.com/GhoulRabbit/single-turan-four-ninths/tree/v1.0)

The closure of the Turán densities of single finite 3-graphs contains [4/9, 4/9 + ε] for some ε > 0. This answers both questions of Wanfang Chen and Xizhi Liu on the local spectrum above 4/9.

## The interval above 4/9 for a single forbidden 3-graph

Does the closure of the Turán densities of single forbidden 3-graphs contain an interval starting at 4/9?

Section 8 of Chen and Liu asks whether the closure has positive Hausdorff dimension immediately above 4/9 and whether it contains a full right neighborhood. They had obtained a sequence approaching 4/9 and an interval elsewhere. Li and Liu proved the interval [4/9, 1] for arbitrary forbidden families.

Theorem 1.1 gives an interval [4/9, 4/9 + ε] in the closure for a single forbidden 3-graph. Every right neighborhood therefore has an intersection of positive Lebesgue measure and Hausdorff dimension one with the closure. Each approximating density is realized by one finite forbidden 3-graph.

Theorem 3.3 realizes marked cones exactly. A variant of a chain construction of Cinna Davis gives binary choices of internal graphs. A uniform estimate for the gaps between their values lets many marked vertices together fill the spaces between successive edge deletions.

## 单个三元禁图图兰密度谱闭包中九分之四的右邻域

单个有限三元禁图的图兰密度所成集合的闭包，在 4/9 的任意右邻域里有没有正的豪斯多夫维数？能否包含从 4/9 开始的一整段区间？定理 1.1 肯定回答了这两个问题。存在 ε > 0 使闭包包含 [4/9, 4/9 + ε]，因而它与任意右邻域的交集都有正测度，豪斯多夫维数为 1。每个逼近值都由单个有限禁图实现。

## Problem and related results

- [Chen and Liu, Section 8, p. 22](https://xliu2022.github.io/Unpolished_Manuscripts/Intervals%20in%20the%20closure%20of%20the%20single-hypergraph%20Turan%20spectrum.pdf#page=22)
- [Chen and Liu, manuscript and formalization](https://github.com/xliu2022/single-spectrum-lean)
- [Davis, chain construction](https://itsdavis.com/solved-conjectures/results/liu-mubayi-nonjump/chain/)
- [Davis, interval construction](https://itsdavis.com/solved-conjectures/results/liu-mubayi-nonjump/proof/)
- [Li and Liu, intervals for families](https://arxiv.org/abs/2610.07049v2)
- [Liu and Mubayi, the non-jump at 4/9](https://arxiv.org/abs/2605.13567v1)
- [Pikhurko, finite patterns](https://arxiv.org/abs/1204.4423v3)
- [Bohman, Frieze and Lubetzky, triangle packing](https://arxiv.org/abs/1004.2418v1)

## Verification

Appendix A and verify_chain.py give the exact rational checks for Lemma 5.1. Run python verify_chain.py with Python 3.10 or later. The combinatorial arguments are proved in the paper. Version 1.0 has no Lean formalization.

- [verify_chain.py](verify_chain.py)

## Citation

Zirun Nie. A right neighborhood of 4∕9 in the closure of the single Turán spectrum. Preprint, version 1.0, 29 December 2026. https://github.com/GhoulRabbit/single-turan-four-ninths/tree/v1.0

[Citation file](CITATION.cff) · [File checksums](SHA256SUMS)
