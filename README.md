# A right neighborhood of 4∕9 in the closure of the single Turán spectrum

Zirun Nie · Qiuzhen College, Tsinghua University · Version 1.1, 29 December 2026

[Paper](https://ghoulrabbit.github.io/single-turan-four-ninths/paper.pdf) · [Repository PDF](paper.pdf) · [Source](paper.tex) · [Paper page](https://ghoulrabbit.github.io/single-turan-four-ninths/) · [Version 1.1](https://github.com/GhoulRabbit/single-turan-four-ninths/tree/v1.1) · [Version 1.0](https://github.com/GhoulRabbit/single-turan-four-ninths/tree/v1.0)

The closure of the Turán densities of single finite 3-graphs contains [4/9, 4/9 + ε] for some ε > 0. This answers both questions of Wanfang Chen and Xizhi Liu on the local spectrum above 4/9.

## The interval above 4/9 for a single forbidden 3-graph

Does the closure of the Turán densities of single forbidden 3-graphs contain an interval starting at 4/9?

Yes. Theorem 1.1 gives a closed interval [4/9, 4/9 + ε] of positive length. In every right neighborhood of 4/9, the closure has Hausdorff dimension one and positive Lebesgue measure.

Chen and Liu obtained a sequence of single densities approaching 4/9 from above and a separate interval with left endpoint near 0.4982. Section 8 of their paper asks whether an interval starts at 4/9. For arbitrary forbidden families, Li and Liu obtained [5/16, 1] in Theorem 1.2(ii) of their third version.

Theorem 3.3 realizes each admissible marked cone value above 4/9 as the density of a single finite forbidden 3-graph. Binary choices in a variant of Cinna Davis’s chain construction provide internal values. Varying these values at many marked vertices fills the gaps between successive edge deletions.

## Changes in version 1.1

Section 2 corrects the proof that the shadow remains connected after a vertex is deleted. The original estimate omitted edges through the deleted vertex that join different components. A second variation of the component weights now accounts for those edges.

The upper bound in Theorem 3.3 now uses the homomorphism formula for Turán density in Chen and Liu, Lemma 2.1, equation (2.1). Product projections may identify vertices, so a homomorphism need not give an injective copy.

Theorem 3.3 also obtains an explicit bounded obstruction by completing pairs. Section 1 updates the interval for arbitrary forbidden families to [5/16, 1]. The theorem statements and all finite checks are unchanged.

## 单个三元禁图图兰密度谱闭包中九分之四的右邻域

单个有限三元禁图的图兰密度所成集合的闭包，在 4/9 的每个右邻域中有多大？定理 1.1 证明，存在 ε > 0 使闭包包含 [4/9, 4/9 + ε]。因此它与每个右邻域的交集都有正的勒贝格测度，豪斯多夫维数为 1。每个逼近值都由单个有限禁图精确实现。

1.1 版修正了删点后影图连通性的证明，以及定理 3.3 中从乘积同态得到密度上界的步骤。全部定理陈述和有限核验均保持原样。

## Problem and related results

- [Chen and Liu, Section 8, p. 22](https://xliu2022.github.io/Unpolished_Manuscripts/Intervals%20in%20the%20closure%20of%20the%20single-hypergraph%20Turan%20spectrum.pdf#page=22)
- [Chen and Liu, homomorphism formula, p. 3](https://xliu2022.github.io/Unpolished_Manuscripts/Intervals%20in%20the%20closure%20of%20the%20single-hypergraph%20Turan%20spectrum.pdf#page=3)
- [Chen and Liu, formalization of their interval theorem](https://github.com/xliu2022/single-spectrum-lean)
- [Davis, chain construction](https://itsdavis.com/solved-conjectures/results/liu-mubayi-nonjump/chain/)
- [Davis, interval construction](https://itsdavis.com/solved-conjectures/results/liu-mubayi-nonjump/proof/)
- [Li and Liu, intervals for families, Theorem 1.2(ii)](https://arxiv.org/abs/2610.07049v3)
- [Liu and Mubayi, the non-jump at 4/9](https://arxiv.org/abs/2605.13567v1)
- [Bohman, Frieze and Lubetzky, triangle packing](https://arxiv.org/abs/1004.2418v1)

## Verification

Appendix A and verify_chain.py give the exact rational checks for Lemma 5.1. Run `python verify_chain.py` with Python 3.10 or later and assertions enabled. The script checks 4,200 Bernstein boxes and 1,876 curvature boxes. The combinatorial proofs are in the paper. Version 1.1 has no Lean formalization.

[verify_chain.py](verify_chain.py)

## Citation

Zirun Nie. A right neighborhood of 4∕9 in the closure of the single Turán spectrum. Preprint, version 1.1, 29 December 2026. https://github.com/GhoulRabbit/single-turan-four-ninths/tree/v1.1

[Citation file](CITATION.cff) · [File checksums](SHA256SUMS)
