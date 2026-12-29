// Binomial arm likelihood with optional common random-effects SD on log-OR scale.
// use_random=0: no random effects and tau,z have length zero.
// use_random=1: common SD; local-baseline contrasts share arm deviations.
data {
  int<lower=1> N;
  int<lower=1> J;
  int<lower=2> K;
  array[N] int<lower=0> events;
  array[N] int<lower=1> n;
  array[N] int<lower=1,upper=J> study;
  array[N] int<lower=1,upper=K> treat;
  array[N] int<lower=1,upper=N> base_row;
  cov_matrix[K-1] P;
  int<lower=0,upper=1> use_random;
  real<lower=0> hn_scale;
}
parameters {
  vector[J] mu;
  vector[K-1] d;
  vector<lower=0>[use_random] tau;
  vector[N*use_random] z;
}
transformed parameters {
  vector[K] effects = append_row(0.0,d);
  vector[N] eta;
  for (i in 1:N) {
    eta[i]=mu[study[i]] + effects[treat[i]] - effects[treat[base_row[i]]];
    if (use_random == 1)
      eta[i] += tau[1]/sqrt(2.0)*(z[i]-z[base_row[i]]);
  }
}
model {
  mu ~ normal(-1.5,2);
  d ~ multi_normal(rep_vector(0,K-1),P);
  if (use_random == 1) {
    tau ~ normal(0,hn_scale);
    z ~ std_normal();
  }
  events ~ binomial_logit(n,eta);
}
generated quantities {
  array[N] int y_rep;
  for (i in 1:N) y_rep[i]=binomial_rng(n[i],inv_logit(eta[i]));
}
