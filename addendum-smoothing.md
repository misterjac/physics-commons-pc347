# A uniform single-barrier estimate by local smoothing

This gives a second proof of the estimate used to pass from the finite-core evolutions to the ordinary time limit in the [sparse radial construction](addendum-sparse-radial.md). It works for every input vector. Its constant can depend on derivatives of the chosen energy filter.

On the Dirichlet half-line let $h_0=-\partial_r^2+v_0$, where $v_0$ is real, bounded and compactly supported to the left of $R$. Write $v_R=v(r-R)$ with $0\le v\in C_c^\infty((0,\ell))$, and let $h_1=h_0+a v_R$, $|a|\le a_0$. For a fixed $\chi\in C_c^\infty((0,\infty))$,
$$
 \sup_{t\in\mathbb R}
 \big\|e^{-ith_1}\chi(h_1)-e^{-ith_0}\chi(h_0)\big\|_{\rm op}
 \le C_{\chi,v,\ell,a_0}\,|a|.
 \tag{1}
$$
The estimate is independent of the location $R$ and of the core $v_0$.

## Local smoothing on the added barrier

Let $\eta$ be a fixed smooth energy cutoff supported on $[k_-^2,k_+^2]$ with $0<k_-<k_+$. Use generalized Dirichlet eigenfunctions $u_j(k,r)$ normalized to $dk$ for $h_j$. Beyond the last bump they are plane waves with incoming and outgoing coefficients of absolute value $1/\sqrt{2\pi}$, up to a common unit phase. This follows from the Jost representation, unitarity of the scalar scattering coefficient, and the normalization of the generalized Fourier transform. For $h_0$ this gives uniform bounds on $u_0$ and $\partial_ru_0$ throughout the new barrier. For $h_1$ it gives these bounds at $R+\ell$. Integrating the first-order form of $-u_1''+av_R u_1=k^2u_1$ backwards a distance at most $\ell$ bounds $|u_1|+|\partial_ru_1|$ throughout that barrier by a constant determined by $k_-,k_+,a_0,v,\ell$. Thus $|u_j(k,r)|\le C_0$ for both $j$, throughout the prescribed band and the support of $v_R$. This argument uses no bound on a scattering phase derivative. [Weder, Gln. (3.15)–(3.16) and Theorem 6.3](https://arxiv.org/html/1505.01879)

For any $w\in L^2$, let $\widehat w_j$ be its generalized positive-energy transform, which satisfies $\|\widehat w_j\|_2\le\|w\|_2$. Negative-energy eigenvectors, if present, do not contribute after applying $\eta$. By time Plancherel with $E=k^2$ followed by spatial integration,
$$
 \begin{aligned}
 \int_{\mathbb R}\!\|\sqrt{v_R}\,e^{-ish_j}\eta(h_j)w\|_2^2\,ds
 &=2\pi\int_0^\infty v_R(r)\left(\int_{k_-}^{k_+}
 \frac{|u_j(k,r)\eta(k^2)\widehat w_j(k)|^2}{2k}\,dk\right)dr\\
 &\le \frac{\pi}{k_-}\|v\|_1 C_0^2\|\eta\|_\infty^2\,\|w\|_2^2.
 \end{aligned}
 \tag{2}
$$
Compact support in momentum makes the local spectral synthesis well-defined. The same calculation extends by boundedness from a dense set.

## Comparison at all times

Write $U_j(t)=e^{-ith_j}$. Take a real $G\in C_c^\infty((0,\infty))$ with $G=1$ on the support of $\chi$. Duhamel's identity sandwiches the difference of the two groups as
$$
 G(h_1)[U_1(t)-U_0(t)]\chi(h_0)=
 -ia\int_0^t G(h_1)U_1(t-s)v_R U_0(s)\chi(h_0)\,ds .
 \tag{3}
$$
Pair (3) with two unit vectors. Insert $v_R=\sqrt{v_R}\sqrt{v_R}$ and use Cauchy–Schwarz in $s$. Both factors are bounded by (2), one with $G$ at time $s-t$ and one with $\chi$ at time $s$. The bounds hold on any subinterval of the full time axis. Hence the norm of (3) is at most $C|a|$ uniformly for positive and negative $t$.

For any $F\in C_c^\infty(\mathbb R)$, Fourier synthesis of $F(h_j)$ and the elementary Duhamel estimate $\|U_1(s)-U_0(s)\|\le |as|\|v\|_\infty$ give
$$
 \|F(h_1)-F(h_0)\|
 \le \frac{|a|\|v\|_\infty}{2\pi}\int_{\mathbb R}|s\widehat F(s)|\,ds .
 \tag{4}
$$
Start from the left side of (1). Subtracting the bounded operator in (3) leaves
$$
 U_1(t)[\chi(h_1)-\chi(h_0)]
 +(I-G(h_1))[U_1(t)-U_0(t)]\chi(h_0).
$$
The first term is bounded by (4). In the second term commute $G(h_1)$ through $U_1$, and use $G(h_0)\chi(h_0)=\chi(h_0)$ and commutation of $G(h_0)$ with $U_0$. The norms of the two resulting terms are bounded in total by $2\|G(h_1)-G(h_0)\|\,\|\chi\|_\infty$, again $O(|a|)$ by (4). This proves (1).
