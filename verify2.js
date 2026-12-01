// Independent check (Node.js): for every multiset {a,b,c} of the set, form the coordinate-wise
// integer sum as a string of digits 0..3; report any two different multisets with the same sum.
const fs = require('fs');
let all = true;
for (const f of fs.readdirSync('.').filter(x => /^b3_n\d+_size\d+\.txt$/.test(x))) {
  const n = +f.match(/_n(\d+)_/)[1];
  const S = fs.readFileSync(f, 'utf8').split(/\s+/).filter(Boolean).map(Number);
  const vec = v => Array.from({length: n}, (_, i) => (v >> i) & 1);
  const V = S.map(vec); const seen = new Map(); let ok = new Set(S).size === S.length && S.every(v => v >= 0 && v < 2 ** n);
  for (let i = 0; i < V.length && ok; i++) for (let j = i; j < V.length && ok; j++) for (let l = j; l < V.length; l++) {
    const key = V[i].map((x, t) => x + V[j][t] + V[l][t]).join('');
    if (seen.has(key)) { ok = false; console.log('collision', f, seen.get(key), [i, j, l]); break; }
    seen.set(key, [i, j, l]); }
  console.log(`${f}: n=${n} size=${S.length} ${ok ? 'B3 OK' : 'NOT B3'}`); all = all && ok; }
console.log(all ? 'ALL OK' : 'FAILURE');
