// Alle Klaenge werden gerechnet: Harfenmusik, Voegel, Grillen, Regen und jedes Geraeusch.
const R = 22050, { sin, exp, floor, max, min, PI, random, abs } = Math, note = m => 440 * 2 ** ((m - 69) / 12);
const wuerfel = s => () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
function zupf(b, at, f, v, d, rund = true) { const s = floor(at * R), n = floor(d * 3.2 * R), w = 2 * PI * f / R; for (let i = 0; i < n; i++) { let k = s + i; if (k >= b.length) { if (!rund) return; k %= b.length; } const t = i / R, p = w * i; b[k] += (sin(p) + .42 * sin(2 * p) * exp(-t * 3) + .18 * sin(3 * p) * exp(-t * 5) + .07 * sin(5 * p) * exp(-t * 9)) * exp(-t / d) * min(1, i / 60) * v; } }
function flaeche(b, at, l, f, v) { const s = floor(at * R), n = floor(l * R), w = 2 * PI * f / R; for (let i = 0; i < n; i++) b[(s + i) % b.length] += (sin(w * i) + .5 * sin(w * 1.003 * i)) * sin(PI * i / n) * v; }
function ton(b, at, l, f0, f1, v, h = 0) { const s = floor(at * R), n = floor(l * R); let p = 0; for (let i = 0; i < n && s + i < b.length; i++) { const t = i / n; p += 2 * PI * (f0 + (f1 - f0) * t) / R; b[s + i] += (sin(p) + h * sin(2 * p) + h * .6 * sin(3 * p) + h * .4 * sin(5 * p)) * sin(PI * t) * v; } }
function rausch(b, at, l, v, hell, saat) { const r = wuerfel(saat), s = floor(at * R), n = floor(l * R); let t = 0; for (let i = 0; i < n && s + i < b.length; i++) { t += (r() * 2 - 1 - t) * hell; b[s + i] += t * v * sin(PI * i / n); } }
function pegel(b, p) { let m = 1e-4; for (const v of b) m = max(m, abs(v)); for (let i = 0; i < b.length; i++) b[i] *= p / m; return b; }
const leer = s => new Float32Array(floor(s * R)); const atem = () => new Promise(f => setTimeout(f, 0));

/** Zwei nahtlose Stuecke; wird haeppchenweise gerechnet, damit nichts stockt. */
async function musik(menue) {
  const schlag = menue ? .46 : .36, takte = 32, b = leer(takte * 8 * schlag), wurzeln = menue ? [53, 58, 50, 60, 53, 57, 58, 60] : [55, 52, 48, 50, 55, 59, 48, 50], moll = menue ? [0, 0, 1, 0, 0, 1, 0, 0] : [0, 1, 0, 0, 0, 1, 0, 0], leiter = [0, 2, 4, 7, 9, 12, 14, 16, 19, 21], ton0 = menue ? 65 : 67, r = wuerfel(menue ? 11 : 23); let s = 4; const motiv = []; for (let i = 0; i < 8; i++) { s = max(0, min(8, s + floor(r() * 5) - 2)); motiv.push(s); }
  for (let t = 0; t < takte; t++) {
    const teil = floor(t / 8), w = wurzeln[t % 8], drei = moll[t % 8] ? 3 : 4, arp = teil === 2 ? [0, 12, 7, 12 + drei, 12, 19, 12 + drei, 12] : [0, 7, 12, 12 + drei, 19, 12 + drei, 12, 7];
    for (let k = 0; k < 8; k++) {
      const at = (t * 8 + k) * schlag; if (teil !== 2 || k % 2 === 0) zupf(b, at, note(w + arp[k]), .13, .75); if (k === 3) await atem(); if (!(t % 4 !== 3 ? k % 2 === 0 || k === 5 : k === 0 || k === 4) || t < 2) continue; let m = motiv[(k + t * 3) % 8]; if (teil === 1) m = min(9, m + 1); if (teil === 3) m = min(9, 8 - m + 1); if (k === 0 && t % 4 === 0) m = 5; zupf(b, at + r() * .012, note(ton0 + leiter[m] - (teil === 2 ? 12 : 0)), k ? .18 : .24, .95);
    }
    flaeche(b, t * 8 * schlag, 8 * schlag * 1.15, note(w), .035); flaeche(b, t * 8 * schlag, 8 * schlag * 1.15, note(w + 12 + drei), .02); flaeche(b, t * 8 * schlag, 8 * schlag * 1.15, note(w + 19), .02); await atem();
  }
  const d = floor(.29 * R), q = b.slice(), n = b.length; for (let i = 0; i < n; i++) b[i] += q[(i - d + n) % n] * .3 + q[(i - 2 * d + n) % n] * .09; await atem(); return pegel(b, .62);
}
async function natur(art) {
  const b = leer(16), r = wuerfel(art.length * 17); let a = 0, c = 0; for (let i = 0; i < b.length; i++) { a += (r() * 2 - 1 - a) * (art === 'regen' ? .35 : .02); c += (a - c) * .1; const k = min(1, min(i, b.length - i) / (R * .5)); b[i] = (art === 'regen' ? a * .3 : c * (.5 + .4 * sin(2 * PI * i / b.length * 3)) * (art === 'meer' ? 2.2 : 1)) * (.4 + .6 * k); }
  await atem(); if (art === 'tag') for (let k = 0; k < 16; k++) { const at = r() * 14.5, f = 2300 + r() * 1900, n = 2 + floor(r() * 4), v = .05 + r() * .06; for (let i = 0; i < n; i++) ton(b, at + i * .13, .09, f + r() * 600 - 300, f * (r() < .5 ? 1.25 : .8), v); }
  if (art === 'nacht') for (let t = .3; t < 15; t += .9 + r() * .5) for (let j = 0; j < 3; j++) ton(b, t + j * .07, .05, 4100, 4100, .05); return pegel(b, .4);
}
function geraeusch(n) {
  let b; const f = (l, g) => { b = leer(l); g(); }, mal = (k, g) => { for (let i = 0; i < k; i++) g(i); };
  switch (n) {
    case 'plopp': f(.22, () => { ton(b, 0, .09, 320, 760, 1); ton(b, .07, .12, 900, 1250, .35); }); break; case 'wasser': f(.6, () => { mal(9, i => ton(b, i * .055, .06, 700 + i * 97 % 500, 1300 + i * 131 % 700, .5)); rausch(b, 0, .55, .8, .3, 3); }); break; case 'saat': f(.35, () => mal(6, i => rausch(b, i * .05, .05, 1, .6, i + 5))); break;
    case 'tipp': f(.09, () => ton(b, 0, .08, 620, 520, .8, .2)); break; case 'auf': f(.3, () => { ton(b, 0, .12, 420, 640, .6); ton(b, .09, .18, 640, 860, .5); }); break; case 'zu': f(.22, () => ton(b, 0, .2, 640, 380, .6)); break; case 'taler': f(.5, () => { zupf(b, 0, 1568, .7, .1, false); zupf(b, .07, 2093, .7, .14, false); }); break;
    case 'glitzer': f(.9, () => mal(7, i => zupf(b, i * .06, note(84 + [0, 4, 7, 9, 12, 16, 19][i]), .4, .14, false))); break; case 'bauen': f(.45, () => mal(3, i => { ton(b, i * .13, .05, 240, 150, 1, .5); rausch(b, i * .13, .04, .7, .5, i + 1); })); break;
    case 'level': f(2.2, () => [72, 76, 79, 84, 88, 91, 96].forEach((x, i) => { zupf(b, i * .11, note(x), .5, .45, false); zupf(b, i * .11, note(x - 12), .3, .5, false); })); break; case 'quest': f(1.3, () => [67, 72, 76, 79].forEach((x, i) => zupf(b, i * .12, note(x + 12), .5, .35, false))); break;
    case 'seite': f(.3, () => rausch(b, 0, .28, 1, .25, 9)); break; case 'piep': f(.45, () => { ton(b, 0, .09, 2400, 3100, .6); ton(b, .11, .09, 3000, 2500, .6); ton(b, .24, .14, 2500, 3500, .6); }); break; case 'text': f(.04, () => ton(b, 0, .035, 760, 700, .35)); break; case 'schritt': f(.09, () => { rausch(b, 0, .08, 1, .12, 5); ton(b, 0, .05, 130, 80, .3); }); break;
    case 'axt': f(.3, () => { ton(b, 0, .06, 420, 150, 1.1, .5); ton(b, .005, .16, 190, 120, .8, .4); rausch(b, 0, .05, 1, .5, 4); }); break; case 'fels': f(.3, () => { ton(b, 0, .05, 2100, 1500, .6, .5); ton(b, 0, .12, 900, 640, .5, .6); rausch(b, 0, .09, .9, .7, 8); }); break;
    case 'faellt': f(1.7, () => { mal(6, i => ton(b, i * .09 + i * i * .006, .05, 300 - i * 14, 170, .35, .8)); rausch(b, .35, .9, .5, .12, 3); ton(b, 1.18, .34, 92, 44, 1.6, .5); rausch(b, 1.16, .4, 1.1, .16, 5); }); break; case 'schnitt': f(.28, () => { rausch(b, 0, .2, .9, .8, 6); ton(b, .02, .12, 1900, 900, .18); }); break; case 'sprung': f(.2, () => ton(b, 0, .16, 300, 560, .5)); break; case 'gleit': f(.6, () => rausch(b, 0, .55, .6, .25, 7)); break; case 'amboss': f(.9, () => mal(3, i => { ton(b, i * .22, .3, 1250, 1230, .5, .5); ton(b, i * .22, .2, 2510, 2490, .3, .4); rausch(b, i * .22, .03, .7, .8, i + 2); })); break; case 'schuss': f(.4, () => { ton(b, 0, .18, 240, 120, .7, .6); rausch(b, 0, .25, .5, .5, 4); }); break;
    case 'platsch': f(.55, () => { ton(b, 0, .1, 520, 190, .9); rausch(b, .02, .45, 1.1, .35, 6); mal(5, i => ton(b, .12 + i * .06, .06, 800 + i * 137 % 500, 1300, .3)); }); break; case 'rakete': f(.8, () => { ton(b, 0, .7, 500, 1700, .22); rausch(b, 0, .7, .25, .5, 11); }); break; case 'feuerwerk': f(1.4, () => { ton(b, 0, .28, 110, 46, .9, .3); rausch(b, 0, .35, .8, .12, 12); mal(14, i => rausch(b, .25 + i * .07, .03, .35, .8, 20 + i)); }); break; case 'kurbel': f(.3, () => mal(6, i => ton(b, i * .045, .03, 900, 760, .7, .5))); break;
    case 'tier_huhn': f(.6, () => { mal(3, i => ton(b, i * .13, .08, 620, 480, .6, .6)); ton(b, .4, .18, 560, 880, .7, .6); }); break; case 'tier_kuh': f(1.2, () => ton(b, 0, 1.1, 150, 118, .7, .9)); break; case 'tier_ente': f(.55, () => mal(3, i => ton(b, i * .17, .12, 430, 330, .6, 1.1))); break; case 'tier_ziege': case 'tier_schaf': { const h = n === 'tier_ziege' ? 480 : 330; f(.8, () => mal(9, i => ton(b, i * .075, .085, h + i % 2 * 30, h, .6, .9))); break; }
    case 'tier_schwein': f(.5, () => mal(2, i => { rausch(b, i * .2, .16, 1, .12, i + 2); ton(b, i * .2, .16, 120, 170, .5, 1); })); break; case 'tier_eule': f(1.1, () => { ton(b, 0, .3, 380, 350, .7); ton(b, .42, .6, 390, 320, .7); }); break; case 'tier_pony': case 'tier_einhorn': f(.95, () => { mal(8, i => ton(b, i * .1, .11, 900 - i * 65, 820 - i * 65, .5, .7)); if (n === 'tier_einhorn') mal(4, i => zupf(b, i * .09, note(91 + i * 3), .3, .12, false)); }); break;
    case 'tier_biene': f(.8, () => ton(b, 0, .8, 210, 235, .5, .8)); break; case 'tier_hund': f(.6, () => mal(2, i => { ton(b, i * .24, .15, 420, 250, .8, .9); rausch(b, i * .24, .09, .5, .3, i + 4); })); break; case 'tier_katze': f(.9, () => { ton(b, 0, .35, 520, 780, .6, .5); ton(b, .3, .55, 780, 470, .6, .5); }); break; case 'tier_alpaka': case 'tier_reh': f(.7, () => ton(b, 0, .65, 300, 380, .6, .3)); break; case 'tier_schwan': case 'tier_pfau': f(.6, () => { ton(b, 0, .25, 300, 360, .6, .8); ton(b, .3, .25, 360, 300, .5, .8); }); break; case 'tier_robbe': f(.8, () => mal(3, i => ton(b, i * .25, .2, 260, 200, .7, 1.2))); break;
    default: f(.3, () => mal(3, i => ton(b, i * .08, .06, 1500, 1900, .4, .2)));
  }
  return pegel(b, n === 'text' ? .15 : n === 'schritt' ? .12 : .55);
}

let ctx = null, regler = {}, puffer = {}, lautstaerke = { music: .7, nature: .7, sfx: .8 }, lied = null, liedname = '', naturknoten = null, naturname = '', gedaempft = 1, baeckt = {};
const alsPuffer = b => { const p = ctx.createBuffer(1, b.length, R); p.copyToChannel(b, 0); return p; };
const hole = async n => puffer[n] || (baeckt[n] ||= (async () => puffer[n] = alsPuffer(n.startsWith('musik') ? await musik(n === 'musik_menue') : await natur(n.slice(6))))());
const blende = (g, w, s = 1.8) => { const t = ctx.currentTime; g.gain.cancelScheduledValues(t); g.gain.setValueAtTime(g.gain.value, t); g.gain.linearRampToValueAtTime(w, t + s); };
async function wechsle(alt, name, ziel, s) { const p = await hole(name), q = ctx.createBufferSource(), g = ctx.createGain(); q.buffer = p; q.loop = true; g.gain.value = 0; q.connect(g).connect(ziel); q.start(); blende(g, 1, s); if (alt) { blende(alt.g, 0, s); alt.q.stop(ctx.currentTime + s + .1); } return { q, g }; }
export const Klang = {
  /** Erst nach dem ersten Tippen erlaubt */
  an() { if (ctx) { if (ctx.state === 'suspended') ctx.resume(); return; } const A = window.AudioContext || window.webkitAudioContext; if (!A) return; try { ctx = new A(); } catch { return; } for (const k of ['music', 'nature', 'sfx']) { regler[k] = ctx.createGain(); regler[k].connect(ctx.destination); } this.pegel(lautstaerke); if (liedname) { const l = liedname; liedname = ''; this.musik(l); } if (naturname) { const l = naturname; naturname = ''; this.natur(l); } },
  pegel(o) { lautstaerke = { music: o.music, nature: o.nature, sfx: o.sfx }; if (!ctx) return; blende(regler.music, o.music * .5 * gedaempft, .4); blende(regler.nature, o.nature * .4, .3); blende(regler.sfx, o.sfx * .8, .1); },
  leiser(an) { const g = an ? .7 : 1; if (g === gedaempft) return; gedaempft = g; this.pegel(lautstaerke); },
  musik(n) { if (liedname === n) return; liedname = n; if (ctx) wechsle(lied, 'musik_' + n, regler.music, 2.5).then(k => lied = k).catch(() => {}); }, natur(n) { if (naturname === n) return; naturname = n; if (ctx) wechsle(naturknoten, 'natur_' + n, regler.nature, 2.5).then(k => naturknoten = k).catch(() => {}); },
  spiele(n, hoehe = 1, laut = 1) { if (!ctx || lautstaerke.sfx < .01 || ctx.state !== 'running') return; const p = puffer[n] ||= alsPuffer(geraeusch(n)), q = ctx.createBufferSource(), g = ctx.createGain(); q.buffer = p; q.playbackRate.value = hoehe * (.96 + random() * .08); g.gain.value = laut; q.connect(g).connect(regler.sfx); q.start(); },
  pause(p) { if (ctx) p ? ctx.suspend() : ctx.resume(); }, probe: { musik, natur, geraeusch }
};
