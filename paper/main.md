# A two-sided Ridout theorem for π

Yin-Kai Yu  
Institute of Physics, Chinese Academy of Sciences  
December 4, 2026

**Contents**

- [1 Introduction](#section-1)
- [2 Valuation profiles and the interpolation minor](#sec-profiles)
- [3 Two local expansions of the same determinant](#sec-arithmetic)
- [4 Choice of parameters and proof of the theorem](#sec-assembly)
- [5 Convergents and repetitions in the digits of $`\pi`$](#sec-digits)
- [6 All finite-prime bounds and extreme non-normality](#sec-barrier)
- [Formal verification and contributions](#paper-formal-verification-and-contributions)
- [References](#paper-references)

## Abstract

For a finite set $`P`$ of primes, let $`s_P(n)`$ be the largest divisor of $`n`$ supported on $`P`$. For every pair $`P,D`$ and every $`\varepsilon>0`$, we prove $`\lvert\pi-p/q\rvert>s_P(|p|)s_D(q)q^{-2-\varepsilon}`$ for every sufficiently large denominator and every nonzero integer numerator, including unreduced presentations. In the convergents to $`\pi`$, the two prime parts together have logarithmic size $`o(\log q)`$. In every integer base, the first repeated starting position $`r(k)`$ of a length-$`k`$ word, counted from zero, satisfies $`\limsup r(k)/k\ge2`$. We also construct uncountably many transcendental numbers satisfying all the same finite-prime inequalities for which every shift-invariant digit law occurs as a subsequential empirical limit in every base.

<a id="section-1"></a>

## 1 Introduction

For an integer $`n\ge1`$ and a finite set $`S`$ of primes, put

$$
s_S(n)=\prod_{\ell\in S}\ell^{v_\ell(n)},\qquad s_{\varnothing}(n)=1.
$$

Ridout’s extension of the Thue–Siegel–Roth theorem controls rational approximants to an algebraic irrational at the real place and at finitely many prime places [[9](#bib-ridout)]. For the transcendental number $`\pi`$, the unrestricted irrationality exponent is two [[7](#bib-openai)]. For denominators supported on a fixed finite set of primes the exponent drops to one [[10](#bib-yu), Theorems 1.1 and 1.2]. Between these extremes lie denominators with a large smooth divisor and an unrestricted cofactor. We show that the corresponding saving survives, and that prescribed prime powers in the numerator give a second, multiplicative saving.

<a id="thm-main"></a>

**Theorem 1.1.**

Let $`P,D`$ be finite sets of primes and $`\varepsilon>0`$. There is a $`Q=Q(P,D,\varepsilon)`$ such that for all integers $`q\ge Q`$ and all nonzero integers $`p`$,

$$
\left|\pi-\frac pq\right| >
 \frac{s_P(|p|)\,s_D(q)}{q^{2+\varepsilon}} .
$$

The sets may overlap and the fraction may be unreduced.

Equivalently, with $`|\ell|_\ell=\ell^{-1}`$, the error multiplied by $`\prod_{\ell\in P}|p|_\ell\prod_{\ell\in D}|q|_\ell`$ exceeds $`q^{-2-\varepsilon}`$. Taking $`P=\varnothing`$ and $`s_D(q)=q`$ recovers the smooth-denominator estimate. For $`s_D(q)\ge q^\theta`$, the exponent improves by $`\theta`$ even when $`q/s_D(q)`$ grows. For instance, if $`q=2^m r`$ with $`r`$ odd and $`2^m\le r<2^{m+1}`$, the prime 2 alone supplies a factor of order $`\sqrt q`$. Our proof gives an existence threshold.

The arithmetic argument uses the weighted interpolation geometry of [[7](#bib-openai), [10](#bib-yu)]. Its new task is to make the same nonzero minor carry all the prescribed prime powers. Two expansions of its rows expose different divisors. One displays denominator powers, the other numerator powers. Alternation forces distinct labels in each surviving term. A common valuation profile converts the resulting divisibility at individual primes into a lower bound on the scale of the analytic estimate.

For the ordinary base-$`b`$ digits define $`r_b(k)`$ as the least $`j`$ for which the length-$`k`$ word starting at $`j`$ also occurs at some $`i<j`$, numbering positions from zero. Section [5](#sec-digits) proves $`\limsup r_b(k)/k\ge2`$. The ordinary irrationality exponent alone cannot give this conclusion. The Kmošek–Shallit number has exponent two and binary first-repeat limsup $`3/2`$ in this convention [[3](#bib-bk), p. 936].

For $`0<x<1`$, write $`d_b(x)\in\{0,\ldots,b-1\}^{\mathbb N}`$ for its base-$`b`$ digits, and $`T`$ for the left shift. Give the sequence space its product topology and its Borel probabilities the weak topology.

<a id="thm-barrier"></a>

**Theorem 1.2.**

For every countable $`E\subset\mathbb R`$ there is a transcendental $`x\in(0,1)\setminus E`$ with both of the following properties.

1. The conclusion of Theorem [1.1](#thm-main) holds with $`x`$ in place of $`\pi`$, for every $`P,D,\varepsilon`$, with threshold allowed to depend on $`x`$.
2. For every $`b\ge2`$, the subsequential limits of the empirical probabilities $`\displaystyle N^{-1}\sum_{j=0}^{N-1}\delta_{T^j d_b(x)}`$ are precisely all $`T`$-invariant probabilities.

Consequently every digit in every base has lower frequency zero and upper frequency one.

Section [6](#sec-barrier) proves both properties on a single set of full measure for a changing-base Cantor probability. The digit phenomenon alone is Olsen’s extreme non-normality [[6](#bib-olsen)]. Its coexistence with all the two-sided inequalities shows that these bounds constrain early repetitions while admitting maximal oscillation of digit frequencies. The normality of $`\pi`$ remains undetermined by these results.

<a id="sec-profiles"></a>

## 2 Valuation profiles and the interpolation minor

Write $`s_S(n)=\prod_{\ell\in S}\ell^{v_\ell(n)}`$ for $`n\ge1`$. Suppose first that Theorem [1.1](#thm-main) fails for reduced fractions. There are $`q\to\infty`$ and integers $`p`$ with

<a id="eq-bad-bilat"></a>

$$
\left|\pi-p/q\right|\le s_P(|p|)s_D(q) q^{-2-\varepsilon}.\tag{2.1}
$$

For $`q\ge2`$ reducedness excludes $`p=0`$. Since the two parts divide $`|p|`$ and $`q`$, the right side is at most $`|p/q|q^{-\varepsilon}`$. Once $`q^{-\varepsilon}<1/2`$, the triangle inequality gives $`|p/q|\le 2\pi<8`$. In particular $`p/q\to\pi`$.

Put $`S=P\cup D`$. Orient a prime in $`P\setminus D`$ towards the numerator and a prime in $`D\setminus P`$ towards the denominator. For $`\ell\in P\cap D`$, use the denominator when $`\ell\mid q`$ and the numerator otherwise. Pass to a subsequence on which this finite choice is fixed. Denote the valuation on the chosen side by $`n_\ell(p,q)`$. Coprimality gives the exact identity

$$
\sum_{\ell\in S}n_\ell(p,q)\log\ell=\log\bigl(s_P(|p|)s_D(q)\bigr).
$$

This identity allows a prime common to $`P`$ and $`D`$ to change sides before subsequence extraction. Put $`w(q)=\lceil\log q\rceil`$. The nonnegative vector $`(n_\ell(p,q)\log\ell/w(q))_{\ell\in S}`$ has coordinate sum at most $`\log(8q^2)/w(q)`$. Pass to a convergent subsequence, write $`t_\ell`$ for its coordinates in the limit, and put $`\tau=\sum_\ell t_\ell`$. Thus $`0\le\tau\le2`$. Set

$$
s_0=2+\varepsilon/2,\qquad \nu=s_0-\tau>0 .
$$

Since $`w(q)/\log q\to1`$, [(2.1)](#eq-bad-bilat) implies $`|\pi-p/q|\le q^{-\nu}`$ on a tail. For any $`\delta>0`$, on a further tail the same pairs also satisfy

<a id="eq-profile-box"></a>

$$
l_\ell w(q)\le n_\ell(p,q)\log\ell\le u_\ell w(q),\qquad
 l_\ell=\max(0,t_\ell-\delta),\qquad u_\ell=t_\ell+\delta .\tag{2.2}
$$

Empty sums cover $`S=\varnothing`$ throughout.

<a id="section-2-1"></a>

### 2.1 The geometric and analytic inputs

We specify the matrix, since the two local estimates must apply to the *same* nonzero determinant. Take positive rationals $`w_0,v_0,\theta`$, with $`0<\theta<1`$, and positive integers $`m,K`$ satisfying

$$
K\theta^m<1,\qquad K(w_0/v_0)\theta^m<1.
$$

Choose $`F>2/\theta`$. The separated-weight interpolation theorem [[7](#bib-openai), Theorem 2.1], in the coordinates of [[10](#bib-yu), Theorem 2.1], prescribes successive lower bounds on $`w_1,\ldots,w_m`$, independent of the centers. Choose pairs $`(p_i,q_i)`$ from the tail above and put $`w_i=\lceil\log q_i\rceil`$. Each $`w_i`$ may exceed an arbitrary threshold specified after the previous choices. Write $`w_*=\min_i w_i`$, $`r_i=2\mathrm{i}p_i/q_i`$,

$$
T_i=\lceil Fw_i/v_0\rceil,\qquad
 G_i(t)=\sum_{1\le k<T_i}(-1)^{k-1}t^k/k .
$$

Rows $`\rho=(j,s,\beta)`$ satisfy $`0\le j<K`$ and $`v_0s+w\cdot\beta/\theta<H`$. Columns $`\sigma=(h,\alpha)`$ satisfy $`w_0h+w\cdot\alpha\le H`$. All indices are nonnegative integers. The entry is

<a id="eq-bilat-entry"></a>

$$
[t^s u^\beta](1+t)^h\prod_i(jr_i+G_i(t)+u_i)^{\alpha_i}.\tag{2.3}
$$

For each $`i`$ the centers $`jr_i`$ are distinct since $`p_i\ne0`$. Replacing $`\log(1+t)`$ by $`G_i`$ in the interpolation map is an invertible change of jet coordinates since the correction has weight $`v_0T_i>w_i/\theta`$, the weight of $`u_i`$. Hence for arbitrarily large integers $`H`$ the matrix has full row rank. For each such $`H`$ choose a nonzero square minor using all $`R`$ rows, with matrix $`M`$ and determinant $`\Delta`$. Define

$$
x=\frac{1}{RH}\sum_\rho w\cdot\beta_\rho,\qquad
 V=\#\{\gamma\in\mathbb N^m\mid w\cdot\gamma\le AH\}.
$$

In particular $`0\le x\le\theta`$.

For $`0<A,\eta<1`$ put $`a=A(1-\eta)`$ and $`c=(\log 2)/4`$. The analytic estimate for [(2.3)](#eq-bilat-entry) is

<a id="eq-bilat-analytic"></a>

$$
\frac{\log|\Delta|}{RH}
 \le E_{\rm an}+o(1)+
 \max\left\{-\frac{c\eta^2R}{HV},-\nu(a-x)\right\},\tag{2.4}
$$

where, for fixed data, the error tends to zero uniformly over the selected columns and

$$
E_{\rm an}=\frac{\nu}{F}+\frac{2\log2}{v_0}+\frac{100K}{w_0}
 +\frac{\log4+\log(2K)+\nu+\log(200K)}{w_*}.
$$

This is [[10](#bib-yu), Proposition 2.3] in its general-denominator form. For clarity, the translation in its proof writes $`z=2\pi\mathrm{i}j+ \log(1+t)`$ and $`jr_i+G_i(t)=z+j(r_i-2\pi\mathrm{i})+G_i(t)-\log(1+t)`$. The approximation hypothesis used there is $`|r_i-2\pi\mathrm{i}|\le 2q_i^{-\nu}`$. The unrestricted statement for arbitrary $`q_i\ge2`$ and $`\nu\ge0`$ is given by `analytic_upper_bound` in `ResearchPaperAnalysis.lean` of [[10](#bib-yu)]. This range matters since $`\nu`$ extracted above can be smaller than one.

<a id="sec-arithmetic"></a>

## 3 Two local expansions of the same determinant

Let $`d_i=\operatorname{lcm}(1,\ldots,T_i-1)`$, with empty lcm equal to one, and set $`\mathcal D=\prod_i d_i^{\lfloor H/w_i\rfloor}`$. For a multi-index $`\alpha`$ write $`q^\alpha=\prod_iq_i^{\alpha_i}`$. Multiply column $`\sigma`$ of $`M`$ by $`q^{\alpha_\sigma}`$ and row $`\rho`$ by $`\mathcal D/q^{\beta_\rho}`$. The resulting matrix has entries

<a id="eq-bilat-cleared"></a>

$$
B_{\rho,\sigma}=\mathcal D[t^s u^\beta](1+t)^h
       \prod_i(2\mathrm{i}jp_i+q_iG_i(t)+u_i)^{\alpha_i}
       \ \in\mathbb Z[\mathrm{i}].\tag{3.1}
$$

Indeed $`\alpha_i\le\lfloor H/w_i\rfloor`$. Set $`\binom{\alpha}{\gamma}=\prod_i\binom{\alpha_i}{\gamma_i}`$, with terms outside the natural index ranges omitted, and abbreviate $`z_{ji}=2\mathrm{i}jp_i`$. In all expansions $`w\cdot\gamma\le H`$.

#### Numerator expansion.

Taylor translation in the variables $`u_i`$ gives

$$
B_{\rho,\sigma}=\sum_{\gamma\ge\beta}
    \binom{\gamma}{\beta}\prod_i z_{ji}^{\gamma_i-\beta_i}
    V_{s,\gamma}(\sigma),\qquad
 V_{s,\gamma}(\sigma)=\mathcal D[t^s u^\gamma](1+t)^h
                   \prod_i(q_iG_i(t)+u_i)^{\alpha_i}.
$$

The Gaussian-integer vector $`V_{s,\gamma}`$ is common to all rows with the same label $`(s,\gamma)`$, independently of their center $`j`$.

#### Denominator expansion.

Choose $`\gamma_i`$ of the $`\alpha_i`$ factors to contribute either $`u_i`$ or $`q_iG_i(t)`$, and then choose $`\beta_i`$ of these to contribute $`u_i`$. Expanding $`(1+t)^h`$ gives the vector with label $`(j,k,\gamma)`$,

$$
W_{j,k,\gamma}(\sigma)=
 \binom hk\binom{\alpha}{\gamma}\prod_i z_{ji}^{\alpha_i-\gamma_i}
 \quad(\gamma\le\alpha,\ k\le h),
$$

taken to be zero outside the indicated range. The row is the sum of these vectors, supported at its own $`j`$, with scalar coefficients

$$
\binom{\gamma}{\beta}
 \prod_i q_i^{\gamma_i-\beta_i}\,
 \mathcal D[t^{s-k}]\prod_i G_i(t)^{\gamma_i-\beta_i}
 \qquad(\gamma\ge\beta,\ k\le s).
$$

Only $`\gamma_i\le\lfloor H/w_i\rfloor`$ occur, so the last coefficient after multiplication by $`\mathcal D`$ is integral. This expansion recovers the denominator decomposition of [[10](#bib-yu), Lemma 3.2]. The numerator expansion has a different label set and extracts the power of the numerator even when $`j=0`$ (as usual, monomials have constant term $`z^0=1`$).

<a id="prop-bilat-minor"></a>

**Proposition 3.1.**

Let $`L=\sum_{\ell\in S}l_\ell`$ and $`U=\sum_{\ell\in S}u_\ell`$ in [(2.2)](#eq-profile-box). Suppose

<a id="eq-bilat-low"></a>

$$
N_p=(1+\lfloor H/v_0\rfloor)V\le\eta R,\qquad
 N_q=K(1+\lfloor H/w_0\rfloor)V\le\eta R .\tag{3.2}
$$

Then

<a id="eq-bilat-lower"></a>

$$
\frac{\log|\Delta|}{RH}\ge
 -1+aL+(1-U)x-E_{\rm ar},\qquad
 E_{\rm ar}=\frac{\Lambda Fm}{v_0}+\frac{\theta}{w_*},
 \qquad \Lambda=4\log2 .\tag{3.3}
$$

*Proof.*

Fix $`\ell\in S`$ and set $`e_\ell(\gamma)=\sum_i n_\ell(p_i,q_i)\gamma_i`$. Use the numerator or denominator expansion according to the common orientation of $`\ell`$. In either expansion, if a scalar coefficient is nonzero, then $`\gamma\ge\beta`$ and the scalar is divisible in $`\mathbb Z[\mathrm{i}]`$ by $`\ell^{e_\ell(\gamma)-e_\ell(\beta)}`$. For the denominator coefficients this uses integrality of the Taylor factor *after* the displayed powers of $`q_i`$ have been extracted.

Expand $`\det B`$ by multilinearity in its rows. Terms with a repeated vector label have zero determinant. Call a label low if $`w\cdot\gamma\le AH`$. The respective numbers of low labels are at most $`N_p`$ and $`N_q`$ in [(3.2)](#eq-bilat-low), since the labels carry $`s\le H/v_0`$ or $`(j,k)`$ with $`k\le H/w_0`$. For a high label, $`e_\ell(\gamma)\log\ell\ge l_\ell w\cdot\gamma\ge l_\ell AH`$. Set $`N=N_p`$ or $`N=N_q`$ as appropriate. Every nonzero term, and hence $`\det B`$, is divisible by $`\ell^{b_\ell}`$, where

$$
b_\ell=\max\left\{0,(R-N)
 \left\lceil\frac{l_\ell AH}{\log\ell}\right\rceil
             -\sum_\rho e_\ell(\beta_\rho)\right\}.
$$

The argument may choose a different expansion for each $`\ell`$. All the divisibilities concern the same Gaussian integer. Distinct rational prime powers are comaximal in $`\mathbb Z[\mathrm{i}]`$ by integer Bézout, so their product divides $`\det B`$. The remaining nonzero Gaussian integer has modulus at least one. Since $`e_\ell(\beta)\log\ell\le u_\ell w\cdot\beta`$, it follows that

$$
\log|\det B|\ge\sum_\ell b_\ell\log\ell\ge RH(aL-Ux).
$$

To undo the scaling, the column cost is at most $`\sum_\sigma w\cdot\alpha_\sigma\le RH`$. The row recovery is at least

$$
\sum_{\rho,i}\beta_{\rho i}\log q_i
 \ge RHx-\sum_{\rho,i}\beta_{\rho i}
 \ge RH(x-\theta/w_*).
$$

Lastly $`\log\operatorname{lcm}(1,\ldots,n)\le\Lambda n`$ ([[10](#bib-yu), Section 3]). Since $`T_i-1<Fw_i/v_0`$, $`\log\mathcal D\le \Lambda HFm/v_0`$. Subtracting $`R\log\mathcal D`$ gives [(3.3)](#eq-bilat-lower).

□

<a id="sec-assembly"></a>

## 4 Choice of parameters and proof of the theorem

Apply the shape lemma [[10](#bib-yu), Lemma 4.1] with exponent $`s_0-1>1`$. It gives rational parameters $`\theta,A,B_0,C,\eta`$ with

$$
0<A^2<\theta<A<B_0<\min(1/C,C\theta),\quad
 C>A/\theta>1,\quad C\theta<1,\quad 0<\eta<1,
$$

and $`(s_0-1)(a-\theta)>1-a`$. In particular $`a>\theta`$ and $`s_0a-(s_0-1)\theta-1>0`$. As $`\delta\downarrow0`$, $`L,U\to\tau`$. Choose a fixed $`\delta>0`$ in [(2.2)](#eq-profile-box) small enough that

<a id="eq-bilat-gap"></a>

$$
G=(\nu+L)a-(\nu+U-1)\theta-1>0,\qquad U-L\le1.\tag{4.1}
$$

Here $`\nu+U\ge\nu+\tau=s_0>2`$. The signed row term in [(3.3)](#eq-bilat-lower) is kept until this choice has been made.

Take $`\kappa=\min(G,1/2)`$. Choose $`F>2/\theta`$ so $`\nu/F<\kappa/4`$. For each candidate dimension set

$$
K=\lfloor C^m\rfloor,\qquad w_0=B_0^{-m},\qquad
 v_0=2K\theta^m w_0 .
$$

Both interpolation inequalities hold. At fixed $`m`$ the simplex volume formulas (or a Riemann sum, as in [[10](#bib-yu), Lemma 2.2]) give

$$
R\sim\frac{K\theta^m H^{m+1}}{(m+1)!\,v_0\prod_iw_i},\qquad
 V\sim\frac{A^m H^m}{m!\prod_iw_i}.
$$

In particular the limits needed to choose the dimension are

$$
\begin{aligned}
\lim_{H\to\infty}\frac{c\eta^2R}{HV}
 &=\frac{c\eta^2}{2(m+1)}(B_0/A)^m,\\
 \lim_{H\to\infty}\frac{N_p}{R}
 &=\frac{m+1}{K}(A/\theta)^m,&
 \lim_{H\to\infty}\frac{N_q}{R}
 &=2(m+1)KA^m .
\end{aligned}
$$

They are independent of the transverse weights $`w_i`$. As $`m`$ grows, the first limit tends to infinity and the other two tend to zero, by $`B_0>A`$, $`C>A/\theta`$ and $`CA<1`$. Also $`K/w_0\to0`$ and $`v_0\sim2(C\theta/B_0)^m`$, with $`C\theta/B_0>1`$. Choose $`m`$ so the three limits are respectively $`>2`$, $`<\eta/2`$ and $`<\eta/2`$, and $`(\Lambda Fm+2\log2)/v_0+100K/w_0<\kappa/4`$. Finally choose the $`m`$ pairs successively from the profile tail. Impose the interpolation thresholds and take $`w_*`$ sufficiently large that all terms in $`E_{\rm ar}+E_{\rm an}`$ with denominator $`w_*`$ sum to less than $`\kappa/4`$.

For a sufficiently large full-rank $`H`$, [(3.2)](#eq-bilat-low) holds, $`c\eta^2R/(HV)>3/2`$, and $`E_{\rm ar}+E_{\rm an}+|o(1)|<\kappa`$. Put $`D_0=-1+aL+(1-U)x`$. Then

$$
aL+(1-U)x=L(a-x)+(1+L-U)x\ge0 ,
$$

so $`D_0\ge-1`$. Also

$$
D_0+\nu(a-x)
   =(\nu+L)a-(\nu+U-1)x-1
   \ge(\nu+L)a-(\nu+U-1)\theta-1=G .
$$

The first inequality puts $`D_0`$ more than $`1/2`$ above the collision term of [(2.4)](#eq-bilat-analytic). The second puts it at least $`G`$ above the other term. Equations [(2.4)](#eq-bilat-analytic) and [(3.3)](#eq-bilat-lower) are incompatible. This proves Theorem [1.1](#thm-main) for reduced fractions.

For completeness let $`p=g p'`$, $`q=gq'`$ with $`g=\gcd(|p|,q)`$ and $`p\ne0`$. The expression on the right of [(2.1)](#eq-bad-bilat) changes from that for $`(p',q')`$ by the factor $`s_P(g)s_D(g)g^{-2-\varepsilon}\le g^{-\varepsilon}\le1`$. Thus the reduced conclusion deals with all $`q'`$ above its threshold. For $`q'`$ bounded, any counterexample with $`q`$ large still has $`|p'/q'|<8`$, by the initial size estimate. There are only finitely many such reduced fractions. Their distances to $`\pi`$ have a positive minimum by irrationality, whereas the right side of [(2.1)](#eq-bad-bilat) is at most $`8q^{-\varepsilon}`$. Finally $`p=0`$ satisfies the claimed lower bound directly with the convention $`s_P(0)=1`$, since $`s_D(q) q^{-2-\varepsilon}\le q^{-1-\varepsilon}`$. This completes the proof.

<a id="sec-digits"></a>

## 5 Convergents and repetitions in the digits of $`\pi`$

<a id="section-5-1"></a>

### 5.1 Prime parts along the convergents

Write $`p_j/q_j`$ for the simple continued-fraction convergents to $`\pi`$, in lowest terms with $`q_j>0`$.

<a id="cor-convergents"></a>

**Corollary 5.1.**

For any two fixed finite sets $`P,D`$ of primes,

$$
\lim_{j\to\infty}
 \frac{\log\bigl(s_P(|p_j|)s_D(q_j)\bigr)}{\log q_j}=0 .
$$

*Proof.*

The convergents have $`q_j\to\infty`$ and $`|\pi-p_j/q_j|\le q_j^{-2}`$. Theorem [1.1](#thm-main), applied with any $`\varepsilon>0`$, gives $`1\le s_P(|p_j|)s_D(q_j)<q_j^\varepsilon`$ for all sufficiently large $`j`$. Taking logarithms proves the assertion.

□

For $`P=\varnothing`$, this controls the total contribution of every fixed collection of primes to the denominator. In particular it implies that the greatest prime factor of $`q_j`$ tends to infinity, as in [[10](#bib-yu), Corollary 1.3]. Indeed a subsequence with bounded greatest prime factor would have $`s_D(q_j)=q_j`$ for one fixed $`D`$.

<a id="section-5-2"></a>

### 5.2 Separation of two equal factors

Fix an integer base $`b\ge2`$. Write $`w_0w_1\cdots`$ for the fractional digits of $`\pi`$ in base $`b`$, numbering the first digit after the radix point by zero. For $`i,L\ge0`$, let $`w[i,i+L)`$ be the word of length $`L`$ starting at $`i`$. Let $`D`$ consist of the prime divisors of $`b`$. Theorem [1.1](#thm-main) with $`P=\varnothing`$ implies the following estimate for every $`\eta>0`$ and all sufficiently large $`q`$:

<a id="eq-base-divisor"></a>

$$
b^a\mid q \quad\Longrightarrow\quad
 \left|\pi-\frac pq\right|>b^a q^{-2-\eta}
 \quad(a\ge0,\ p\in\mathbb Z).\tag{5.1}
$$

Here $`s_D(q)\ge b^a`$, and the case $`p=0`$ follows immediately from $`b^a\le q`$.

<a id="lem-separation"></a>

**Lemma 5.2.**

For every $`\eta>0`$, if $`d\ge1`$, $`i+d`$ is sufficiently large, and $`w[i,i+L)=w[i+d,i+d+L)`$, then

$$
L\le d+\eta(i+d).
$$

Consequently, for each fixed $`C>0`$, equal factors of length $`L`$ with starts $`i<i+d\le Ck`$ satisfy $`L\le d+o_C(k)`$ as $`k\to\infty`$, uniformly in the two starts and in $`L`$.

*Proof.*

Take $`q=b^i(b^d-1)`$ and $`p=\lfloor b^{i+d}\pi\rfloor-\lfloor b^i\pi\rfloor`$. The two fractional parts $`\{b^{i+d}\pi\}`$ and $`\{b^i\pi\}`$ have their first $`L`$ digits in common. Thus $`|q\pi-p|\le b^{-L}`$. Since $`q\ge b^{i+d}/2`$, estimate [(5.1)](#eq-base-divisor) applies once $`i+d`$ is large. It yields $`b^{i+L}<q^{1+\eta}\le b^{(1+\eta)(i+d)}`$, proving the first assertion. For the uniform statement, fix $`\delta>0`$ and take $`\eta C<\delta`$. The finitely many pairs of starts below the resulting threshold each have finite common prefix: equality for all lengths would make the digit expansion eventually periodic. For all large $`k`$ we therefore have $`L-d\le\delta k`$ for every pair.

□

For a word of length $`M`$ starting at $`i`$ and having period $`d`$, the factors at $`i`$ and $`i+d`$ agree for $`M-d`$ digits if $`M\ge d`$. Hence $`M\le\eta i+(2+\eta)d`$ for all sufficiently large $`i+d`$, even when $`d`$ varies with $`i`$.

<a id="section-5-3"></a>

### 5.3 The first repeated factor

Let $`r_b(k)`$ be the least $`r>0`$ for which $`w[r,r+k)`$ occurs at an earlier start. The $`r_b(k)`$ factors starting at $`0,\ldots,r_b(k)-1`$ are pairwise distinct. Thus $`r_b(k)`$ is the initial non-repetitive complexity in the convention of [[5](#bib-nicholson)]. Let $`p_b(k)`$ count the distinct length-$`k`$ factors occurring anywhere in the expansion.

<a id="thm-first-repeat"></a>

**Theorem 5.3.**

In every integer base $`b\ge2`$,

$$
\limsup_{k\to\infty}\frac{p_b(k)}k
 \ \ge\ \limsup_{k\to\infty}\frac{r_b(k)}k
 \ \ge\ 2.
$$

*Proof.*

Write $`r=r_b(k)`$. Exactly one earlier start $`i=i(k)<r`$ matches $`r`$ for length $`k`$. The sequence $`r_b(k)`$ is nondecreasing. Whenever it is constant from $`k`$ to $`k+1`$, uniqueness gives $`i(k+1)=i(k)`$. Also $`r_b(k)\to\infty`$: otherwise some fixed pair of starts would match for arbitrarily large lengths, giving eventual periodicity.

Suppose that $`r_b(k)\le\kappa k`$ eventually for some $`1<\kappa<2`$. At a sufficiently large strict increase put $`s=r_b(k+1)>r`$, $`j=i(k+1)`$, $`t=r-i`$, and $`u=s-j`$. Lemma [5.2](#lem-separation) gives $`t,u\ge k-o(k)`$, uniformly over these increases. Hence $`i,j\le(\kappa-1)k+o(k)`$ and $`s-r\le(\kappa-1)k+o(k)`$.

Suppose $`j\ge i`$, and set $`X=s-r>0`$, $`Y=j-i\ge0`$. Both are smaller than $`k`$. On the intersection of $`[i,i+k)`$ and $`[j,j+k)`$, translating by $`t`$ or by $`u`$ gives the same digits. We obtain two equal factors of length $`k-Y`$ whose starts differ by $`|t-u|=|X-Y|`$. On the intersection of $`[r,r+k)`$ and $`[s,s+k)`$, translating back by $`t`$ or by $`u`$ gives two equal factors of length $`k-X`$ with the same start difference. All starts are $`O(k)`$. If $`X\ne Y`$, Lemma [5.2](#lem-separation) applied to the longer of these factors gives

$$
k\le |X-Y|+\min(X,Y)+o(k)
   =\max(X,Y)+o(k)\le(\kappa-1)k+o(k),
$$

a contradiction. If $`X=Y`$, then $`t=u`$ and $`0<j-i<k`$. The new matching interval $`[j,j+k+1)`$ contains $`i+k`$. It extends the old match at starts $`i,r`$ through its next digit, contrary to $`s>r`$.

Thus at every sufficiently late strict increase the earlier start $`i(k)`$ must decrease strictly. It stays constant on each intervening plateau. Infinitely many strict increases would force an infinite descent of nonnegative integers. This proves the bound for $`r_b`$; the bound for $`p_b`$ follows from $`p_b(k)\ge r_b(k)`$.

□

#### Comparison with the ordinary irrationality exponent.

Bugeaud, Kaneko and Kim [[2](#bib-bkk), Theorem 1.3] give the lower bound $`4/3`$ for the upper limit of total complexity divided by $`k`$ under the hypothesis $`\mu(x)=2`$. An example shows that this hypothesis alone cannot give either of the two lower bounds $`2`$ just proved. For the Kmošek–Shallit number

$$
\xi=\sum_{m\ge1}2^{-2^m},
$$

the continued-fraction partial quotients are bounded, so $`\mu(\xi)=2`$. Bugeaud and Kim [[3](#bib-bk), p. 936] record the upper limit $`5/2`$ for the shortest prefix containing a repeated length-$`k`$ factor, divided by $`k`$. Its length in our convention is $`r_2(k)+k`$, so the upper limit for $`r_2(k)/k`$ is $`3/2`$.

For completeness, the upper estimates follow by elementary counting. The 1s of $`\xi`$ occupy precisely the one-based positions $`2,4,8,\ldots`$. Given $`n\ge1`$, choose a power of two $`A`$ with $`2A\le n+1<4A`$. If $`n<3A`$, the factors with zero-based starts $`A`$ and $`3A`$ agree: each has its only 1 at offset $`A-1`$. If $`n\ge3A`$, the factors with starts $`4A`$ and $`4A+1`$ are both zero. In either case $`2r_2(n)\le3(n+1)`$. For total complexity, take $`n\ge2`$ and choose a power $`A`$ with $`2A\le n<4A`$. There are at most $`n+1`$ factors with at most one 1 and at most $`A`$ further factors with start less than $`A`$. A factor with start $`i\ge A`$ and at least two 1s must contain the one-based positions $`2A`$ and $`4A`$: if its first 1 were at or beyond $`4A`$, the next 1 would be at distance at least $`4A`$. Thus $`\max(A,4A-n)\le i<2A`$. It follows that

$$
p_2(n)\le n+1+A+\min(A,n-2A)\le 1+\tfrac53 n,
$$

by splitting at $`n=3A`$. The same count holds if any subset of the powers of two is deleted from the support: a factor starting at or after $`A`$ with two surviving 1s must still contain $`2A`$ and reach at least $`4A`$.

<a id="section-5-4"></a>

### 5.4 A finite obstruction to two block templates

A second consequence of [(5.1)](#eq-base-divisor) acts at every sufficiently large scale. Here a block of length $`t`$ is identified with the integer in $`[0,b^t)`$ that it represents, retaining leading zeros when passing back to words.

<a id="thm-fifteen"></a>

**Theorem 5.4.**

Fix $`b\ge2`$ and $`C>0`$. For all sufficiently large $`t`$ and all integers $`0\le i\le Ct`$, the fifteen consecutive disjoint length-$`t`$ blocks of $`\pi`$ starting at $`i`$ take at least three distinct values.

*Proof.*

We first establish a finite assertion. Let

$$
{\cal F}=\{(1,0),(2,0),(3,0),(1,2),(1,4),(6,0)\}.
$$

Every binary word $`e_0,\ldots,e_{14}`$ has a substring starting at some $`a`$ with $`a+2d<15`$, where $`d=h+l`$ for some $`(h,l)\in{\cal F}`$, such that

<a id="eq-finite-relation"></a>

$$
e_{a+j+d}+e_{a+j+h}=e_{a+j+l}+e_{a+j}\qquad(0\le j\le d).\tag{5.2}
$$

Here is a reproducible enumeration. Start with the set containing the empty word. Extend each surviving word by each of $`0,1`$. For each pair $`(h,l)`$ with $`2d+1`$ at most the new length $`m`$, test [(5.2)](#eq-finite-relation) at $`a=m-2d-1`$; discard the extension when all $`d+1`$ equalities hold. Checking only this suffix suffices because every previous substring survived the preceding round. The successive cardinalities for $`m=0,\ldots,15`$ are

$$
1,2,4,6,10,14,20,20,22,24,30,24,24,16,8,0.
$$

The recursion and its empty final list are also certified in `BlocksCertificate.lean`.

Put $`B=b^t`$, and let $`W_j`$ denote the integer represented by the block starting at $`i+jt`$. If the blocks have at most two values, write $`W_j=U+(V-U)e_j`$ for $`0\le j<15`$. Choose the relation above and set $`P(T)=(T^h-1)(T^l+1)=\sum_{v=0}^{d}c_vT^v`$. Since $`P(1)=0`$, equation [(5.2)](#eq-finite-relation) holds for the actual $`W_j`$ as well. For $`x_v=\{b^{i+(a+v)t}\pi\}`$, expanding in base $`B`$ gives

$$
x_v=\sum_{j=0}^d W_{a+v+j} B^{-j-1}+\theta_v B^{-d-1},
 \qquad 0\le\theta_v<1 .
$$

All displayed block sums cancel in $`\sum_v c_v x_v`$. The sum of absolute coefficients of $`P`$ is at most four. Writing $`\|z\|`$ for distance to the nearest integer and $`q=b^{i+at}P(B)>0`$, we get $`\|q\pi\|\le4 B^{-d-1}`$.

On the other hand $`P(B)\le2B^d`$, $`P(B)\ge B-1`$, and $`q\le2B^{C+a+d}\le2B^{C+15}`$. By [(5.1)](#eq-base-divisor), for $`t`$ sufficiently large,

$$
\|q\pi\|>b^{i+at}q^{-1-\eta}
      =P(B)^{-1}q^{-\eta}
      \ge 2^{-1-\eta} B^{-d-\eta(C+15)} .
$$

Taking $`\eta=1/(2(C+15))`$ yields a contradiction for all large $`t`$, uniformly in $`i,U,V`$.

□

<a id="cor-hamming"></a>

**Corollary 5.5.**

Fix integers $`b,k\ge2`$. Consider the class of digit sequences $`v`$ for which, at each scale $`t=k^j`$, the aligned blocks $`v[mt,(m+1)t)`$, $`m\ge0`$, take at most two distinct values. If $`H_v(N)=\#\{n<N:v_n\ne w_n\}`$, then

$$
\lim_{N\to\infty}\inf_v \frac{H_v(N)}{\log N}=+\infty .
$$

In particular the estimate is uniform over all letter-to-digit codings of fixed points of binary $`k`$-uniform substitutions.

*Proof.*

Fix a positive integer $`M`$. For large $`N`$, take the largest power $`t`$ of $`k`$ at most $`N/(30(M+1))`$. From the first multiple of $`t`$ at or after $`N`$, fit $`M`$ disjoint groups of fifteen aligned blocks into $`[N,2N)`$. This is possible because $`(15M+1)t\le N`$. Every group starts at position at most $`2N<60k(M+1)t`$. By Theorem [5.4](#thm-fifteen) at least one digit of every group disagrees with $`v`$, uniformly in $`v`$. Consequently $`H_v(2N)-H_v(N)\ge M`$ for all sufficiently large $`N`$. Summing at dyadic scales and using monotonicity for intermediate $`N`$ gives $`\liminf_{N\to\infty}\inf_v H_v(N)/\log N\ge M/\log2`$. Now let $`M`$ grow. For a binary $`k`$-uniform substitution fixing an infinite word, its aligned $`k^j`$-blocks are the $`j`$-fold substitution images of the two letters. A letter coding preserves the asserted two-template property.

□

<a id="sec-barrier"></a>

## 6 All finite-prime bounds and extreme non-normality

We prove Theorem [1.2](#thm-barrier) by constructing a single probability measure on the real line. Its typical points satisfy the conclusion of Theorem [1.1](#thm-main) with $`x`$ in place of $`\pi`$, and in every base their empirical digit measures have every invariant measure as a limit point. Olsen proved that the extreme digit-frequency property alone defines a residual set [[6](#bib-olsen)]. Becher, Reimann and Slaman prescribed the ordinary irrationality exponent almost everywhere on Cantor-type sets of prescribed Hausdorff dimension [[1](#bib-brs)]. Here the arithmetic condition involves both prime parts, and the digit condition holds on the same set of full measure for the measure we construct.

<a id="section-6-1"></a>

### 6.1 A changing-base interval construction

For $`b\ge2`$ put $`\mathcal A_b=\{0,\ldots,b-1\}`$. Schedule pairs $`(b_j,v_j)`$, $`j\ge1`$, with $`2\le b_j\le j+2`$ and $`v_j`$ a nonempty word on $`\mathcal A_{b_j}`$, so that every such pair of a base and a word occurs infinitely often. For example, repeat the first $`n`$ terms of an enumeration for each $`n=1,2,\ldots`$, inserting copies of the job $`(2,0)`$ whenever the next base exceeds $`j+2`$.

Start with the closed interval $`[0,1]`$. At the beginning of stage $`j`$ all retained parent intervals have the same width $`L`$. Write $`b=b_j`$, $`\ell=|v_j|`$, and set

$$
k=\left\lceil\log_b(2/L)\right\rceil,\qquad
 m=j^3(k+\ell+1).
$$

In a parent with left endpoint $`a`$, retain the closed $`b^{-k}`$-grid cell with left endpoint $`b^{-k}\lceil b^k a\rceil`$. This cell lies in the parent since $`2b^{-k}\le L`$, and its width exceeds $`L/(2b)`$. In the following $`m`$ successive $`b`$-adic subdivisions prescribe the next digit by repeating $`v_j`$ cyclically. At positions $`j,2j,\ldots,m`$ of this newly written segment, retain all $`b`$ digits instead. The base switch and every digit subdivision count as separate levels.

Give each retained child an equal share of its parent’s mass. This specifies a probability on infinite paths, for example by using independent uniform choices at the free positions. Map each path to the unique point of its nested intervals. Every step shrinks the width by at least two, so the endpoint map is a uniform limit of finite-level left endpoints and is measurable. Write $`\lambda`$ for the pushforward. At a level with $`M`$ cells, each path cylinder has mass $`1/M`$. The cells are aligned, have equal width, and have disjoint interiors. A point belongs to at most two of them, so its mass is at most $`2/M`$. Since each stage contains a free position, $`M`$ tends to infinity. Thus $`\lambda`$ has no atoms. After discarding the countable set of all grid endpoints, membership in each retained cell agrees with the digits of the ordinary expansion, and each retained cell has mass $`1/M`$.

<a id="section-6-2"></a>

### 6.2 All invariant digit laws occur

Let $`d_b(x)\in\mathcal A_b^{\mathbb N}`$ be the digit stream after the radix point, and let $`T`$ denote the left shift. For a finite word $`w`$ of length $`h`$ let $`[w]`$ denote the cylinder with prefix $`w`$. The empirical probability is

$$
\eta_{b,N}(x)=N^{-1}\sum_{i=0}^{N-1}\delta_{T^i d_b(x)}.
$$

Fix a point on a retained path off the discarded endpoints, a base $`b`$ and a periodic word $`v^\infty`$. Let $`\nu_v`$ be its cyclic orbit distribution. At a stage with job $`(b,v)`$, compare the first $`N=k+m`$ starting positions with the indicated periodic template. The first $`k`$ positions can contribute a counting error at most $`k`$. Among the remaining $`m`$ positions, each of the $`m/j`$ free digits can affect at most $`h`$ windows, and at most $`h-1`$ windows reach beyond the end of the segment. The count in $`m`$ starts of the undisturbed periodic stream differs from $`m\nu_v([w])`$ by at most $`\ell`$, by division into complete periods. Consequently

$$
\big|\eta_{b,N}(x)([w])-\nu_v([w])\big|
 \le \frac{k+hm/j+h+\ell}{k+m}.
$$

Along the infinitely many stages for this fixed job the right-hand side tends to zero for every $`w`$. The lengths tend to infinity since $`m\ge j^3`$. Convergence on all cylinders gives weak convergence: locally constant functions are uniformly dense in the continuous functions of the compact digit space.

We recall a short proof that the cyclic orbit distributions are dense among invariant probabilities. Fix an invariant law $`\nu`$, a maximum test length $`h`$, and an integer $`H\gg h`$. Approximate the probabilities of the finitely many $`H`$-words by rational weights of common denominator $`K`$ and total mass one, with arbitrarily small total variation error. Concatenate each $`H`$-word as many times as its integer weight prescribes, and repeat the resulting $`KH`$-letter word periodically. For a test word $`w`$ of length at most $`h`$, at every offset inside an $`H`$-block where $`w`$ fits, the exact marginal of $`\nu`$ gives occurrence probability $`\nu([w])`$ by invariance. Replacing the marginal by the rational weights changes this probability by at most the total variation error. Fewer than $`h`$ offsets per block can cross a join. Taking $`H`$ large and then the weight error small approximates all the specified cylinder probabilities simultaneously. The subsequential limit set of the empirical probabilities is closed in the compact metrizable space of probability measures, so it contains every invariant law. Conversely, for each continuous $`f`$,

$$
\left|\int(f\circ T-f)\,d\eta_{b,N}(x)\right|
 \le 2\|f\|_\infty/N.
$$

Every subsequential limit is therefore invariant. Dirac measures on two different constant streams give subsequences along which the frequency of any selected digit tends to one and to zero, respectively.

<a id="section-6-3"></a>

### 6.3 Two spatial scales

We now estimate the mass near separated centers. This step plays the role of a measure-decay estimate in metric Diophantine approximation [[8](#bib-pv), [4](#bib-dfsu)]. It uses the exact number of free digits between two levels, including levels in the middle of a stage.

<a id="lem-orbitpacking"></a>

**Lemma 6.1.**

For every $`\varepsilon>0`$ there is $`c_\varepsilon>0`$ such that for all sufficiently large $`Q=2^u`$, all $`1/(4Q^2)\le r\le2`$, and every set $`Z\subset\mathbb R`$ of mutually $`r`$-separated points,

$$
\lambda\!\left(\bigcup_{z\in Z}[z-\delta,z+\delta]\right)
 \le \exp\!\big(-c_\varepsilon u^{3/4}\big),
 \qquad \delta=4rQ^{-\varepsilon}.
$$

*Proof.*

Take $`u`$ large enough that $`\delta\le r`$ and $`\delta<1`$. Let $`c`$ and $`f`$ be the first levels with cell widths $`w_c\le r`$ and $`w_f\le\delta`$; the root is permitted as $`c`$. Write $`M_c,M_f`$ for their respective cell counts. Let $`J`$ be the stage containing the step which produced level $`f`$. Before this step the cell width still exceeded $`\delta`$. All stages $`j<J`$ have already completed at least $`j^3`$ digit steps, each shrinking the width by at least two. Since $`\delta\ge Q^{-(2+\varepsilon)}`$,

$$
(\log 2)\sum_{j<J}j^3\le \log(1/\delta)
 \le (2+\varepsilon)\log Q,\qquad
 J\ll_\varepsilon (u+1)^{1/4}.
$$

Each step up through level $`f`$ changes the width by a factor at most $`2(J+2)`$. Hence $`r\le 2(J+2)w_c`$ and $`\delta\le 2(J+2)w_f`$. The former inequality also holds if $`c`$ is the root, since $`r\le2`$.

Divide the steps from $`c`$ to $`f`$ into their intersections with the successive stages. If there are $`s_j`$ consecutive digit steps from stage $`j`$, starting after its first $`a_j`$ digits, the number of free digits in this portion is

$$
\left\lfloor(a_j+s_j)/j\right\rfloor-
 \left\lfloor a_j/j\right\rfloor\ge s_j/j-1.
$$

Their contribution to $`\log(M_f/M_c)`$ is the exact count times $`\log b_j`$. The total logarithmic contraction from the digit steps is $`\sum_j s_j\log b_j`$; the base switches add at most $`J\log(2(J+2))`$ to this contraction. It follows that

$$
\log(M_f/M_c)
 \ge J^{-1}\log(w_c/w_f)-O\big(J\log(J+2)\big).
$$

The constant in the $`O`$-term is absolute. The cutoff widths satisfy

$$
\log(w_c/w_f)
 \ge \log(r/\delta)-\log(2(J+2))
 = \varepsilon\log Q-\log(8(J+2)).
$$

The last two displays and the bound on $`J`$ give $`\log(M_f/M_c)\gg_\varepsilon u^{3/4}`$ for all sufficiently large $`u`$.

A coarse cell expanded by $`\delta`$ on each side has length at most $`3r`$, so at most four different centers can have a $`\delta`$-neighborhood meeting it. Each such neighborhood intersects at most $`2+2\delta/w_f\ll J+2`$ fine grid cells, up to null endpoints. Summing over the $`M_c`$ coarse cells therefore bounds the required mass by $`O((J+2)M_c/M_f)`$. The polynomial factor is absorbed by decreasing $`c_\varepsilon`$.

□

<a id="section-6-4"></a>

### 6.4 Grouping rational centers

*Proof of Theorem [1.2](#thm-barrier).*

Fix finite prime sets $`P,D`$ and $`\varepsilon>0`$. A failure of the required strict inequality at $`Q\le q<2Q`$ puts $`x\in[0,1]`$ within $`s_P(|p|)s_D(q)q^{-2-\varepsilon}`$ of $`p/q`$. For $`p\ne0`$ this radius is at most $`(|p|/q)q^{-\varepsilon}`$. For large $`Q`$, the triangle inequality gives $`|p|/q\le1+(|p|/q)q^{-\varepsilon}\le 1+|p|/(2q)`$, so $`|p|\le 2q<4Q`$. Group the rational centers by the values

$$
d=s_P(|p|),\qquad e=s_D(q).
$$

There are $`O_{P,D}((1+u)^{|P|+|D|})`$ groups since each exponent of a prime in an integer of size at most $`4Q`$ is at most $`u+2`$. For two distinct rational values in the same group the nonzero cross difference $`pq'-p'q`$ is divisible by $`de`$, since each product in this difference is divisible by $`de`$. This also covers $`P\cap D\ne\varnothing`$ and arbitrary non-reduced presentations. The distinct centers are separated by at least $`r=de/(4Q^2)`$, with $`1/(4Q^2)\le r\le2`$. All bad intervals for the group have radius at most $`de Q^{-2-\varepsilon}=4rQ^{-\varepsilon}`$.

Lemma [6.1](#lem-orbitpacking) bounds the mass of the bad set in the shell by

$$
O_{P,D}\!\left((1+u)^{|P|+|D|}
             \exp(-c_\varepsilon u^{3/4})\right).
$$

Summing over $`u`$ and applying the first Borel–Cantelli lemma gives the bound beyond a threshold for $`\lambda`$-almost every $`x`$. Intersect the full-measure sets over the countably many pairs $`(P,D)`$ and over $`\varepsilon=1/n`$, $`n\ge1`$. Monotonicity in $`\varepsilon`$ gives all positive real exponents. On this same set the preceding digit argument works in every base after the null set of grid endpoints is removed. Finally, remove the prescribed countable set, the real algebraic numbers, and the endpoints 0 and 1. Their union has zero mass. Each remaining point has the properties asserted in Theorem [1.2](#thm-barrier).

□

<a id="paper-formal-verification-and-contributions"></a>

## Formal verification and contributions

The companion development proves the main theorems using Mathlib’s `Real.pi`, its digit function `Real.digits`, and weak convergence of probability measures. The arithmetic inequality is written in expanded form in `lean/Main.lean`. The joint existence theorem is in `lean/OrbitJoint.lean`. The repository fixes the source revisions and supplies transitive axiom reports and a kernel replay procedure. The weighted interpolation library of [[7](#bib-openai)] and its fixed-base extensions in [[10](#bib-yu)] retain their original provenance.

Yin-Kai Yu directed this investigation as a follow-up to [[10](#bib-yu)]. OpenAI Codex agents developed the arguments, wrote the additional Lean proofs, and drafted the manuscript. The formal checks concern the declared Lean statements. The exposition and literature comparisons are open to independent review.

<a id="paper-references"></a>

## References

<a id="bib-brs"></a>

**[1]** Verónica Becher, Jan Reimann, and Theodore A. Slaman. Irrationality exponent, Hausdorff dimension and effectivization, 2017. [arXiv:1601.00153v2](https://arxiv.org/abs/1601.00153).

<a id="bib-bkk"></a>

**[2]** Yann Bugeaud, Hajime Kaneko, and Dong Han Kim. On the irrationality exponent of real numbers with low complexity expansion, 2025. [arXiv:2510.17177](https://arxiv.org/abs/2510.17177).

<a id="bib-bk"></a>

**[3]** Yann Bugeaud and Dong Han Kim. On the $`b`$-ary expansions of $`\log(1+1/a)`$ and $`e`$. *Ann. Sc. Norm. Super. Pisa Cl. Sci. (5)*, 17:931–947, 2017. [Publisher’s edition](https://journals.sns.it/index.php/annaliscienze/article/view/519).

<a id="bib-dfsu"></a>

**[4]** Tushar Das, Lior Fishman, David Simmons, and Mariusz Urbański. Extremality and dynamically defined measures, part I: Diophantine properties of quasi-decaying measures, 2015. [arXiv:1504.04778](https://arxiv.org/abs/1504.04778).

<a id="bib-nicholson"></a>

**[5]** Jeremy Nicholson and Narad Rampersad. Initial non-repetitive complexity of infinite words, 2016. [arXiv:1507.08206v3](https://arxiv.org/abs/1507.08206).

<a id="bib-olsen"></a>

**[6]** Lars Olsen. Extremely non-normal numbers. *Math. Proc. Cambridge Philos. Soc.*, 137:43–53, 2004. [doi:10.1017/S0305004104007601](https://doi.org/10.1017/S0305004104007601).

<a id="bib-openai"></a>

**[7]** OpenAI. The irrationality exponent of $`\pi`$ is 2, 2026. [Preprint and Lean development](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026), September 24.

<a id="bib-pv"></a>

**[8]** Andrew Pollington and Sanju Velani. Metric Diophantine approximation and ‘absolutely friendly’ measures, 2004. [arXiv:math/0401149](https://arxiv.org/abs/math/0401149).

<a id="bib-ridout"></a>

**[9]** D. Ridout. The $`p`$-adic generalization of the Thue–Siegel–Roth theorem. *Mathematika*, 5:40–48, 1958. [doi:10.1112/S0025579300001339](https://doi.org/10.1112/S0025579300001339).

<a id="bib-yu"></a>

**[10]** Yin-Kai Yu. The base-$`b`$ irrationality exponent of $`\pi`$ is one, 2026. Version 1.2.1. [doi:10.5281/zenodo.24798489](https://doi.org/10.5281/zenodo.24798489).
