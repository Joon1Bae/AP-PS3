# 1. Show that this investor’s optimal consumption satisfies C_t = (1 − δ) · W_t

From the investor maximization problem, we get two following 

Let C*_t and \omega^bar*_t be maximizers of the investor problem.

Then, log(V_t) = (1 - \delta) * log(C*_t) + \delta / (1 - \gamma) * log(E_t[V^{1-\gamma}_{t+1}]) where (1) W_{t+1} = R_{w, t+1} * (W_{t} - C_{t}), (2) R_{w, t+1} = R_{o, t+1} + \omega^bar*_{t}' * xR_{t+1}


Differentiating with respect to W_t on the both side, we get

(LHS) \rho_w log(V(W_t)) = \rho_w V(W_{t}) / V(W_{t})
(RHS) \delta * E_t[\rho_w * V(W_{t+1})^{-gamma} * (R_{o, t+1} + \omega^bar*_{t}' * xR_{t+1})] / E_t[V(W_{t+1})^{1 - \gamma}]


