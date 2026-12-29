// Study-block likelihood with marginal heterogeneity; generated quantities support
// prediction for NEW studies and PSIS-LOO at trial level. All supplied data synthetic.
data {
  int<lower=1> N;
  int<lower=2> K;
  int<lower=1> J;
  vector[N] y;
  matrix[N,K-1] X;
  cov_matrix[N] S;
  cov_matrix[N] A;
  cov_matrix[K-1] P;
  real<lower=0> hn_scale;
  int<lower=0,upper=1> use_random;
  array[J] int<lower=1,upper=N> first;
  array[J] int<lower=1,upper=N> ncontrast;
}
parameters {
  vector[K-1] d;
  vector<lower=0>[use_random] tau_raw;
}
transformed parameters {
  real<lower=0> tau = 0;
  if (use_random == 1) tau = tau_raw[1];
}
model {
  d ~ multi_normal(rep_vector(0,K-1), P);
  tau_raw ~ normal(0,hn_scale);
  for (j in 1:J) {
    int m = ncontrast[j];
    int a = first[j];
    matrix[m,m] V = block(S,a,a,m,m) + square(tau)*block(A,a,a,m,m);
    segment(y,a,m) ~ multi_normal_cholesky(block(X,a,1,m,K-1)*d, cholesky_decompose(V));
  }
}
generated quantities {
  vector[J] log_lik;
  vector[J] Q_obs;
  vector[J] Q_rep;
  vector[N] y_rep;
  vector[K] effects;
  vector[K] future;
  vector[K] z;
  effects[1]=0;
  effects[2:K]=d;
  for (k in 1:K) z[k]=normal_rng(0,1)*tau/sqrt(2.0);
  future=effects+z-rep_vector(z[1],K);
  for (j in 1:J) {
    int m=ncontrast[j];
    int a=first[j];
    matrix[m,m] V=block(S,a,a,m,m)+square(tau)*block(A,a,a,m,m);
    matrix[m,m] L=cholesky_decompose(V);
    vector[m] loc=block(X,a,1,m,K-1)*d;
    vector[m] rep_y=multi_normal_cholesky_rng(loc,L);
    log_lik[j]=multi_normal_cholesky_lpdf(segment(y,a,m)|loc,L);
    Q_obs[j]=dot_self(mdivide_left_tri_low(L,segment(y,a,m)-loc));
    Q_rep[j]=dot_self(mdivide_left_tri_low(L,rep_y-loc));
    y_rep[a:(a+m-1)]=rep_y;
  }
}
