data {
 int<lower=1> K;
 array[K] int<lower=0> nt;
 array[K] int<lower=0> nc;
 array[K] int<lower=0> et;
 array[K] int<lower=0> ec;
 real<lower=0> tau_scale;
}
parameters {
 vector[K] alpha;
 vector[K] z;
 real mu;
 real<lower=0> tau;
}
model {
 alpha ~ normal(-4,1.5);
 z ~ std_normal();
 mu ~ normal(0,1);
 tau ~ normal(0,tau_scale);
 ec ~ binomial_logit(nc,alpha);
 et ~ binomial_logit(nt,alpha+mu+tau*z);
}
generated quantities {
 real OR = exp(mu);
 array[K] int ec_rep;
 array[K] int et_rep;
 for(i in 1:K){
 ec_rep[i]=binomial_rng(nc[i],inv_logit(alpha[i]));
 et_rep[i]=binomial_rng(nt[i],inv_logit(alpha[i]+mu+tau*z[i]));
 }
}
