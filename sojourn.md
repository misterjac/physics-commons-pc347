# A plane observable from future residence times

This second construction measures passage into the half-space beyond a specified plane toward increasing $z$. Its calibration uses a time scale $c_L>0$. The finite-distance distribution depends on the calibration. In the zero-field case use the gauge-transformed ABK observable of the main construction to obtain the prescribed exact free result.

## Effects for each field

Work on $\mathbb R^3$ and assume a strongly continuous unitary Schrödinger propagator $U(r,s)$. Write $P_L$ for multiplication by the indicator of $z<L$. At the preparation time $s$ put $P_L(r;s)=U(r,s)^*P_LU(r,s)$ and, for $T>t$, define

$$
D(t,T)=\int_t^T P_L(r;s)\,dr,\qquad
F_s(t)=\mathop{\mathrm{s\!-\!lim}}_{T\to+\infty}
             (I+D(t,T)/c_L)^{-1}.
$$

The truncated integrals exist strongly and are bounded and positive. As the upper endpoint increases, the resolvents decrease in operator order and are bounded below by zero. Their strong limit therefore always exists, including for states with infinite residence time. As $t$ increases the effects $F_s(t)$ increase. The resolvent identity for finite $T$ gives $\|F_s(t')-F_s(t)\|\le |t'-t|/c_L$ after taking the limit. The bounded monotone family has strong limits $F_s(-\infty)$ and $F_s(+\infty)$.

Use the positive increments $E_s((a,b])=F_s(b)-F_s(a)$. The scalar functions $\langle\psi,F_s(t)\psi\rangle$ have continuous distribution functions after subtraction of their limits at $-\infty$. The scalar Stieltjes measures and polarization give a weakly countably additive positive operator measure. Complete its normalization by

$$
 E_s(\{\infty\})=I-F_s(+\infty)+F_s(-\infty).
$$

Since the instantaneous gauge phase commutes with $P_L$, a gauge transformation conjugates every effect by the phase at $s$. The probability in the transformed state is identical. Changing preparation time transports all effects unitarily by the propagator. Translating the time dependence of the fields and the entire experiment together shifts the real outcomes. In a static gauge this is the usual time-translation covariance. For a stationary eigenstate the finite-outcome measure is finite and translation invariant. Each interval $[n,n+1)$ must have the same mass, hence zero. Positivity and linearity extend zero finite-detection probability to the closed pure point subspace.

## Far-field theorem with explicit propagation assumptions

Fix length and time units. Let $L\to+\infty$, $c_L\to\infty$ and $c_L/L\to0$, for example $c_L=t_0\sqrt{L/\ell_0}$ with fixed positive reference scales. On the outgoing subspace suppose there is a positive asymptotic normal velocity $V$. For the proof use a dense set in each velocity band, with spectral support $v_-\le V\le v_+$, $0<v_-\le v_+<\infty$. For a normalized packet in this set suppose the following estimates hold.

1. For each fixed $0<h<1/v_+$, $\|(I-P_L(hL;s))\psi\|\to0$.
2. For each fixed $h>1/v_-$, the late half-space residence time satisfies
   $$
   \int_{hL}^{\infty}\|P_L(r;s)\psi\|^2\,dr=o(c_L).
   $$

Take band endpoints from a dense set of continuity points of the spectral measure. It suffices that packets with the indicated estimates are dense in the ranges of those band projections. For comparison with signed current, assume the usual ballistic position limit $\langle I-P_L(hL;s)\rangle_\psi\to\langle{\bf1}_{\{V>1/h\}}\rangle_\psi$ at continuity points. For smooth states the integrated continuity equation must hold with vanishing transverse boundary flux. These last two conditions specify which quantum current is being compared.

**Early time.** If $u<1/v_+$, choose $0<h_1<h_2<1/v_+$ with $h_1>u$. Let $B_L$ be the average of $P_L(r;s)$ on $[h_1L,h_2L]$. By the first assumption and dominated convergence, $\langle I-B_L\rangle_\psi\to0$. Resolvent order bounds $F_s(uL)$ from above by $(I+a_L B_L)^{-1}$, where $a_L=(h_2-h_1)L/c_L\to\infty$. Convexity on $0\le x\le1$ gives $(1+a_L x)^{-1}\le(1-x)+1/(1+a_L)$. Thus $\langle F_s(uL)\rangle_\psi\to0$, which also bounds the subtracted $F_s(-\infty)$.

**Late time.** If $u>1/v_-$, use $I-(I+D/c_L)^{-1}\le D/c_L$ for each finite upper endpoint. The second assumption bounds $1-\langle F_s(uL)\rangle_\psi$ by a quantity tending to zero. This argument requires a late residence estimate. Convergence of position divided by time alone gives no integral tail bound.

Consequently $C_L(u)=E_s((-\infty,uL])$ tends strongly to zero on the slower velocity bands and to the identity on the faster ones. Indeed, $0\le C_L(u)\le I$ and the squared norm of either $C_L(u)\psi$ or $(I-C_L(u))\psi$ is bounded by the corresponding expectation. For $u>0$, split an arbitrary outgoing state into velocities on the two sides of $1/u$, first truncating away from zero, infinity and $1/u$. Cover each remaining side by bands of the kind above and use density and contraction. At every $u$ where the state has zero spectral weight at $1/u$, this proves

$$
 \lim_{L\to\infty}\langle E_s((-\infty,uL])\rangle_\psi
       =\langle{\bf1}_{\{V>1/u\}}\rangle_\psi .
$$

The corresponding limit is zero for $u\le0$. Sending $u$ to $+\infty$ shows that the non-detection mass tends to zero on this outgoing subspace. By the continuity equation the signed plane flux integrated from $aL$ to $bL$, $0<a<b$, equals the change in probability in $z\ge L$. Its limit at continuity endpoints is the same difference of velocity probabilities. This compares integrated time-of-flight laws on the scale $t/L$. Finite-distance signed current can exhibit backflow.

## A nonzero field for which the assumptions can be checked

Take a static uniform magnetic field parallel to the $z$ axis and zero electric field. Choose a smooth gauge with $A_z=0$ and transverse components independent of $z$. The evolution factors into a transverse unitary and free longitudinal propagation. A product packet with longitudinal Fourier amplitude in $C_c^\infty((mv_-,mv_+))$ has asymptotic normal velocity $p_z/m$. The transverse norm drops out of every half-space probability. Before the fastest component can reach the plane, the longitudinal free wave has negligible probability beyond it by nonstationary phase. For $r\ge hL$ with $h>1/v_-$, take $s=0$ by stationarity. The derivative of the longitudinal Fourier phase in $z\le L$ is bounded in modulus below by $[v_-r-L+(L-z)]/\hbar$. Iterated integration by parts gives $|\psi_r(z)|\le C_N(1+r+L-z)^{-N}$ on this region for large $L$. Integration over $z\le L$ and $r\ge hL$ gives $O(L^{2-2N})$. Finite sums of products are dense in the band. The ballistic position limit follows from free longitudinal propagation. This proves the claimed flux limit for this field even when transverse motion remains confined.

The quantity $F_s(t)$ refers to **future** residence on the source side. It is an effect for an ensemble and uses the future Hamiltonian. This construction by itself supplies neither a causal continuously monitored first-click model nor a proof that every long-range or driven field satisfies the displayed propagation estimates.
