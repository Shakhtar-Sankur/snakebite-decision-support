// Same engine as engine.py, for the offline page. Keep the two in step (checked by app/check.js).
const TAU = {local_swelling: 1, abdominal_pain: 1, incoagulable_20wbct: 3, ptosis_paralysis: 4, spontaneous_bleeding: 6, necrosis_blisters: 24, kidney_injury: 24};
const TEMPER = 0.6;
function onset(f, h) { return (!(f in TAU) || h == null) ? 1 : 1 - Math.exp(-Math.max(h, 0) / TAU[f]); }
function assess(E, region, findings, hours) {
  const R = E.regions[region], lp = {};
  for (const s of Object.keys(E.species)) {
    const w = R.w[s] || 0; if (w <= 0) continue;
    let v = Math.log(w);
    for (const [f, present] of Object.entries(findings)) {
      let p = E.features[f].p[s][0];
      if (f === 'ptosis_paralysis' && s === 'russells_viper' && !R.rv_neuro) p = 0.05;
      const q = p * onset(f, hours);
      v += TEMPER * Math.log(present ? q : 1 - q);
    }
    lp[s] = v;
  }
  const m = Math.max(...Object.values(lp)); let z = 0; for (const v of Object.values(lp)) z += Math.exp(v - m);
  return Object.entries(lp).map(([s, v]) => [s, Math.exp(v - m) / z]).sort((a, b) => b[1] - a[1]);
}
if (typeof module !== 'undefined') module.exports = {assess};
