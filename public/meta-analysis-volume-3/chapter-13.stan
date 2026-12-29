data { int<lower=1> K; vector[K] y; vector<lower=0>[K] se; }
parameters { real mu; real<lower=0> tau; vector[K] eta; }
transformed parameters { vector[K] theta = mu + tau * eta; }
model { mu ~ normal(0,2); tau ~ normal(0,2); eta ~ std_normal(); y ~ normal(theta,se); }
