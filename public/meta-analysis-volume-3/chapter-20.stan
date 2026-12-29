data {
  int<lower=1> K;
  vector[K] y;
  vector<lower=0>[K] se;
}
parameters {
  real mu;
  real<lower=0> tau;
  vector[K] z;
}
transformed parameters {
  vector[K] theta = mu + tau * z;
}
model {
  mu ~ normal(0, 2);
  tau ~ normal(0, 2);
  z ~ std_normal();
  y ~ normal(theta, se);
}
generated quantities {
  real theta_new = normal_rng(mu, tau);
  real y_new = normal_rng(theta_new, 2);
  vector[K] y_rep;
  for (i in 1:K)
    y_rep[i] = normal_rng(normal_rng(mu, tau), se[i]);
}
