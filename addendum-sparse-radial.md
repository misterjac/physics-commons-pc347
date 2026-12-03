# A static smooth potential with singular-continuous ballistic plane flux

This addendum concerns the spectral obstruction in §5 of the existing proof. It gives a counterexample to removing that qualification. Work in units $\hbar=2m=1$. Take the magnetic vector potential zero. A bounded, real, smooth radial electric potential $V(|x|)$ on $\mathbb R^3$ and a normalized s-wave state $\Psi$ can be chosen so that

1. the spectral measure of $\Psi$ for $H=-\Delta+V$ is purely singular continuous and is supported in a compact interval of strictly positive energy;
2. the distribution of $Z/t$ has an ordinary limit as $t\to+\infty$. Conditional on energy $E$ drawn from that spectral measure, its limiting law is uniform on $[-2\sqrt E,2\sqrt E]$.

Consequently there is a strictly positive limiting outward net flux through $Z=L$ in a finite positive flight-time window $[aL,bL]$. Every normalized, exactly time-covariant arrival observable on real absolute time with a possible outcome at infinity assigns zero probability to this window on $\Psi$. The argument uses a radial motion estimate in **bounded test functions of position divided by time**. No implication from singular spectral type to a transport exponent is assumed.

## A weak distant scatterer: comparison uniform in the core and in time

On the Dirichlet half-line let $h=-\partial_r^2+v_0$ with a nonnegative, bounded compactly supported core. Put $\widetilde h=h+a v(r-R)$ for a real nonnegative $v\in C_c^\infty((0,\ell))$, with the new bump beyond the core. Fix a compact momentum band $K=[k_-,k_+]\subset(0,\infty)$ and a real smooth energy filter $\chi$ supported in $[k_-^2,k_+^2]$. Suppose $f$ is compactly supported before $R$. For $|a|\le a_0$,
$$
 \sup_{t\in\mathbb R}\|e^{-it\widetilde h}\chi(\widetilde h)f
                      -e^{-ith}\chi(h)f\|_2
       \le C |a|\,\|\chi\|_\infty\|f\|_2 .                               \tag{1}
$$
The constant depends only on the band, the bump, its width, and $a_0$. We will only need positive $a$.

Here are the details that ensure independence of the size and phase shifts of the inner core. For $k>0$ let $\phi(k,r)$ be the real regular solution with $\phi(k,0)=0$, $\partial_r\phi(k,0)=k$. On the outer free interval write
$$
 \phi(k,r)=A(k)\sin(kr+\delta(k)),\qquad A(k)>0.
$$
The generalized Fourier transform on positive energies has real kernel $u(k,r)=\sqrt{2/\pi}\,\phi(k,r)/A(k)$ and measure $dk$. In particular the inverse synthesis and analysis have operator norm at most one. For a finite core these are the usual half-line scattering solutions with asymptotic sine amplitude one, differing from the incoming or outgoing transform only by a unit-modulus phase. Nonnegative cores have no negative bound states. The proof uses only a positive band. [Half-line scattering transforms, Inoue](https://www.sciencedirect.com/science/article/pii/S0022123620301737)

The normalization can also be checked from the resolvent. Let $j_+(k,r)$ equal $e^{ikr}$ beyond the core and solve the same equation backwards. The Wronskian $W(\phi,j_+)=-kA e^{-i\delta}$ is nonzero for $k>0$. The outgoing Green function is $-\phi(r_<)j_+(r_>)/W(\phi,j_+)$. The identity $\operatorname{Im}(e^{i\delta}j_+)=\phi/A$ holds outside by the sine expression and everywhere by uniqueness for the real equation. Stone's formula, with $dE=2k\,dk$, therefore gives the positive-band spectral kernel $2\phi(k,r)\phi(k,s)/(\pi A(k)^2)\,dk$. Compactly supported core and test functions give continuous boundary values on the fixed positive band.

The vector $(\phi,\partial_r\phi/k)$ rotates freely between bumps. In the interaction frame of this orthogonal rotation, the first-order system inside the added bump has coefficient with norm $|a v(r-R)|/k$. Its transfer matrix, even for an incomplete passage through the bump, therefore satisfies $\|M-I\|\le e^{|a|\|v\|_1/k_-}-1$. The inverse obeys the corresponding norm bound. Apply this to the particular free vector of length $A(k)$ incident from the core. Uniformly on the band,
$$
 h_0(k):=A(k)/\widetilde A(k)=1+O(|a|),\qquad
 |e^{i\widetilde\delta(k)}-e^{i\delta(k)}|=O(|a|).
$$
Indeed the old and new free coefficient vectors differ by $O(|a|)A$, and normalizing vectors of these comparable lengths gives the phase bound. No lower bound uniform in the core for $A$ itself is required. On the bump interval the partial transfer estimate also gives $|h_0\widetilde u-u|\le C|a|$.

For $r<R$, the regular solutions agree identically and $\widetilde u=h_0u$. As $f$ is supported in this region, $\widetilde{\mathcal F}f(k)=h_0(k)\mathcal F f(k)$ for every $k\in K$. Set $c_t(k)=e^{-itk^2}\chi(k^2)\mathcal F f(k)$. On $r<R$ the difference in (1) is the old inverse transform applied to $(h_0^2-1)c_t$, restricted to that spatial interval. Its norm is $O(|a|)\|c_t\|_2$. On $r>R+\ell$ decompose each sine into its two plane waves. Their Fourier amplitudes differ by factors $h_0e^{\pm i\widetilde\delta}-e^{\pm i\delta}$ multiplying $c_t$, each of uniform size $O(|a|)$. Full-line Plancherel bounds their norms on that half-line by $O(|a|)\|c_t\|_2$. On the remaining interval of length $\ell$ the pointwise difference is at most $C|a|\sqrt{|K|}\|c_t\|_2$ by the partial transfer bound. These three estimates prove (1).

## Choosing the radii, with control of all large times

Choose $0\ne f\in C_c^\infty(0,1)$, a positive band $K$, and a real $\chi\in C_c^\infty((0,\infty))$ supported in its squared-energy band such that $\chi(h_{\rm free})f\ne0$. Let $0\ne v\in C_c^\infty((0,1))$ be nonnegative and take $a_n=\varepsilon/\sqrt n$. The supports of the radial bumps will be disjoint. Choose $\varepsilon>0$ so small that every nonnegative potential of sup norm at most $\varepsilon\|v\|_\infty$ still has $\|\chi(h)f\|\ge\|\chi(h_{\rm free})f\|/2$. This follows by the Fourier representation of $\chi$ and Duhamel, with a bound proportional to $\|V\|_\infty\int |s\widehat\chi(s)|ds$.

Write $h_n$ for the half-line operator with the first $n$ bumps. For a fixed finite core $h_n$, let $u_n(t)=e^{-ith_n}\chi(h_n)f$. For every continuous $G$ on the compactification $[0,\infty]$,
$$
 \langle u_n(t),G(r/t)u_n(t)\rangle
  \longrightarrow \langle f, |\chi|^2(h_n)G(2\sqrt{h_n}) f\rangle .       \tag{2}
$$
For example, the positive-energy half-line wave operator is complete for a compact core. Its outgoing comparison state propagates freely in the odd full-line extension. The distribution of $|r|/t$ under free propagation tends to that of $2|k|$, as follows from Fourier transformation or the strong limit of the characteristic functions of Heisenberg position divided by time. The wave-operator intertwining identifies the limiting energy law with that on the right of (2). Equivalently the outgoing part of the outer sine kernel has precisely the $2k$ group velocity. All functions of energy on the right may be extended by zero off the band after multiplying by $|\chi|^2$.

We also need a finite-time estimate that does **not** add the cumulative sizes of the bump amplitudes. Fix $h_n$ and a finite time $S$. Uniformly for bounded real tails $D$ supported beyond $R$, with $\|D\|_\infty\le\varepsilon\|v\|_\infty$,
$$
 \sup_{|t|\le S}\|e^{-it(h_n+D)}\chi(h_n+D)f-u_n(t)\|\longrightarrow0
                       \quad(R\to\infty).                                \tag{3}
$$
For the unfiltered propagation on any fixed time interval $[-C,C]$, Duhamel bounds the difference by $C\|D\|_\infty\sup_{|s|\le C}\|1_{r\ge R}e^{-ish_n}f\|$, which goes to zero by compactness of the continuous orbit segment in norm. To include the filter, write the filtered evolution as a Fourier integral of unfiltered evolutions at times $t-s$. Truncate the integrable $\widehat\chi$ tail, then apply the finite-interval estimate.

Choose a countable dense subset $G_j$ of the unit ball of continuous functions on $[0,\infty]$. Begin with a radius $R_1>2$. Given the first $n$ radii, choose $T_n>T_{n-1}+1$ (with $T_0=0$) so large that (2) for $h_n$ has error at most $1/n$ for every $t\ge T_n$ and each $j\le n$. Now choose $R_{n+1}$ so large that (3) at $S=T_n$ has error below $1/n$ for **any** admissible tail supported beyond $R_{n+1}$, and $R_{n+1}\ge(n+2) R_n$. Define $h_\infty=-\partial_r^2+\sum_{n\ge1}a_n v(r-R_n)$ with the Dirichlet condition at zero. The tail after $n$ obeys the uniform hypothesis of (3). Also $h_n\to h_\infty$ in norm resolvent sense because its sup-norm tail tends to zero.

Here the ordinary limit can be checked at an arbitrary large real time. If $T_{n-1}\le t\le T_n$, (3) first compares $u_\infty(t)$ to $u_n(t)$ with norm error at most $1/n$. Inequality (1) then compares $u_n(t)$ to $u_{n-1}(t)$ with norm error $O(a_n)$, independently of $t$. The latter finite-core evolution is already in its asymptotic regime (2) for every fixed $G_j$ once $n-1\ge j$. Its limiting value converges to $\langle f,(|\chi|^2G(2\sqrt{\cdot}))(h_\infty)f\rangle$ by continuous functional calculus. Expectation errors are bounded by the norm errors times $2\|\chi\|_\infty\|f\|$ for unit-norm tests. Density of the tests proves (2) for $h_\infty$ **along all times**, on the state $\chi(h_\infty)f$. The indices in this step use one uniform-in-time, single-bump estimate. A comparison only on preassigned finite intervals would leave uncontrolled gaps between the scattering times.

## Spectral type, full-space embedding, and an explicit flight-time window

Theorem 1.6(2) of Kiselev, Last and Simon gives purely singular-continuous positive spectrum for a half-line Pearson potential, for any boundary condition at zero, if $a_n\to0$, $\sum_n a_n^2=\infty$ and $R_{n+1}/R_n\to\infty$ with a nonzero common compact bump of the stipulated class. Our smooth nonnegative bump and inductive locations satisfy those hypotheses. The test packet has strictly positive norm by the choice of $\varepsilon$. Thus its energy law after normalization is a singular-continuous probability. [Kiselev, Last and Simon, Theorem 1.6 and definition (1.11)](https://sites.math.duke.edu/~kiselev/kls.pdf)

The filtered preparation is spatially localized about the source as well. Put $m(s)=\chi(s^2)$, an even smooth compactly supported function. In the cosine representation of $\chi(h_\infty)=m(\sqrt{h_\infty})$, the wave $\cos(u\sqrt{h_\infty})f$ is supported in $r\le 1+|u|$. Indeed the wave equation has speed one: for $u\ge0$ the moving exterior energy $\frac12\int_{1+u}^\infty(|w_u|^2+|w_r|^2+V|w|^2)dr$ has initial value zero and boundary derivative $-\frac12(|w_u+w_r|^2+V|w|^2)\le0$. Time symmetry gives negative $u$. Since the cosine operators have norm at most one, the tail norm of the preparation beyond $R>1$ is bounded by $\|f\|(2\pi)^{-1}\int_{|u|\ge R-1}|\widehat m(u)|du$. It decays faster than any power of $R$.

In $L^2(\mathbb R^3)$ take $H=-\Delta+V(|x|)$ with the same $V$. The potential vanishes near the origin and is a locally finite sum of smooth shells; it is bounded with bounded derivatives of each order. The usual $H^2$ realization is self-adjoint. The s-wave isometry is $u(r)\mapsto u(|x|)/(\sqrt{4\pi}|x|)$. Its radial reducing Hamiltonian is exactly the Dirichlet operator $h_\infty$. In this sector the angular distribution of position is uniform and independent of radius at every time. For a bounded continuous compactified-axis test $F$, apply (2) to $G(s)=\frac12\int_{-1}^1 F(sv)dv$, extending continuously to $s=+\infty$ by dominated convergence. This gives the claimed limiting law of $Z/t$ for the normalized s-wave $\Psi$. In particular the axial law has no atoms.

For concreteness set $a=1/k_-$, $b=2/k_-$. At times $aL,bL$ the two thresholds for $Z/t$ are $k_-$ and $k_-/2$. If $\mu_\Psi$ denotes the normalized energy law, the actual demand on that window is
$$
 \lim_{L\to\infty}\left[\Pr_{bL}(Z>L)-\Pr_{aL}(Z>L)\right]
      =\int \frac{k_-}{8\sqrt E}\,d\mu_\Psi(E)
      \ \ge\ \frac{k_-}{8 k_+}>0.                                      \tag{4}
$$
The two-time occupation difference is the integrated outward plane flux by continuity. The energy-filtered state is in the domain of every Hamiltonian power, and the smooth bounded potential gives the regularity needed for its usual current; the occupation form already suffices for (4).

By the covariance argument in §5, every bounded finite-time effect of a static covariant POVM annihilates this singular spectral subspace. This conclusion applies at every $L$ even to different detectors for different plane locations. Its prediction for the window in (4) is therefore zero. The dynamics and potential here are static from the outset; gauge transport cannot change this disagreement. The counterexample uses an inductively specified sequence of shell locations. It provides an existence result with an ordinary ballistic probability law and does not require numerical resolution of the large distances.

If the far-field requirement is confined to the ranges of ordinary or modified wave operators with an absolutely continuous reference, those channels already satisfy the spectral qualification of the original construction. The obstruction above applies when the requirement includes every state with an existing ballistic flux law.

## A localized source with only positive outgoing axial velocities

One can make the limiting plane flux equal to **one** in a finite scaled window. The construction is again static and bounded on all of $\mathbb R^3$. It uses a different, one-sided longitudinal potential. Here are the changes to the preceding proof.

Choose $B_0>k_+^2$ and a smooth step $w(z)$ equal to $B_0$ for $z\le-1$, equal to zero for $z\ge0$, with $0\le w\le B_0$. On $L^2(\mathbb R)$ set
$$
 h_n=-\partial_z^2+w(z)+\sum_{j=1}^n a_j v(z-R_j).
$$
Use a smooth filter supported in the interior of $[k_-^2,k_+^2]\subset(0,B_0)$. For a finite core the solution $\phi(k,z)$ selected at the left endpoint is real and equal to $\exp(\sqrt{B_0-k^2}\,(z+1))$ on $z\le-1$. Continue it to the right by the equation. Beyond the last bump it has the form $A(k)\sin(kz+\delta(k))$ with $A(k)>0$. There is only one propagating channel on this energy band. Indeed the full-line outgoing Green function uses this exponentially decaying left solution and the same outgoing right solution $j_+$ as above. Their Wronskian is again $-kA e^{-i\delta}$, so Stone's formula gives **the same** spectral kernel $2\phi(k,z)\phi(k,z')/(\pi A(k)^2)\,dk$ on the band. The left-decaying solution at a nonreal energy is obtained using the root with positive real decay exponent, giving the stated boundary value on this compact band. The formulas and derivatives in $k$ are regular for each fixed finite core. A compactly supported smooth $f$ in $(0,1)$ and a filter with $\chi(h_0)f\ne0$ exist by this kernel: fix an interior $k$ and choose $f$ having a nonzero inner product with the nontrivial solution there. Continuity then gives a nonzero norm on a neighboring band. Choose small $\varepsilon$ as before.

Adding a single bump preserves the left regular solution up to the new site. Consequently the part of (1) previously proved by inverse synthesis applies now on the **whole** interval $(-\infty,R)$. Its bounded norm follows from this positive-band spectral transform, irrespective of other energies or a left discrete spectrum. The addition estimates on the new bump and on its right exterior are unchanged.

For each fixed truncated operator the limiting law is that of $+2k$ for the **signed** coordinate $z/t$. To check the sign, decompose the right-exterior integral into its $e^{ikz}$ and $e^{-ikz}$ packets. They are full-line free solutions with momenta respectively in $K$ and $-K$. On the right exterior the latter has norm tending to zero, while the former has asymptotically its full norm and the velocity distribution $2k$ weighted by $|\chi(k^2)\mathcal F f(k)|^2dk$. The sine normalization gives a Fourier prefactor of modulus $1/\sqrt{2\pi}$ for each plane wave. On the bounded core interval the oscillatory integral tends uniformly to zero by integration by parts in $k$, since the phase derivative of $-tk^2$ is bounded below in magnitude by $2tk_-$. On $z\le-1$, the solution and its first $k$ derivative are bounded on the band by a constant times $(1+|z|)e^{-c|z|}$ for some $c>0$. The same integration by parts gives vanishing $L^2$ mass on the entire left half-line. The constants for these finite-core scattering statements may depend on $n$. The comparison (1) itself has constants uniform in $n$.

Apply the same recursive choice of $T_n,R_{n+1}$ now to tests of the signed $z/t$ on $[-\infty,+\infty]$. The tail estimate (3) was a Hilbert-space argument with spatial projections and also applies on the full line. The conclusion is an ordinary limiting law $2\sqrt E$ on the normalized, filtered state for $h_\infty$.

For clarity, the spectral assertion on this new full line requires a separate step. Impose a Dirichlet cut at $z=0$, writing $h_D$ for the direct sum on the two halves. On the left the essential spectrum is $[B_0,\infty)$: the potential differs from the constant $B_0$ only on a compact interval and this perturbation is relatively compact by the local compact Sobolev embedding. Therefore the left half has no absolutely continuous spectrum on the chosen band. The right half has purely singular-continuous spectrum there by the Pearson theorem already cited. The difference of bounded resolvents $(h_\infty+1)^{-1}-(h_D+1)^{-1}$ has rank at most one. For each right-hand side this difference solves the homogeneous equation on each half-line with the same boundary value at the cut. The square-integrable homogeneous solution on each half is uniquely fixed by that boundary value because $-1$ lies strictly below both nonnegative Dirichlet operators. Thus the range is spanned by the single glued solution with common boundary value one. By the Kato–Rosenblum theorem for bounded self-adjoint operators with trace-class difference, the absolutely continuous parts of the two resolvents are unitarily equivalent. The map $E\mapsto(1+E)^{-1}$ is a smooth bijection with smooth inverse locally on the chosen band, so $h_\infty$ also has no absolutely continuous spectrum there. An eigenvector at any positive energy would restrict on the right to a nonzero square-integrable solution. A real such solution supplies its own self-adjoint boundary condition at $0$, contradicting the absence of positive eigenvalues for **every** right-half-line boundary condition in Kiselev–Last–Simon. A complex solution yields a nonzero real or imaginary solution. Vanishing identically on the right is impossible by ordinary differential equation uniqueness across the cut. This proves pure singular continuity on the occupied band for the actual uncut problem. [Absolutely continuous parts under coupling at an interface](https://link.springer.com/article/10.1007/s00020-024-02767-6) · [Pearson theorem for every boundary condition](https://sites.math.duke.edu/~kiselev/kls.pdf)

Finally, use the three-dimensional potential
$$
 V_3(x,y,z)=w(z)+\sum_{j\ge1}a_j v(z-R_j)-2\operatorname{sech}^2 x-2\operatorname{sech}^2 y .
$$
The transverse operator $-\partial_x^2-\partial_y^2-2\operatorname{sech}^2x-2\operatorname{sech}^2y$ has the normalized eigenvector $\operatorname{sech}x\operatorname{sech}y/2$ of energy $-2$, as direct differentiation shows. Its tensor product with the longitudinal filtered packet evolves within a reducing channel. The energy law is translated by $-2$ and retains its singular-continuous type. The axial velocity law is supported on $[2k_-,2k_+]$ with total mass one. Choosing $a=1/(3k_+)$ and $b=1/k_-$ gives
$$
      \lim_{L\to\infty}[\Pr_{bL}(Z>L)-\Pr_{aL}(Z>L)]=1 .                \tag{5}
$$
This variant removes the angular averaging and the backwards-moving fraction of the spherical example. The covariance obstruction still gives zero on every finite window.
