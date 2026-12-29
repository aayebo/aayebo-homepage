data { int<lower=1> K; vector[K] y; vector<lower=0>[K] se; }
parameters { real mu; real<lower=0> tau; }
model { mu ~ normal(0,2); tau ~ normal(0,2); for (i in 1:K) y[i] ~ normal(mu,sqrt(square(se[i])+square(tau))); }
generated quantities { int meaningful = mu <= -3; real theta_new = normal_rng(mu,tau); }
