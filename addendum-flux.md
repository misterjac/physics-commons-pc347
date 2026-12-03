# Fine time resolution in the scattering far field

The weak flight-time law tests the signed current against a fixed continuous function of $t/L$. A stronger request is agreement in total variation on a compact interval of positive $t/L$. The latter fails for a **fixed normalized scattering packet** in a bounded smooth electrostatic field with absolutely continuous occupied energies. A free packet also obstructs agreement with the first nonzero current at a diffraction minimum, even when both its incoming and outgoing motions are free. We use $m=\hbar=1$ and denote the scalar potential energy by $V$. Both arguments concern the mechanical current, hence also apply in all gauges of the indicated fields.

## A smooth interface whose transmitted current has finite negative mass

Choose a smooth cutoff $\chi$ equal to zero on $(-\infty,-1]$ and one on $[0,\infty)$. Put $V(z)=\epsilon\chi(z)\cos z$, $A=0$, with a fixed sufficiently small $\epsilon>0$. This static interface connects a free region to a periodic medium. There is a compact scaled-time interval $I\subset(0,\infty)$, a real sequence of plane positions $L_n\to\infty$, and a fixed packet incident from the free region such that its integrated plane flux satisfies
$$
 \lim_{n\to\infty}\int_I[-L_n j(L_n,L_n y)]_+\,dy>0.                 \tag{1}
$$
In particular no positive probability measure can approximate the signed time flux in total variation on those windows. The example uses a periodic **outgoing** channel. At the end we give a different obstruction appropriate to a free outgoing channel.

### Two distinct forward modes arriving at the same scaled time

In the region $z\ge0$, let $E(k)$ be the lowest energy of $(-i\partial_z+k)^2/2+\epsilon\cos z$ on the periodic cell of length $2\pi$, $0\le k\le1/2$. Choose local smooth, cell-normalized eigenfunctions $u_k$ and write $w_k(z)=e^{ikz}u_k(z)$ and $d_k=(\partial_z+ik)u_k$. The lowest eigenvalue is simple for $0<k<1/2$: the real second-order equation has determinant-one monodromy and the two multipliers $e^{\pm 2\pi i k}$ are distinct. At $k=0$ the free ground level is isolated and simple. At $1/2$ the free lowest doublet of energy $1/8$ has first-order perturbation matrix with zero diagonal and both off-diagonal entries $\epsilon/2$. Its two levels are $1/8\pm\epsilon/2+O(\epsilon^2)$, by the spectral gap to the other Fourier modes and the bounded perturbation (equivalently, a two-dimensional Schur complement). For small fixed $\epsilon$ the lowest eigenvalue is therefore simple there as well. The compact-resolvent fiber is analytic in $k$, so its simple lowest eigenvalue is analytic locally across the interval. Conjugation and reciprocal-lattice periodicity give $E'(0)=E'(1/2)=0$.

The current $J_k=\operatorname{Im}\overline{w_k}w_k'$ is independent of $z$ by the scalar Schrödinger equation. It cannot vanish for an interior $k$, since the conjugate Bloch solution has the other multiplier and their Wronskian is nonzero. Differentiating the fiber eigenvalue gives $E'(k)=2\pi J_k$ with the stated cell normalization. This derivative is positive in the interior: its sign is constant there and $E(1/2)>E(0)$ for small $\epsilon$. In particular none of the $w_k$ vanish on the real axis.

There are two distinct $k_1,k_2$ with the same positive velocity $v_*=E'(k_1)=E'(k_2)$, both with $E''(k_i)\ne0$ and positive energies. For a concrete existence argument take small $\epsilon$ so the band and its first derivative near $k\in[1/8,1/3]$ are uniformly close to $k^2/2$ and $k$. This follows by perturbing the uniformly isolated free fiber eigenvalue there. Choose a regular value of $E'$ between $1/6$ and $1/4$. The intermediate value theorem gives one root between $1/8$ and $1/3$, and a second between $1/3$ and $1/2$. Such regular values exist since $E'$ is nonconstant analytic. Both energies are positive by monotonicity and $E(1/8)>0$. The energies at these roots differ.

At some $z_0\in[0,2\pi)$ the Wronskian $w_1w_2'-w_2w_1'$ is nonzero, where the subscripts denote these two modes. Indeed its derivative is $2(E_1-E_2)w_1w_2$, which never vanishes. At that location the Hermitian form giving the current of a superposition of the two modes has entries
$$
 C_{ij}=\frac{\overline{u_i(z_0)}d_j(z_0)-\overline{d_i(z_0)}u_j(z_0)}{2i}.
$$
Its diagonal entries are strictly positive. Its determinant is $-|u_1d_2-u_2d_1|^2/4<0$, as is seen by pulling the two-dimensional value/derivative current form back to the two coefficient coordinates. Thus $|C_{12}|^2>C_{11}C_{22}$. This strict inequality on the interference amplitude is the source of (1). Ballistic propagation by Bloch group velocities has been established for the periodic Schrödinger equation. [Asch and Knauf](https://arxiv.org/abs/cond-mat/9710169)

### One normalizable incident experiment

Continue each such $w_k$ through the interface by the stationary Schrödinger equation with its value and derivative at zero. On $z\le-1$ it is exactly $a(k)e^{ip(k)z}+b(k)e^{-ip(k)z}$ with $p(k)=\sqrt{2E(k)}>0$. Smooth dependence on the cell eigenfunctions and on the ODE data gives smooth coefficients on the two small momentum intervals used here. Conservation of current implies $p(|a|^2-|b|^2)=J_k>0$, so the incoming coefficient is nonzero. These modes describe incidence from the free left side and transmission to the right-moving Bloch channel.

Take smooth compactly supported amplitudes $F_i$ in disjoint small neighborhoods of the two roots and set
$$
 \psi(z,t)=\sum_{i=1}^2\int F_i(k) w_k(z)e^{-itE(k)}\,dk .
$$
On the periodic half-line the norm is bounded by the norm of the corresponding whole-line Bloch packet. This follows directly by summing cells and applying Fourier-series Parseval to $e^{2\pi i n k}$ at each cell coordinate. On the left use $k\mapsto p(k)$ with derivative bounded away from zero and ordinary Fourier Plancherel. The middle region is bounded. The construction is an $L^2$ solution and can be normalized by a common scalar. The packet belongs to the absolutely continuous energy subspace: the bounded map from amplitudes supported in these intervals to the physical wave function intertwines multiplication by $e^{-itE(k)}$ with the Schrödinger group, and $E'(k)>0$. Equivalently, spectral projectors on all energy-null sets kill the packet. No spectral assertion about other states of this interface is required.

In the remote past it is an ordinary incoming free wave packet. On $z\ge0$ integration by parts in $k$ gives spatial bounds $C_N(1+z+|t|)^{-N}$ for large negative $t$, since $z-tE'(k)>0$ there and the derivatives of the periodic cell factor are uniformly bounded. The reflected wave on $z\le-1$ and the middle region likewise vanish in past norm by nonstationary phase. The missing right-side part of the freely extended incident beam has vanishing past norm. In the future the incident free component on $z\le-1$ vanishes and the transmitted packet propagates into the periodic region. This directly constructs the required scattering channel for the chosen energies. Work on scattering between different periodic backgrounds also exists for finite-gap media. [Boutet de Monvel, Egorova and Teschl](https://arxiv.org/abs/0707.4632)

For the three-dimensional plane experiment take the product with any normalized, freely evolving transverse packet. The Hamiltonian separates, and integrating the normal current over the whole plane gives the one-dimensional $j$ exactly.

### Persistent negative variation on a fixed range of scaled times

Take $L_n=2\pi n+z_0$, $y_*=1/v_*$, and a compact interval $I$ of nonzero length about $y_*$. The two smooth branches $k_i(y)$ solving $E'(k_i)=1/y$ persist on $I$ by $E''(k_i)\ne0$. Shrink $I$ and the amplitude supports so each stationary point is nondegenerate, is interior to the corresponding support and is the only one there. Define
$$
 S_i(y)=k_i(y)-yE(k_i(y)),\qquad
 c_i(y)=F_i(k_i(y))\sqrt{\frac{2\pi}{y|E''(k_i(y))|}}\,
             e^{-i\pi\,\operatorname{sgn}E''(k_i(y))/4}.
$$
Uniform one-dimensional stationary phase at $z=L_n$, $t=L_n y$ gives
$$
 \begin{split}
 L_n^{1/2}\psi(L_n,L_n y)&=\sum_i e^{iL_n S_i(y)}c_i(y) u_{k_i(y)}(z_0)+O(L_n^{-1}),\\
 L_n^{1/2}\partial_z\psi(L_n,L_n y)&=\sum_i e^{iL_n S_i(y)}c_i(y) d_{k_i(y)}(z_0)+O(L_n^{-1}).
 \end{split}
$$
Indeed all dependence of the cell factors on the plane index disappears by periodicity. The smooth compact amplitudes and a uniform lower bound on $y|E''|$ there give uniform remainders. Using the same current form at the running pair $k_i(y)$ yields
$$
 L_n j(L_n,L_n y)=D(y)+2\operatorname{Re}\!\left(A(y)e^{iL_n\Phi(y)}\right)+O(L_n^{-1}),
$$
where $D=C_{11}|c_1|^2+C_{22}|c_2|^2$, $A=\bar c_1 C_{12}c_2$ and $\Phi=S_2-S_1$. Choose the two bump amplitudes so $C_{11}|c_1|^2=C_{22}|c_2|^2>0$ at $y_*$. Then $2|A|>D>0$ there by the negative determinant, and also on a possibly smaller fixed $I$. The amplitudes and the normalized preparation have now been fixed once, for all plane positions.

Since $S_i'(y)=-E(k_i(y))$, the derivative $\Phi'$ is bounded away from zero on $I$. For any continuous function $h(y,\theta)$ periodic in $\theta$, integration of $h(y,L_n\Phi(y))$ tends to integration of its uniform phase average. Approximate $h$ uniformly by sums of $a_m(y)e^{im\theta}$ and use the Riemann–Lebesgue lemma after the nonsingular substitution $s=\Phi(y)$ for $m\ne0$. Apply this to $h=[-D-2\operatorname{Re}(Ae^{i\theta})]_+$. Its phase average is strictly positive on all of $I$. The positive-part operation is 1-Lipschitz, so the uniform remainder above vanishes after integration. This proves (1).

For any positive measure $\mu_n$ of scaled time, take the Borel set $B_n=\{y\in I:j(L_n,L_n y)<0\}$. Then
$$
 \sup_{B\subset I}\left|\mu_n(B)-\int_B L_nj(L_n,L_n y)\,dy\right|
 \ \ge\ \int_I[-L_nj(L_n,L_n y)]_+\,dy .
$$
The lower bound holds for every possible detector. It also excludes vanishing $L^1$ error for density-valued detectors. In contrast, integration against each fixed continuous test function on $I$ averages the oscillatory term to zero and gives the strictly positive weak limit $D(y)\,dy$. The two conclusions concern distinct experimental time resolutions. The time oscillations measured in absolute units have finite local angular frequency $|E_2-E_1|$ on this window. Smoothness of the field and absolutely continuous, outward ballistic transport permit them even at arbitrarily remote planes.

For an independent numerical check choose $\epsilon=0.04$ and $v_*=0.2$. Fourier-fiber diagonalization gives two interior momenta near 0.203683 and 0.480500, with local phase slopes 0.245164 and 2.063946 at the same cell phase. For one fixed transmitted packet on $4.85\le y\le5.15$, direct wave integration gives negative flux masses 0.015743, 0.016489 and 0.016343 at 256, 1024 and 4096 periods. The separate phase-averaged calculation gives 0.016303. These numbers normalize the packet in the full periodic medium. Normalizing the free incident experiment instead multiplies its transmitted flux by a common positive constant. The existence proof is independent of these finite Fourier calculations. [Calculation](addendum-verify-flux.py) · [Output](addendum-flux-output.txt)

## A fixed free packet at a diffraction minimum

For a free outgoing particle choose a real normalized $f\in C_c^\infty(0,\infty)$, a point $p_0>0$ interior to its support, and a nonzero constant $c$ with
$$
 f(p_0)=0,\qquad f'(p_0)=c,\qquad f''(p_0)=-c/p_0 .
$$
For example multiply $(p-p_0)-(p-p_0)^2/(2p_0)$ by a smooth cutoff equal to one near $p_0$ and normalize. Set $T=L/p_0$, $t=T+s$ with $s$ in a fixed bounded time interval. In the unitary Fourier convention write the stationary-phase expression for the free wave as $t^{-1/2}e^{iL^2/(2t)-i\pi/4}a(p,t)$ with $p=L/t$. The quadratic phase gives $a=f(p)-i f''(p)/(2t)+O(t^{-2})$ and $a_p=f'(p)+O(t^{-1})$ uniformly, including after differentiation. The current is
$$
 j(L,t)=t^{-1}\left[p|a|^2+t^{-1}\operatorname{Im}(\bar a a_p)\right].
$$
Since $p=p_0-p_0s/T+O(T^{-2})$, direct substitution gives
$$
 T^3 j(L,T+s)=c^2\left(p_0^3s^2-\frac1{4p_0}\right)+O(T^{-1}).          \tag{2}
$$
For $|s|\le d<1/(2p_0^2)$ this is uniformly negative for large $L$. The net flux through the entire fixed-width time bin is therefore negative with first coefficient $2c^2(p_0^3d^3/3-d/(4p_0))T^{-3}$. At its center the exact free ABK amplitude instead uses $F(p)=\sqrt p\,f(p)$, whose value and second derivative are zero at $p_0$; its density is $O(T^{-5})$ there. Thus even a completely free beam prevents any positive instrument from matching the *first nonzero* time-resolved signed flux uniformly at this diffraction node. The negative mass here falls as $L^{-3}$, fully consistent with agreement in ordinary macroscopic probabilities. Backflow with positive free momenta and backflow in short-range scattering have independent precedents. [Yearsley et al.](https://arxiv.org/abs/1202.1783) · [Bostelmann, Cadamuro and Lechner](https://arxiv.org/abs/1703.04597)
