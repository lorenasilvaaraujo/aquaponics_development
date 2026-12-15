// Public interface of the generated model: window.AquaModel (see build.py).
function slotOf(ref) {
  const s = CELLS[ref] !== undefined ? CELLS[ref] : NAMES[String(ref).toUpperCase()];
  if (s === undefined) throw new Error('Unknown cell or name: ' + ref);
  return s;
}
const plain = x => (isErr(x) ? x.e : x);

// numpy's default_rng(seed).random(): SeedSequence -> PCG64 -> 53-bit double, for the numbers of AJ:BD.
function PCG(seed) {
  const M32 = 0xffffffffn, M64 = (1n << 64n) - 1n, M128 = (1n << 128n) - 1n;
  const MULT = 0x2360ED051FC65DA44385DF649FCCF645n;
  const ent = []; let sd = BigInt(seed);
  do { ent.push(Number(sd & M32)); sd >>= 32n; } while (sd > 0n);
  let hc = 0x43b0d7e5;
  const hashmix = v => { v = (v ^ hc) >>> 0; hc = Math.imul(hc, 0x931e8875) >>> 0; v = Math.imul(v, hc) >>> 0; return (v ^ (v >>> 16)) >>> 0; };
  const mix = (x, y) => { const r = (Math.imul(0xca01f9dd, x) - Math.imul(0x4973f715, y)) >>> 0; return (r ^ (r >>> 16)) >>> 0; };
  const pool = [0, 1, 2, 3].map(i => hashmix(i < ent.length ? ent[i] : 0));
  for (let s = 0; s < 4; s++) for (let d = 0; d < 4; d++) if (s !== d) pool[d] = mix(pool[d], hashmix(pool[s]));
  for (let i = 4; i < ent.length; i++) for (let d = 0; d < 4; d++) pool[d] = mix(pool[d], hashmix(ent[i]));
  const w = []; let h = 0x8b51f9dd;
  for (let i = 0; i < 8; i++) { let v = (pool[i % 4] ^ h) >>> 0; h = Math.imul(h, 0x58f38ded) >>> 0; v = Math.imul(v, h) >>> 0; w.push(BigInt((v ^ (v >>> 16)) >>> 0)); }
  const u = i => w[2 * i] | (w[2 * i + 1] << 32n);
  const inc = ((((u(2) << 64n) | u(3)) << 1n) | 1n) & M128;
  let st = 0n;
  const step = () => { st = (st * MULT + inc) & M128; };
  step(); st = (st + ((u(0) << 64n) | u(1))) & M128; step();
  return () => {
    step();
    const v = ((st >> 64n) ^ st) & M64, rot = st >> 122n;
    const x = ((v >> rot) | (v << ((64n - rot) & 63n))) & M64;
    return Number(x >> 11n) / 9007199254740992;
  };
}

// The uniform random numbers of the workbook (Risk_Analysis!U:BE, 5000 runs), redrawn from the same seeds.
let _U = null;
function uniforms() {
  if (_U) return _U;
  const n = MC.runs, k = MC.cols, U = new Float64Array(n * k);
  if (MC.U) { for (let i = 0; i < U.length; i++) U[i] = MC.U[i]; return (_U = U); }
  const r6 = x => Math.round(Math.min(Math.max(x, 1e-6), 1 - 1e-6) * 1e6) / 1e6;
  const a = MT(MC.seeds[0]);
  for (let r = 0; r < n; r++) for (let j = 0; j < MC.nMain; j++) U[r * k + j] = r6(a());
  for (let s = 1; s <= 2; s++) { const b = MT(MC.seeds[s]); for (let r = 0; r < n; r++) U[r * k + MC.nMain + s - 1] = r6(b()); }
  const c = PCG(MC.seeds[3]), j0 = MC.nMain + 2;
  for (let r = 0; r < n; r++) for (let j = 0; j < MC.nNumpy; j++) U[r * k + j0 + j] = Math.round(c() * 1e10) / 1e10;
  const d = MT(MC.seeds[4]);
  for (let r = 0; r < n; r++) U[r * k + k - 1] = r6(d());
  return (_U = U);
}

function summarize(npv) {
  const v = Array.from(npv).filter(Number.isFinite).sort((x, y) => x - y), n = v.length;
  if (!n) return null;
  const q = p => { const h = (n - 1) * p, lo = Math.floor(h), hi = Math.ceil(h); return v[lo] + (v[hi] - v[lo]) * (h - lo); };
  let s = 0; for (const x of v) s += x;
  const mean = s / n;
  let ss = 0; for (const x of v) ss += (x - mean) * (x - mean);
  const p5 = q(0.05);
  let cs = 0, cn = 0; for (const x of v) { if (x <= p5) { cs += x; cn++; } }
  const bins = 24, min = v[0], max = v[n - 1], w = (max - min) / bins || 1, hist = new Array(bins).fill(0);
  for (const x of v) hist[Math.min(bins - 1, Math.floor((x - min) / w))]++;
  return {
    runs: n, failed: npv.length - n, mean, sd: Math.sqrt(ss / Math.max(1, n - 1)),
    pPositive: v.filter(x => x > 0).length / n,
    p5, p25: q(0.25), p50: q(0.5), p75: q(0.75), p95: q(0.95), cvar5: cn ? cs / cn : p5, min, max,
    hist: hist.map((count, i) => ({ from: min + i * w, to: min + (i + 1) * w, count })),
  };
}

function create() {
  const over = new Map();                 // slot -> value set by the user
  let v = INIT.slice(), P = new Uint8Array(INIT.length), fresh = false;
  const eng = {
    set(ref, value) { over.set(slotOf(ref), value === undefined ? null : value); fresh = false; return eng; },
    unset(ref) { over.delete(slotOf(ref)); fresh = false; return eng; },
    reset() { over.clear(); fresh = false; return eng; },
    calc() {
      v = INIT.slice(); P = new Uint8Array(INIT.length);
      over.forEach((val, s) => { v[s] = val; P[s] = 1; });
      V = v; GEN++; calcAll(P); fresh = true;
      return eng;
    },
    get(ref) { if (!fresh) eng.calc(); return plain(v[slotOf(ref)]); },
    // The uncertain inputs with their distribution for the current scenario; on: drawn in the Monte Carlo
    // (Risk_Analysis column K), otherwise held at the base value.
    risks() {
      if (!fresh) eng.calc();
      return MC.rows.map(r => {
        const g = c => plain(v[CELLS['Risk_Analysis!' + c + r]]);
        return { name: g('A'), what: g('B'), dist: g('C'), min: g('D'), mode: g('E'), max: g('F'), sd: g('G'), on: g('K') === 'Yes' };
      });
    },
    // Monte Carlo: the workbook's own runs. Each run sets MC_RUN and the run's random numbers, as Excel's data
    // table does, and recalculates what depends on them. Returns a promise of {npv: Float64Array, stats}.
    monteCarlo(opts) {
      opts = opts || {};
      if (!fresh) eng.calc();
      const U = uniforms(), k = MC.cols, n = Math.min(opts.runs || MC.runs, MC.runs);
      const npv = new Float64Array(n), mine = v, pins = P;
      const chunk = opts.chunk || 250;
      let cancelled = false;
      const step = from => {
        V = mine;
        const to = Math.min(n, from + chunk);
        for (let r = from; r < to; r++) {
          for (let j = 0; j < k; j++) if (MC.u[j] >= 0) mine[MC.u[j]] = U[r * k + j];
          mine[MC.run] = r + 1;
          calcRun(pins);
          const x = mine[MC.npv];
          npv[r] = typeof x === 'number' ? x : NaN;
        }
        return to;
      };
      const finish = () => { V = mine; mine[MC.run] = 0; for (let j = 0; j < k; j++) if (MC.u[j] >= 0) mine[MC.u[j]] = 0.5; calcRun(pins); };
      const promise = new Promise((resolve, reject) => {
        const loop = from => {
          if (cancelled || mine !== v) { finish(); reject(new Error('cancelled')); return; }
          const to = step(from);
          if (opts.onProgress) opts.onProgress(to / n);
          if (to < n) (opts.sync ? loop : (x => setTimeout(() => loop(x), 0)))(to);
          else { finish(); resolve({ npv, stats: summarize(npv) }); }
        };
        loop(0);
      });
      promise.cancel = () => { cancelled = true; };
      return promise;
    },
  };
  return eng;
}

root.AquaModel = { create, summarize, meta: META, cells: CELLS, names: NAMES, runs: MC.runs, _uniforms: uniforms };
