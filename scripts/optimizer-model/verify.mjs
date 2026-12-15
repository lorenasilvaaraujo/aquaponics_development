// verify.mjs - check the generated engine against the values Excel stored in the workbook.
//   node scripts/optimizer-model/verify.mjs
// 1. every formula cell of the base case, 2. the random numbers, 3. the NPV of each Monte Carlo run.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const src = fs.readFileSync(path.join(here, '..', '..', 'content', 'optimizer-model.js'), 'utf8');
new Function(src)();
const ref = JSON.parse(fs.readFileSync(path.join(here, 'verify-data.json'), 'utf8'));
const M = globalThis.AquaModel;
const eng = M.create().calc();

const close = (a, b, tol) => Math.abs(a - b) <= tol * Math.max(1, Math.abs(a), Math.abs(b));
let bad = 0, n = 0, labels = 0;
const show = [];
for (const [addr, want] of Object.entries(ref.cells)) {
  n++;
  const got = eng.get(addr);
  let ok;
  if (typeof want === 'number') ok = typeof got === 'number' && close(got, want, 1e-9);
  else if (want === null) ok = got === null || got === '' || got === 0;
  else ok = got === want;
  // TEXT() follows the regional settings of the Excel that saved the file (decimal comma), so labels built with it
  // can differ in the number of decimals shown; they are only compared when both sides are numbers.
  if (!ok && typeof want === 'string' && typeof got === 'string' && want.replace(/[\d.,-]+/g, '#') === got.replace(/[\d.,-]+/g, '#')) { labels++; ok = true; }
  if (!ok) { bad++; if (show.length < 40) show.push(`  ${addr}: Excel ${JSON.stringify(want)}  engine ${JSON.stringify(got)}`); }
}
console.log(`Base case: ${n - bad} of ${n} formula cells equal to Excel` + (labels ? ` (${labels} text labels differ only in number format)` : ''));
if (bad) console.log(show.join('\n'));

const U = M._uniforms(), k = ref.u_first.length;
const uOk = ref.u_first.every((x, j) => Math.abs(U[j] - x) < 1e-9) && ref.u_last.every((x, j) => Math.abs(U[U.length - k + j] - x) < 1e-9);
console.log(`Random numbers equal to the workbook: ${uOk}`);

const t0 = Date.now();
const { npv, stats } = await eng.monteCarlo({ sync: true });
const ms = Date.now() - t0;
let worst = 0, mcBad = 0, cmpN = 0;
ref.npv.forEach((want, i) => {
  if (typeof want !== 'number') return;      // the first row of an Excel data table holds the formula
  cmpN++;
  const d = Math.abs(npv[i] - want) / Math.max(1, Math.abs(want));
  if (d > worst) worst = d;
  if (!(d < 1e-6)) mcBad++;
});
console.log(`Monte Carlo: ${cmpN - mcBad} of ${cmpN} runs equal to Excel (largest relative difference ${worst.toExponential(2)}); ${npv.length} runs in ${ms} ms`);
console.log(`  mean ${stats.mean.toFixed(0)}  sd ${stats.sd.toFixed(0)}  P(NPV>0) ${stats.pPositive.toFixed(4)}  P5 ${stats.p5.toFixed(0)}  P50 ${stats.p50.toFixed(0)}  P95 ${stats.p95.toFixed(0)}`);
process.exit(bad || mcBad || !uOk ? 1 : 0);
