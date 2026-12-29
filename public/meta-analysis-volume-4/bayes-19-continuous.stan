// Contrast-block model; sampling and between-study covariance are integrated jointly.
data {
  int<lower=1> N;
  int<lower=2> K;
  vector[N] y;
  matrix[N,K-1] X;
  cov_matrix[N] S;
  cov_matrix[N] A;
  cov_matrix[K-1] P;
  real<lower=0> hn_scale;
}
parameters {
  vector[K-1] d;
  real<lower=0> tau;
}
model {
  d ~ multi_normal(rep_vector(0,K-1),P);
  tau ~ normal(0,hn_scale);
  y ~ multi_normal_cholesky(X*d,cholesky_decompose(S+square(tau)*A));
}
generated quantities {
  vector[K] effects;
  vector[K] future;
  vector[K] z;
  effects[1] = 0;
  effects[2:K] = d;
  for (j in 1:K) z[j] = normal_rng(0, 1)*tau/sqrt(2.0);
  future = effects + z - rep_vector(z[1],K);
}
