# Uniform agreement on ordinary outgoing scattering channels

The original task asks for agreement with the asymptotic quantum-flux distribution. The following strengthens the positive construction on ordinary scattering channels: the error in the probability of **any single future time interval** vanishes uniformly over its endpoints. This includes fixed, distance-dependent and unbounded upper endpoints. It is an absolute error statement. Total variation would also test arbitrary unions of a growing number of time intervals.

Suppose a prepared state has an outgoing free asymptote $\phi$ in some comparison gauge, so $\|U(t,0)\psi-U_0(t)\phi\|\to0$. On a linear channel use the usual isometry $W$ from the reference space into the physical system; on a proper reference subspace compress all free effects to that subspace. Assume the wave map is transported with the physical propagator and the reference time evolution (automatic for the usual static wave operator). On the channel choose the positive POVM $WE_L^{\rm ABK}(B)W^\dagger$ at preparation time zero, with the time and gauge transport in [the main construction](scattering.md). The unused orthogonal complement can carry its own covariant detector or the no-detection atom. For a longitudinally free waveguide the identical proof works with arbitrary transverse Hamiltonian. For $p_L(t)=\langle U(t,0)\psi,\mathbf1_{Z>L}U(t,0)\psi\rangle$ one has
$$
 \sup_{0\le a\le b\le\infty}
 \big|\langle\psi,E_L([a,b])\psi\rangle-[p_L(b)-p_L(a)]\big|
 \longrightarrow0. \tag{1}
$$
In (1) the symbol $b=\infty$ means the limit of finite upper endpoints; the no-detection atom is excluded. We give the proof for normalized pure states. Mixtures follow by trace-norm approximation. The half-space difference is the integrated mechanical flux whenever the current has its usual trace; otherwise it is its weak form.

**The free time distribution.** Put $p=\sigma\sqrt{2mE}$, $\sigma=\pm1$, and $G_\sigma(E)=\sqrt{m/|p|}\,\widehat\phi(\cdot,p)$ on positive longitudinal energy, extended by zero to negative energies. These vector amplitudes keep the remaining two momentum components. The time amplitude of the free ABK measurement is the $E\mapsto\tau$ Fourier transform of $e^{iLp/\hbar}G_\sigma(E)$. For the law of $\tau/L$ its characteristic function at frequency $k$ equals the sum over directions of
$$
 \int dE\,e^{iL[p(E+\hbar k/L)-p(E)]/\hbar}
          \langle G_\sigma(E),G_\sigma(E+\hbar k/L)\rangle .
$$
Only points with both energies positive contribute. Translation continuity in $L^2$ permits replacing the shifted amplitude by the original one with an $o(1)$ error by Cauchy–Schwarz. For $E>0$ the phase then tends pointwise to $k m/p$. Dominated convergence and the continuity theorem for characteristic functions show that $\tau/L$ converges in law to $m/p_z$. There is no atom at zero, infinity or any finite threshold, since the free normal momentum measure is absolutely continuous. For probability laws on the line converging weakly to a continuous distribution function, the distribution functions converge uniformly: choose finitely many quantiles cutting the limiting mass into arbitrarily small pieces and use monotonicity between them. Consequently
$$
 \sup_{t\ge0}\left|\Pr_{\rm ABK}(0\le\tau\le t)
                    -\Pr_\phi(p_z/m>L/t)\right|\to0 .
$$
At $t=0$ the right-hand probability is zero; at $t=\infty$ it means $\Pr(p_z>0)$. Both signs of normal momentum are allowed, and future and past probabilities are kept distinct.

**The physical occupation.** In the free evolution, $Z(t)/t=P_z/m+Z/t$ converges in the strong resolvent sense to $P_z/m$. For instance the characteristic-function operators converge strongly by the Weyl formula on $L^2$. The limiting velocity distribution is continuous. The same quantile argument therefore gives convergence of its tails uniformly over *all* velocity thresholds, in particular the threshold $L/t$. The outgoing norm approximation changes the tails by at most twice its norm error on unit vectors, uniformly in L. Given any error tolerance choose $t_0$ so both comparisons meet it for all $t\ge t_0$. On $0\le t\le t_0$ the physical wave functions form a compact subset of $L^2$ by norm continuity. Their half-space tails vanish uniformly as $L\to\infty$ by strong convergence of $\mathbf1_{Z>L}$ to zero. The free momentum tail at $L/t$ vanishes there too. Thus $p_L(t)$ approaches the same expression uniformly for $0\le t\le\infty$. For each fixed L the late limit equals $\Pr(p_z>0)$ by the continuous velocity law at zero. Subtracting the two cumulative comparisons at a and b proves (1).

The position-side argument needs only a continuous limiting distribution of $Z(t)/t$ with the matching reference tail and compactness on bounded time intervals. Thus it applies also to long-range modified channels satisfying that condition and the stated time-transport condition of the reference isometry. Singular vectors outside such wave-operator channels need separate treatment. [Original time-of-arrival problem, Sec. II](https://arxiv.org/abs/2102.02661) · [Earlier wave-operator detector](https://arxiv.org/abs/quant-ph/0102005)
