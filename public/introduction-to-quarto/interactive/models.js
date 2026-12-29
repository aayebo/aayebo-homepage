"use strict";
function decay(k,t){if(!Number.isFinite(k)||k<=0||!Number.isFinite(t)||t<0)throw Error("Invalid model input");return 80*Math.exp(-k*t)}
function sampling(n){if(!Number.isInteger(n)||n<1)throw Error("Invalid sample size");return 6/Math.sqrt(n)}
function simulate(n,reps,seed){if(!Number.isInteger(reps)||reps<2||reps>5000||n>100)throw Error("Invalid simulation size");sampling(n);let state=seed>>>0;const u=()=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return (state+.5)/4294967296};let means=[];for(let i=0;i<reps;i++){let sum=0;for(let j=0;j<n;j++)sum+=20+6*Math.sqrt(-2*Math.log(u()))*Math.cos(2*Math.PI*u());means.push(sum/n)}let mean=means.reduce((a,b)=>a+b,0)/reps;return {means,mean,sd:Math.sqrt(means.reduce((a,b)=>a+(b-mean)**2,0)/(reps-1))}}
function threshold(values,q,inclusive){const w=values.filter(Number.isFinite);let count=w.filter(v=>inclusive?v>=q:v>q).length;return {observed:w.length,missing:values.length-w.length,count,rate:w.length?count/w.length:null}}
if(typeof module!=="undefined")module.exports={decay,sampling,simulate,threshold};
