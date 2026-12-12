
function check(n,trials){
const FULL=(1<<n)-1,pop=Array.from({length:1<<n},(_,u)=>u.toString(2).replaceAll("0","").length);
const aps=Array.from({length:10},()=>[]),ap=new Uint8Array(1<<n);
for(let start=0; start<n; start++){
ap[1<<start]=1;
for(let d=1;d+start<n;d++){
let x=1<<start;
for(let i=start+d;i<n;i+=d){
x|=1<<i;ap[x]=1;if(pop[x]<=9) aps[pop[x]].push(x);
}}}
const pool=Array.from({length:FULL},(_,i)=>i+1).filter(u=>pop[u]>=2&&!aps[9].some(t=>(u&t)===t));
let rng=997*n, rand=()=>((rng=Math.imul(1664525,rng)+1013904223>>>0)/4294967296);
function shuffle(a){for(let i=a.length-1;i>0;i--){let j=Math.floor((i+1)*rand());[a[j],a[i]]=[a[i],a[j]]}return a}
let maxdeficit=0,maxb=0,dependents=0,sets=0;
function rank(A){
let N=A.length,M=A[0].length,k=0,p=1009;
for(let i=0;i<M;i++){
 let h=k;while(h<N&&A[h][i]===0)h++;if(h==N)continue;
 [A[k],A[h]]=[A[h],A[k]];
 for(let j=k+1;j<N;j++){
  const m=A[j][i],d=A[k][i];
  if(!m)continue;
  for(let u=i;u<M;u++)A[j][u]=(A[j][u]*d-A[k][u]*m)%p;
 }
 k++;
}
return k;
}
function verify(A){
 if(!A.length||A.reduce((u,v)=>u&v)!==0)return;
 sets++;
 for(let i=0;i<A.length;i++)for(let j=0;j<i;j++)if(!ap[A[i]&A[j]])throw Error('bad family');
 let B=A.map(u=> [1,...aps[2].map(p=>+(p===(p&u)))]);
 let R=rank(B.map(row=>row.slice())), deficit=A.length-R;
 if(deficit===0)return;
 let active=[],T=new Map();
 for(let Q of aps[7]){
 const rows=A.filter(u=>(u&Q)===Q);if(rows.length===0)continue;
 let low=Q&(-Q), high=1<<(31-Math.clz32(Q)), d=(Math.log2(high)-Math.log2(low))/6;
 if(rows.length===1 && !ap[rows[0]] && !(rows[0]&((low>>d)|(high<<d))))continue;
 let trims=[Q^low,Q^high].filter(t=>A.every(u=>(u&t)!==t||(u&Q)===Q));T.set(Q,trims);active.push(Q);
 }
 const match=new Map(),unmatched=[];
 function path(Q,visited){
 for(let t of T.get(Q)){if(visited.has(t))continue;visited.add(t);
 if(!match.has(t)||path(match.get(t),visited)){match.set(t,Q);return true;}
 }return false;
 }
 for(let Q of active)if(!path(Q,new Set()))unmatched.push(Q);
 for(let i=0;i<A.length;i++)for(let Q of unmatched)B[i].push(+((A[i]&Q)===Q));
 if(rank(B)!==A.length)throw Error('failed '+A.join(","));
 maxdeficit=Math.max(maxdeficit,deficit);maxb=Math.max(maxb,unmatched.length);dependents++;
}
for(let t=0;t<trials;t++){
 let seed=[];
 if(t%2===0){let s=Math.floor(rand()*(n-6)),Q=127<<s,H=85<<s;seed=[Q,Q^(1<<s),Q^(64<<s),Q^(65<<s),H,H^(1<<s),H^(64<<s),H^(65<<s)];let b=1<<(s===0?7:0);seed.push(b|(4<<s),b|(16<<s));}
 else if(t%3===0){seed.push(255<<Math.floor(rand()*(n-7)))}
 for(let u of shuffle(pool))if(seed.every(v=>u!==v&&ap[u&v]))seed.push(u);
 verify(seed);
}
return {n,trials,sets,dependents,maxdeficit,maxb};
}

for(let n=8;n<=14;n++)console.log(check(n,200));
