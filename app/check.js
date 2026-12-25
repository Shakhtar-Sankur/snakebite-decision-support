const E = require('../engine/evidence.json'), {assess} = require('./engine.js');
const cases = JSON.parse(require('fs').readFileSync(0, 'utf8'));
let worst = 0;
for (const [reg, f, h, py] of cases) { for (const [s, p] of assess(E, reg, f, h)) worst = Math.max(worst, Math.abs(p - py[s])); }
console.log('cases', cases.length, 'max |JS - Python| probability difference', worst.toExponential(2));
