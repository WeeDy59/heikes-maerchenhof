// Baut Menschen aus runden, weichen Formen: Spielfigur, Nachbarn und Helfer. Alles entsteht im Browser, mit Knochen zum Bewegen.
import * as THREE from './three.module.min.js';
import { stoff, geometrie } from './modelle.js';

const { sin, cos, PI, abs, sqrt, max, min, round } = Math;
const K = { matt: 0, laub: 1, glanz: 2, metall: 3, licht: 4, glas: 6 };
export const farbe = h => { const c = new THREE.Color(h); return [c.r, c.g, c.b]; };
const misch = (a, b, t) => [0, 1, 2].map(i => a[i] * (1 - t) + b[i] * t);
export const dunkel = (c, t = .3) => c.map(x => x * (1 - t)), hell = (c, t = .3) => misch(c, [1, .95, .82], t);
const WEISS = farbe('#fffaf0'), ROT = farbe('#d8323a'), GOLD = farbe('#f5b83a'), BRAUN = farbe('#7a4e2c'), AUGE = farbe('#2c1c1c'), BLATT = farbe('#5f9e33'), BLATTH = farbe('#8fc248'), STROH = farbe('#f3d38a');

// Knochen: Name, Elternteil, Drehpunkt (x rechts, y oben, z nach vorn)
const HUEFTE = .25, KOPF = .765;
const KNOCHEN = [['becken', -1, 0, HUEFTE, 0], ['brust', 0, 0, HUEFTE + .06, 0], ['kopf', 1, 0, KOPF - .10, 0], ['armL', 1, -.092, .585, 0], ['unterL', 3, -.092, .48, 0], ['armR', 1, .092, .585, 0], ['unterR', 5, .092, .48, 0],
  ['beinL', 0, -.052, HUEFTE + .02, 0], ['schienL', 7, -.052, .145, 0], ['beinR', 0, .052, HUEFTE + .02, 0], ['schienR', 9, .052, .145, 0], ['augen', 2, 0, KOPF, .14], ['froh', 2, 0, KOPF, .14], ['laecheln', 2, 0, KOPF - .066, .13], ['mund', 2, 0, KOPF - .066, .13], ['zopf', 2, 0, KOPF - .02, -.08], ['fluegelL', 1, -.03, .5, -.07], ['fluegelR', 1, .03, .5, -.07]];
const B = Object.fromEntries(KNOCHEN.map((k, i) => [k[0], i]));

export class Bau {
  constructor() { this.p = []; this.n = []; this.c = []; this.k = []; this.b = []; this.w = []; this.ix = []; this.m = [new THREE.Matrix4()]; this.z = 1; }
  zufall() { this.z = (this.z * 16807) % 2147483647; return this.z / 2147483647; }
  rein(m) { this.m.push(this.m[this.m.length - 1].clone().multiply(m)); return this; }
  raus() { this.m.pop(); }
  /** knochen: Zahl oder Funktion(x,y,z) -> [a, b, Anteil von b] */
  roh(P, F, col, art, knochen, N) { if (typeof col === 'string') col = farbe(col);
    const M = this.m[this.m.length - 1], o = this.p.length / 3, v = new THREE.Vector3(), nm = new THREE.Matrix3().getNormalMatrix(M), W = [];
    const spiegel = M.determinant() < 0;
    for (const q of P) { v.set(q[0], q[1], q[2]).applyMatrix4(M); W.push([v.x, v.y, v.z]); }
    const nn = P.map(() => [0, 0, 0]);
    if (N) N.forEach((q, i) => { v.set(...q).applyMatrix3(nm).normalize(); nn[i] = [v.x, v.y, v.z]; });
    for (const f of F) for (let i = 1; i < f.length - 1; i++) {
      const a = f[0], b = spiegel ? f[i + 1] : f[i], c = spiegel ? f[i] : f[i + 1]; this.ix.push(o + a, o + b, o + c);
      if (!N) { const [A, D, E] = [W[a], W[b], W[c]], u = [D[0] - A[0], D[1] - A[1], D[2] - A[2]], w = [E[0] - A[0], E[1] - A[1], E[2] - A[2]], q = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]; for (const j of [a, b, c]) for (let t = 0; t < 3; t++) nn[j][t] += q[t]; }
    }
    P.forEach((q, i) => {
      const [x, y, z] = W[i], l = Math.hypot(...nn[i]) || 1, n = nn[i].map(t => t / l), cc = Array.isArray(col[0]) ? col[i] : col, schatten = art === K.licht ? 1 : .84 + .16 * min(1, max(0, .5 + .6 * n[1])), kn = typeof knochen === 'function' ? knochen(x, y, z) : [knochen, knochen, 0];
      this.p.push(x, y, z); this.n.push(...n); this.c.push(...cc.map(t => round(sqrt(min(1, max(0, t * schatten))) * 255)), 255); this.k.push(art); this.b.push(kn[0], kn[1], 0, 0); this.w.push(1 - kn[2], kn[2], 0, 0);
    });
  }
  kugel(x, y, z, rx, ry, rz, col, art = 0, kn = 0, n = 6, dreh) {
    const m = max(5, round(n * 1.7)), P = [[0, 1, 0]], F = [];
    for (let i = 1; i < n; i++) for (let q = 0; q < m; q++) { const t = PI * i / n, a = 2 * PI * (q + .5 * (i % 2)) / m; P.push([sin(t) * cos(a), cos(t), sin(t) * sin(a)]); }
    P.push([0, -1, 0]); const e = P.length - 1;
    for (let q = 0; q < m; q++) { F.push([0, 1 + (q + 1) % m, 1 + q], [e, 1 + (n - 2) * m + q, 1 + (n - 2) * m + (q + 1) % m]); for (let i = 0; i < n - 2; i++) F.push([1 + i * m + q, 1 + i * m + (q + 1) % m, 1 + (i + 1) * m + (q + 1) % m, 1 + (i + 1) * m + q]); }
    const M = new THREE.Matrix4().compose(new THREE.Vector3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(...(dreh || [0, 0, 0]))), new THREE.Vector3(rx, ry, rz));
    this.rein(M); this.roh(P, F, col, art, kn, P); this.raus();
  }
  /** Drehkoerper aus (Radius, Hoehe) */
  dreh(prof, col, art, kn, n = 14, deckel = true, tief = 1) {
    const P = [], F = [], L = prof.length;
    for (const [r, h] of prof) for (let i = 0; i < n; i++) { const a = 2 * PI * i / n; P.push([r * cos(a), h, r * sin(a) * tief]); }
    for (let i = 0; i < L - 1; i++) for (let q = 0; q < n; q++) F.push([i * n + q, (i + 1) * n + q, (i + 1) * n + (q + 1) % n, i * n + (q + 1) % n]);
    if (deckel) { const o = [], u = []; for (let q = 0; q < n; q++) { o.push((L - 1) * n + n - 1 - q); u.push(q); } F.push(o, u); }
    this.roh(P, F, col, art, kn);
  }
  schlauch(pts, r0, r1, col, art, kn, n = 6, st = 3) {
    let P = pts.map(p => new THREE.Vector3(...p)); if (P.length > 2 && st > 1) P = new THREE.CatmullRomCurve3(P, false, 'centripetal').getPoints((P.length - 1) * st);
    const V = [], F = [], k = P.length, up = new THREE.Vector3(.13, .97, .21), d = new THREE.Vector3(), X = new THREE.Vector3(), Y = new THREE.Vector3();
    P.forEach((p, i) => { d.subVectors(P[min(i + 1, k - 1)], P[max(i - 1, 0)]).normalize(); X.crossVectors(up, d).normalize(); Y.crossVectors(d, X); const u = i / (k - 1), rl = Array.isArray(r0) ? r0 : [r0, r1], ru = u * (rl.length - 1), ri = min(rl.length - 2, Math.floor(ru)), r = rl[ri] + (rl[ri + 1] - rl[ri]) * (ru - ri); for (let q = 0; q < n; q++) { const a = 2 * PI * q / n; V.push([p.x + (X.x * cos(a) + Y.x * sin(a)) * r, p.y + (X.y * cos(a) + Y.y * sin(a)) * r, p.z + (X.z * cos(a) + Y.z * sin(a)) * r]); } });
    for (let i = 0; i < k - 1; i++) for (let q = 0; q < n; q++) F.push([i * n + q, i * n + (q + 1) % n, (i + 1) * n + (q + 1) % n, (i + 1) * n + q]);
    F.push([...Array(n).keys()].reverse(), [...Array(n).keys()].map(q => (k - 1) * n + q)); this.roh(V, F, col, art, kn);
  }
  blatt(p, d, L, w, col, up = [0, 1, 0], bieg = .25, art = 1, kn = 0) {
    const D = new THREE.Vector3(...d).normalize(), U = new THREE.Vector3(...up), X = new THREE.Vector3().crossVectors(D, U); if (X.length() < .01) X.set(1, 0, 0); X.normalize(); const Z = new THREE.Vector3().crossVectors(X, D);
    const q = (t, k) => [0, 1, 2].map(i => p[i] + D.getComponent(i) * L * t - Z.getComponent(i) * bieg * L * t * t + X.getComponent(i) * k);
    this.roh([q(0, 0), q(.4, -w / 2), q(.4, w / 2), q(.75, -w * .36), q(.75, w * .36), q(1, 0)], [[0, 1, 2], [1, 3, 4, 2], [3, 5, 4]], [dunkel(col, .15), col, col, col, col, hell(col, .1)], art, kn, Array(6).fill([U.x, U.y, U.z]));
  }
  bluete(p, r, col, up, kn, n = 5) {
    const u = new THREE.Vector3(...up).normalize(), a = new THREE.Vector3(.2, .1, .9).cross(u).normalize(), b = new THREE.Vector3().crossVectors(u, a);
    for (let i = 0; i < n; i++) { const t = 2 * PI * i / n; this.blatt(p, [0, 1, 2].map(k => a.getComponent(k) * cos(t) + b.getComponent(k) * sin(t) + u.getComponent(k) * .3), r, r * 1.2, col, u.toArray(), .2, 0, kn); }
    this.kugel(p[0] + u.x * r * .15, p[1] + u.y * r * .15, p[2] + u.z * r * .15, r * .3, r * .3, r * .3, GOLD, 0, kn, 3);
  }
  beere(p, s, kn, col = ROT) { this.kugel(...p, s * .9, s, s * .9, col, 2, kn, 5); for (let q = 0; q < 5; q++) { const a = q * 1.257; this.blatt([p[0], p[1] + s * .85, p[2]], [cos(a), .1, sin(a)], s, s * .6, BLATT, [0, 1, 0], .4, 0, kn); } }
  /** Weiche Vereinigung mehrerer Ellipsoide, von einer Mitte aus gesehen */
  weich(mitte, teile, col, art, kn, n = 14, m = 20, weichheit = 26) {
    const P = [], F = [], C = [], fn = typeof col === 'function';
    const strahl = (dx, dy, dz) => { let s = 0; for (const [x, y, z, a, b, c] of teile) { const ox = (mitte[0] - x) / a, oy = (mitte[1] - y) / b, oz = (mitte[2] - z) / c, ux = dx / a, uy = dy / b, uz = dz / c, A = ux * ux + uy * uy + uz * uz, H = ox * ux + oy * uy + oz * uz, D = H * H - A * (ox * ox + oy * oy + oz * oz - 1); if (D >= 0) { const t = (-H + sqrt(D)) / A; if (t > 0) s += Math.exp(t * weichheit * 4); } } return s > 0 ? Math.log(s) / (weichheit * 4) : .02; };
    for (let i = 0; i <= n; i++) for (let q = 0; q < m; q++) { const t = PI * i / n, a = 2 * PI * q / m, d = [sin(t) * sin(a), cos(t), sin(t) * cos(a)], r = strahl(...d), v = [mitte[0] + d[0] * r, mitte[1] + d[1] * r, mitte[2] + d[2] * r]; P.push(v); if (fn) C.push(col(...v)); }
    for (let i = 0; i < n; i++) for (let q = 0; q < m; q++) F.push(i === 0 ? [q, (i + 1) * m + q, (i + 1) * m + (q + 1) % m] : i === n - 1 ? [i * m + q, (i + 1) * m + q, i * m + (q + 1) % m] : [i * m + q, (i + 1) * m + q, (i + 1) * m + (q + 1) % m, i * m + (q + 1) % m]);
    const M = this.m[this.m.length - 1], vor = this.p.length / 3; this.roh(P, F, fn ? C : col, art, kn); // Naht glaetten: Ecken an den Polen teilen eine Richtung
    for (const i of [0, n]) { const s = [0, 0, 0]; for (let q = 0; q < m; q++) for (let k = 0; k < 3; k++) s[k] += this.n[(vor + i * m + q) * 3 + k]; const l = Math.hypot(...s) || 1; for (let q = 0; q < m; q++) for (let k = 0; k < 3; k++) this.n[(vor + i * m + q) * 3 + k] = s[k] / l; }
  }
  fertig() {
    const g = geometrie(new Float32Array(this.p), new Float32Array(this.n), new Uint8Array(this.k), new Uint8Array(this.c), new Uint16Array(this.ix));
    g.setAttribute('skinIndex', new THREE.BufferAttribute(new Uint8Array(this.b), 4)); g.setAttribute('skinWeight', new THREE.BufferAttribute(new Float32Array(this.w), 4)); return g;
  }
}

// ---------------------------------------------------------------- Aussehen
export const STANDARD = { haut: '#ffd3b2', haar: '#8a5230', frisur: 'bob', augen: '#5f8a4a', kleidung: 'latzhose', oben: '#e2574a', unten: '#4f74a8', schuhe: '#5d9a48', muster: 'keins', bart: 'keiner', hut: 'keiner', hutfarbe: '#5f8f4a', brille: 'keine', extra: 'keins', wimpern: false, sommer: false, groesse: 1, breite: 1, schuerze: '' };
export const HAUT = ['#ffe4d2', '#ffd9bf', '#ffd3b2', '#f7c7a2', '#eeb98c', '#d69a6c', '#c98c62', '#a86c48', '#8a5638', '#663c28'];
export const HAARE = ['#2e2026', '#4a2e30', '#5c3a28', '#8a5230', '#b8743c', '#c4562e', '#d98f45', '#f0c05a', '#f7e2a4', '#b9bcc0', '#f1ebe6', '#f28ab8', '#9a78dc', '#5aa8dc', '#62c08e'];
export const AUGEN = ['#5f8a4a', '#4f86b0', '#7a5636', '#4a2e20', '#7e62c4', '#3fa08e', '#8a8f98', '#c98a2e'];
export const STOFFE = ['#d8323a', '#f0703a', '#ffc93c', '#7fb65a', '#3f8f5a', '#3fa08e', '#5a94c8', '#35507a', '#7e62c4', '#b58af0', '#f28ab8', '#c96a86', '#fff6ea', '#cbb79a', '#8a6a46', '#4a4650'];
export const FRISUREN = { kurz: 'Kurz', wuschel: 'Wuschelkopf', scheitel: 'Seitenscheitel', bob: 'Bob', lang: 'Lang', locken: 'Locken', zoepfe: 'Zöpfe', dutt: 'Dutt', pferdeschwanz: 'Pferdeschwanz', kranz: 'Haarkranz', kahl: 'Glatze' };
export const KLEIDUNG = { latzhose: 'Latzhose', hose: 'Hemd und Hose', weste: 'Weste', rock: 'Bluse und Rock', kleid: 'Kleid', erdbeere: 'Erdbeerkleid', mantel: 'Sternenmantel', blaetter: 'Blätterkleid' };
export const HUETE = { keiner: 'Ohne', stroh: 'Strohhut', muetze: 'Schirmmütze', wolle: 'Bommelmütze', baecker: 'Bäckermütze', kapitaen: 'Kapitänsmütze', zauber: 'Zauberhut', kranz: 'Blumenkranz', tuch: 'Kopftuch', ohren: 'Katzenohren', krone: 'Krönchen' };
export const BAERTE = { keiner: 'Ohne', stoppeln: 'Stoppeln', schnurr: 'Schnurrbart', voll: 'Vollbart' };
export const BRILLEN = { keine: 'Ohne', rund: 'Runde Brille', sonne: 'Sonnenbrille' };
export const MUSTER = { keins: 'Einfarbig', streifen: 'Streifen', punkte: 'Punkte' };
export const EXTRAS = { keins: 'Nichts', schal: 'Schal', rucksack: 'Rucksack', fluegel: 'Feenflügel', blume: 'Blume im Haar' };

const alt = o => {   // Schreibweise der Nachbarn in die des Baukastens umsetzen
  const r = { ...STANDARD, haut: o.skin, haar: o.hair, augen: o.iris, schuhe: o.boots, wimpern: !!o.lash, groesse: o.sc || 1, breite: o.wide || 1, frisur: o.style, hut: o.hat || 'keiner', hutfarbe: o.hatc || '#5f8f4a', brille: o.glasses ? 'rund' : 'keine', muster: o.stripes ? 'streifen' : 'keins', schuerze: o.apron || '', bart: o.beard ? 'voll' : o.stubble ? 'stoppeln' : 'keiner', bartfarbe: o.beard || o.stubble, traeger: o.straps, westenfarbe: o.vest, tuchfarbe: o.shawl };
  if (o.dress) { r.kleidung = o.stars ? 'mantel' : o.leafskirt ? 'blaetter' : 'kleid'; r.oben = r.unten = o.dress; } else { r.kleidung = o.vest ? 'weste' : 'hose'; r.oben = o.shirt; r.unten = o.pants; }
  if (o.wreath) r.hut = 'kranz'; if (o.scarf) { r.hut = 'tuch'; r.hutfarbe = o.scarf; } if (o.wings) r.extra = 'fluegel'; return r;
};
const S = '#ffd3b2', W = '#7a4e2c', E = '#d8323a', H = '#fffaf0';
export const LEUTE = Object.fromEntries(Object.entries({
  fridolin: { skin: '#f7c7a2', hair: '#e9e6e0', style: 'kranz', iris: '#4f86b0', shirt: '#f3ead6', vest: '#8a6a46', pants: '#6d7a56', boots: W, beard: '#f2efe8', hat: 'muetze', hatc: '#8a6a46', glasses: 1 },
  berta: { skin: S, hair: '#d98f45', style: 'dutt', iris: '#7a5636', dress: '#f7c98a', apron: H, boots: '#8a4a3a', wide: 1.22, hat: 'baecker', lash: 1 },
  flora: { skin: '#ffe0c8', hair: '#86cf96', style: 'lang', iris: '#7e62c4', dress: '#b6dc8a', leafskirt: 1, boots: '#8fbf6a', wings: 1, wreath: 1, lash: 1, sc: .92 },
  jonas: { skin: '#eeb98c', hair: '#5c3a28', style: 'kurz', iris: '#6e4a30', shirt: '#5f9a62', pants: '#4f6f98', boots: W, stubble: '#5c3a28', straps: '#a56a42', sc: 1.08 },
  clara: { skin: '#d69a6c', hair: '#4a2e30', style: 'locken', iris: '#5a3a28', dress: '#3f9aa8', apron: '#ffd77a', boots: '#8a4a3a', scarf: '#f57a62', lash: 1 },
  lotte: { skin: S, hair: '#f0c05a', style: 'zoepfe', iris: '#4f9ad0', dress: '#ffcf4a', boots: E, lash: 1, sc: .76 },
  hinnerk: { skin: '#edb48c', hair: '#c9cdd2', style: 'kurz', iris: '#4f86b0', shirt: '#2f4f7e', pants: '#e9e2d0', boots: '#e9b440', beard: '#dfe2e6', hat: 'kapitaen', stripes: 1, sc: 1.04 },
  aurelius: { skin: '#f3cdb0', hair: '#d9d4ea', style: 'lang', iris: '#6a5fb0', dress: '#4a4a9a', stars: 1, boots: '#3a3a6a', beard: '#ece8f6', hat: 'zauber', glasses: 1, sc: 1.05 },
  rosalie: { skin: '#fbd2b8', hair: '#f1ebe6', style: 'dutt', iris: '#5f8a4a', dress: '#c96a86', apron: H, boots: '#7a4a3a', lash: 1, shawl: '#f0dcc0', glasses: 1, sc: .95 },
  knut: { skin: '#f6c5a0', hair: '#c8622e', style: 'kurz', iris: '#4f8a5a', shirt: '#5a94c8', pants: '#6a5238', boots: W, beard: '#cf6c34', straps: '#8a5230', hat: 'muetze', hatc: '#5f8f4a', wide: 1.14, sc: 1.08 },
  frieda: { skin: S, hair: '#8a5230', style: 'zoepfe', iris: '#5f8a4a', dress: '#7fb65a', apron: '#fff0cc', boots: '#a0603a', hat: 'stroh', lash: 1, sc: .98 },
  anton: { skin: '#e8b48c', hair: '#7a7470', style: 'kurz', iris: '#6e4a30', shirt: '#fbf3e2', vest: '#b5523c', pants: '#7a6a4c', boots: W, beard: '#d8d2c8', hat: 'stroh', sc: 1.02 },
  mila: { skin: '#a86c48', hair: '#2e2026', style: 'locken', iris: '#4a2e20', dress: '#ffb84a', apron: H, boots: '#5aa0a8', lash: 1, sc: .92 },
  oskar: { skin: '#fcd0b0', hair: '#e8b850', style: 'kurz', iris: '#4f86b0', shirt: '#e2574a', pants: '#4f6f98', boots: '#8a5a3a', glasses: 1, stripes: 1, straps: '#3f5a80', hat: 'muetze', hatc: '#4f6f98', sc: .9 },
  greta: { skin: '#ffd9bf', hair: '#b8452c', style: 'dutt', iris: '#3f8a6a', dress: '#5a86c8', apron: '#ffe08a', boots: '#7a4a3a', lash: 1, wide: 1.05 },
  bruno: { skin: '#c98c62', hair: '#3a2a26', style: 'kranz', iris: '#4a3426', shirt: '#3fa08e', pants: '#5c5046', boots: '#6a4a38', beard: '#43302a', straps: '#e0a040', wide: 1.2, sc: 1.05 },
  jette: { skin: '#fbd2b0', hair: '#f2cf72', style: 'lang', iris: '#4f9ad0', shirt: '#fff6ea', pants: '#5a7fb8', straps: '#5a7fb8', boots: E, hat: 'stroh', lash: 1 },
  mathilde: { skin: '#fccfae', hair: '#f4efe6', style: 'zoepfe', iris: '#4f9ad0', dress: '#5f9e4a', apron: '#fff4dc', boots: E, lash: 1, shawl: '#e2524a', hat: 'stroh', wide: 1.12, sc: .92 },
  pauline: { skin: '#c98f68', hair: '#3a2430', style: 'lang', iris: '#4a3020', shirt: '#4f86d0', pants: '#3a4f7e', boots: '#8a4a3a', vest: '#ffc93c', hat: 'muetze', hatc: '#ffc93c', lash: 1 },
  enno: { skin: '#f6c79e', hair: '#f3dc9a', style: 'kurz', iris: '#3f9aa8', shirt: '#3f8fc0', pants: '#d8c49a', boots: '#f2c33c', stripes: 1, sc: .8 },
  fiete: { skin: '#e8ac84', hair: '#b9bcc0', style: 'kranz', iris: '#4f86b0', shirt: '#f0bb3a', pants: '#35507a', boots: '#35507a', beard: '#cfd2d4', hat: 'muetze', hatc: '#c8473c', wide: 1.16, sc: 1.02 },
  linnea: { skin: '#ffe4d2', hair: '#f7a8cf', style: 'lang', iris: '#4fa08a', dress: '#c9b2f4', leafskirt: 1, boots: '#b08fe0', wings: 1, wreath: 1, lash: 1, sc: .7 },
  gast1: { skin: '#ffd9bc', hair: '#c4562e', style: 'zoepfe', iris: '#4a8a5a', dress: '#7ab86a', apron: H, boots: W, lash: 1 },
  gast2: { skin: '#9a6242', hair: '#2e2026', style: 'kurz', iris: '#4a2e20', shirt: '#f2a03c', pants: '#5a6a8a', boots: W },
  gast3: { skin: '#f3c8a4', hair: '#3a2a2a', style: 'dutt', iris: '#3a2a26', dress: '#b58af0', boots: '#5a4a6a', lash: 1 }
}).map(([k, v]) => [k, alt(v)]));

/** Baut die Oberflaeche eines Menschen. a: siehe STANDARD */
export function menschForm(a) {
  a = { ...STANDARD, ...a }; const g = new Bau(), wd = a.breite, haut = farbe(a.haut), haar = farbe(a.haar), schuh = farbe(a.schuhe), oben = a.kleidung === 'erdbeere' ? ROT : farbe(a.oben), unten = a.kleidung === 'erdbeere' ? ROT : farbe(a.unten), iris = farbe(a.augen);
  const rock = ['kleid', 'erdbeere', 'mantel', 'blaetter', 'rock'].includes(a.kleidung), lang = a.kleidung === 'mantel', beere = a.kleidung === 'erdbeere', rockfarbe = a.kleidung === 'rock' ? unten : oben;
  // Beine und Schuhe
  for (const q of [-1, 1]) {
    const x = q * .052 * wd, o = q < 0 ? B.beinL : B.beinR, u = o + 1, bein = rock ? haut : unten, dick = rock ? .036 : .046;
    g.schlauch([[x, .30, 0], [x, .15, .004], [x, .055, 0]], dick, dick * .86, bein, 0, (_, y) => [o, u, min(1, max(0, (.185 - y) / .07))], 9, 4);
    g.rein(new THREE.Matrix4().makeTranslation(x, .05, 0));
    g.dreh([[.040, -.02], [.047, .045], [.051, .052], [.051, .075], [.042, .08]], schuh, 0, u, 12); g.kugel(0, -.016, .034, .046, .036, .076, schuh, 0, u, 7); g.dreh([[.046, -.052], [.046, -.040]], dunkel(schuh, .35), 0, u, 12); g.raus();
  }
  // Rock
  const rprof = [[0, .095], [.12, .12], [.32, .15], [.55, .178], [.78, .2], [.95, .215], [1, .212]], rr = t => { for (let i = 1; i < rprof.length; i++) if (t <= rprof[i][0]) { const [p, q] = [rprof[i - 1], rprof[i]]; return p[1] + (q[1] - p[1]) * (t - p[0]) / (q[0] - p[0]); } return .212; };
  const zt = .475, zb = lang ? .10 : .215, rk = (x, y) => { const t = min(1, max(0, (HUEFTE + .10 - y) / .16)); return t > 0 ? [B.becken, x < 0 ? B.beinL : B.beinR, t * (lang ? .75 : .55) * min(1, abs(x) / .06 + .35)] : [B.brust, B.becken, min(1, max(0, (.44 - y) / .1))]; };
  const flaeche = (t, w, k = 1) => { let r = rr(t) * wd * (1 + .05 * t * cos(w * 9)) * k * (lang ? .92 : 1); return [r * cos(w), zt - (zt - zb) * t + .012 * t * cos(w * 9 + 1), r * sin(w) * .95]; };
  if (rock) {
    const n = 36, m = 9, P = [], C = [], F = [], saum = beere || a.schuerze ? WEISS : hell(rockfarbe, .5);
    for (let i = 0; i <= m; i++) for (let k = 0; k < n; k++) { const t = i / m, w = 2 * PI * k / n; P.push(flaeche(t, w)); C.push(i < m ? misch(rockfarbe, dunkel(rockfarbe, .2), .5 - .5 * cos(w * 9)) : saum); }
    for (let i = 0; i < m; i++) for (let k = 0; k < n; k++) F.push([i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k]);
    g.roh(P, F, C, 0, rk);
    if (beere || lang || a.muster === 'punkte') [.18, .36, .54, .72].forEach((t, i) => { const c = [10, 12, 14, 16][i]; for (let k = 0; k < c; k++) { const s = flaeche(t, 2 * PI * (k + .5 * (i % 2)) / c, 1.012); g.kugel(...s, .0095, .014, .0095, a.muster === 'punkte' && !beere ? WEISS : GOLD, lang ? 3 : 0, rk, 3); } });
    if (beere) for (let k = 0; k < 13; k++) { const w = 2 * PI * k / 13; g.bluete(flaeche(.9, w, 1.03), .03, WEISS, [cos(w), .25, sin(w)], rk); }
    if (a.kleidung === 'blaetter') for (let r = 0; r < 3; r++) for (let k = 0; k < 12; k++) { const w = 2 * PI * (k + .5 * r) / 12; g.blatt(flaeche(.12 + .24 * r, w, 1.03), [cos(w) * .35, -1, sin(w) * .35], .13, .075, [hell(rockfarbe, .1), rockfarbe, dunkel(rockfarbe, .15)][(k + r) % 3], [cos(w), .2, sin(w)], -.1, 0, rk); }
    if (a.schuerze) { const P = [], F = []; for (let i = 0; i < 7; i++) for (let k = 0; k < 7; k++) P.push(flaeche(.04 + .8 * i / 6, PI / 2 + (k / 6 - .5) * 1.45, 1.05)); for (let i = 0; i < 6; i++) for (let k = 0; k < 6; k++) F.push([i * 7 + k, i * 7 + k + 1, (i + 1) * 7 + k + 1, (i + 1) * 7 + k]); g.roh(P, F, farbe(a.schuerze), 0, rk); for (const q of [-1, 1]) g.kugel(q * .012, .336, .19 * wd, .017, .018, .008, ROT, 0, rk, 5, [0, 0, q * .6]); g.kugel(0, .322, .188 * wd, .012, .016, .007, ROT, 0, rk, 4); }
    g.rein(new THREE.Matrix4().makeScale(1, 1, .9)); g.dreh([[.099 * wd, .462], [.101 * wd, .487]], beere ? BLATT : dunkel(rockfarbe, .25), 0, B.brust, 18); g.raus();
  }
  // Oberkoerper
  const T = [[0, .52, 0, .088 * wd, .082, .074 * wd], [0, .575, 0, .096 * wd, .052, .066]]; if (!rock) T.push([0, .42, 0, .092 * wd, .085, .080 * wd], [0, .325, 0, .094 * wd, .078, .080 * wd]);
  const latz = a.kleidung === 'latzhose', topf = (x, y, z) => { if (!rock && y < .385) return unten; if (latz && z > .01 && y < .535 && abs(x) < .066 * wd) return unten; if (a.muster === 'streifen' && sin(y * 95) > .1) return WEISS; return oben; };
  g.weich([0, .46, 0], T, topf, 0, (_, y) => [B.brust, B.becken, min(1, max(0, (.37 - y) / .1))], 22, 22, 40);
  if (a.muster === 'punkte' && !rock) for (let i = 0; i < 16; i++) { const w = i * 2.4, y = .42 + .16 * (i / 16), r = .092 * wd; if (!latz || cos(w) < .1) g.kugel(sin(w) * r, y, cos(w) * r * .82, .009, .009, .006, WEISS, 0, B.brust, 3); }
  if (!rock && !latz) { g.rein(new THREE.Matrix4().makeScale(1, 1, .9)); g.dreh([[.098 * wd, .368], [.098 * wd, .392]], BRAUN, 0, B.brust, 18); g.raus(); g.kugel(0, .38, .089 * wd, .018, .014, .008, GOLD, 3, B.brust, 4); }
  if (a.kleidung === 'weste') { const w = farbe(a.westenfarbe || a.unten); for (const q of [-1, 1]) g.kugel(q * .052 * wd, .49, .006, .056 * wd, .117, .083 * wd, a.westenfarbe ? w : dunkel(w, .15), 0, B.brust, 8); for (const y of [.46, .51]) g.kugel(.004, y, .083 * wd, .007, .007, .005, GOLD, 3, B.brust, 3); }
  const tr = a.traeger ? farbe(a.traeger) : latz ? dunkel(unten, .06) : null;
  if (tr) for (const q of [-1, 1]) { g.schlauch([[q * .05, latz ? .50 : .38, .082 * wd], [q * .052, .55, .078 * wd], [q * .055, .612, .04], [q * .05, .605, -.05], [q * .045, .45, -.085 * wd], [q * .04, .38, -.085 * wd]], .013, .013, tr, 0, B.brust, 5, 3); if (latz) g.kugel(q * .05, .525, .088 * wd, .011, .011, .007, GOLD, 3, B.brust, 4); }
  if (latz) g.kugel(0, .455, .088 * wd, .034, .026, .010, dunkel(unten, .14), 0, B.brust, 5);
  if (beere) { for (let k = 0; k < 9; k++) { const w = 2 * PI * k / 9; g.blatt([.035 * cos(w), .622, .03 * sin(w)], [cos(w), -.3, sin(w)], .115, .058, k % 2 ? BLATT : BLATTH, [0, 1, 0], .35, 0, B.brust); } for (const [x, y] of [[-.035, .53], [.035, .53], [0, .50], [-.05, .49], [.05, .49]]) g.kugel(x, y, .079, .007, .011, .006, GOLD, 0, B.brust, 3); }
  if (a.tuchfarbe) g.dreh([[.135, .50], [.14, .52], [.10, .60], [.05, .63]], farbe(a.tuchfarbe), 0, B.brust, 18, false);
  if (a.extra === 'schal') { const c = farbe(a.hutfarbe); g.schlauch([...Array(9)].map((_, i) => { const w = i / 8 * 2 * PI; return [.066 * sin(w), .628 + .006 * cos(w), .060 * cos(w)]; }), .028, .028, c, 0, B.brust, 7, 2); g.schlauch([[.03, .61, .07], [.045, .55, .10], [.04, .47, .105]], .022, .026, c, 0, B.brust, 6, 3); }
  if (a.extra === 'rucksack') { const c = farbe('#b5723c'); g.kugel(0, .47, -.125, .085, .10, .058, c, 0, B.brust, 9); g.kugel(0, .53, -.13, .088, .055, .062, dunkel(c, .2), 0, B.brust, 7); g.kugel(0, .50, -.19, .014, .018, .01, GOLD, 3, B.brust, 4); g.schlauch([[-.09, .585, -.13], [0, .59, -.13], [.09, .585, -.13]], .028, .028, farbe(a.hutfarbe), 0, B.brust, 8, 2); for (const q of [-1, 1]) g.schlauch([[q * .06, .56, -.08], [q * .068, .615, 0], [q * .066, .54, .075], [q * .075, .44, .03]], .012, .012, dunkel(c, .2), 0, B.brust, 5, 3); }
  g.dreh([[.034, .57], [.034, .68]], haut, 0, B.brust, 10);
  // Arme
  for (const q of [-1, 1]) {
    const x = q * .092 * wd, o = q < 0 ? B.armL : B.armR, u = o + 1, kurz = rock && !lang && a.kleidung !== 'rock', aermel = kurz ? haut : a.muster === 'streifen' ? misch(oben, WEISS, .0) : oben;
    g.schlauch([[x, .585, 0], [x, .48, 0], [x, .385, 0]], .032, .025, aermel, 0, (_, y) => [o, u, min(1, max(0, (.505 - y) / .05))], 9, 4); g.kugel(x, .585, 0, kurz ? .05 : .046, kurz ? .047 : .045, .047, beere ? hell(ROT, .06) : oben, 0, o, 7);
    if (!kurz) g.dreh([[.029, .378], [.031, .392], [.029, .404]].map(([r, h]) => [r, h]), dunkel(oben, .18), 0, u, 9, false);
    g.kugel(x, .362, 0, .031, .034, .030, haut, 0, u, 7); g.kugel(x - q * .022, .372, .016, .011, .018, .012, haut, 0, u, 4);
  }
  // Versatz der Schulter bei breiten Leuten
  // Kopf
  g.rein(new THREE.Matrix4().makeTranslation(0, KOPF, 0)); const ko = B.kopf, st = a.frisur, hut = a.hut;
  g.weich([0, -.01, 0], [[0, 0, 0, .158, .150, .148], [0, -.055, .03, .118, .095, .108]], haut, 0, ko, 14, 20, 40);
  for (const q of [-1, 1]) g.kugel(q * .158, -.025, -.005, .024, .034, .018, haut, 0, ko, 6);
  const bed = ['muetze', 'wolle', 'baecker', 'kapitaen', 'tuch', 'zauber', 'stroh'].includes(hut), haube = (extra = [], weg = 0) => g.weich([0, .02, -.05], [[0, .036, -.052, .176, bed ? .140 : .150, .142], [0, .085, 0, .158, bed ? .076 : .09, .140], ...extra], haar, 0, ko, 14, 20, 40);
  const pony = L => L.forEach(([x, y, rz], i) => { if (bed) y = min(y, .075); g.kugel(x, y, .108 - abs(x) * .42, .046, bed ? .042 : .062, .030, hell(haar, i % 2 ? .07 : 0), 0, ko, 7, [-.3, 0, rz]); });
  const lp = [[-.095, .085, -.66], [-.045, .108, -.35], [.012, .112, .07], [.062, .100, .42], [.105, .072, .73]], zopfB = (x, y, z) => [ko, B.zopf, min(1, max(0, (-.02 + KOPF - y) / .12))];
  if (st === 'kurz') { haube(); [-.1, -.05, 0, .05, .1].forEach((x, i) => g.kugel(x, bed ? .065 : .125, .085 - abs(x) * .4, .046, .045, .045, hell(haar, .08 * (i % 2)), 0, ko, 6, [-.35, 0, -x * 5])); }
  if (st === 'wuschel') { haube(); for (let i = 0; i < 26; i++) { const e = .1 + 1.35 * (i / 26), w = i * 2.4, y = sin(e), r = cos(e); if (r * cos(w) > .55 && y < .55 || bed && y > .45) continue; g.kugel(r * sin(w) * .165, .035 + y * .145, -.03 + r * cos(w) * .15, .045, .05, .045, hell(haar, .10 * (i % 3) / 2), 0, ko, 5, [w, i, 0]); } pony([[-.09, .1, -.9], [-.03, .125, .5], [.03, .12, -.4], [.09, .1, .8]]); }
  if (st === 'scheitel') { haube(); [[-.10, .07, -.9], [-.055, .105, -1], [.0, .125, -1.1], [.055, .125, -1.15], [.105, .095, -.5]].forEach(([x, y, rz], i) => g.kugel(x, bed ? min(y, .075) : y, .112 - abs(x) * .42, .034, bed ? .045 : .075, .032, hell(haar, i % 2 * .07), 0, ko, 7, [-.3, 0, rz])); }
  if (st === 'bob') { haube([[0, -.06, -.09, .160, .10, .09], [-.135, -.06, -.03, .045, .10, .06], [.135, -.06, -.03, .045, .10, .06]]); pony(lp); for (const q of [-1, 1]) g.kugel(q * .150, -.06, .012, .034, .092, .058, hell(haar, .04), 0, ko, 7, [0, 0, q * -.08]); }
  if (st === 'lang') { haube([[0, -.10, -.10, .150, .15, .085]]); pony(lp); g.weich([0, -.14, -.10], [[0, -.12, -.10, .150, .17, .07], [0, -.24, -.095, .125, .12, .062]], dunkel(haar, .04), 0, zopfB, 10, 14, 40); for (const q of [-1, 1]) g.kugel(q * .142, -.10, -.02, .040, .135, .055, hell(haar, .04), 0, zopfB, 8); }
  if (st === 'locken') { g.kugel(0, .02, -.04, .16, .155, .14, dunkel(haar, .2), 0, ko, 8); [-.55, -.15, .3, .75, 1.2].forEach(e => { const n = max(4, Math.floor(13 * cos(e))); for (let i = 0; i < n; i++) { const w = 2 * PI * i / n, d = [cos(w) * cos(e), sin(e), sin(w) * cos(e)]; if (d[2] > .45 && d[1] < .52 || bed && d[1] > .5) continue; g.kugel(d[0] * .165, .02 + d[1] * .158, -.03 + d[2] * .155, .060, .060, .060, hell(haar, .06 * (i % 3)), 0, ko, 5); } }); }
  if (st === 'zoepfe') { haube(); pony(lp); for (const q of [-1, 1]) { for (let k = 0; k < 5; k++) g.kugel(q * (.165 + .012 * k), -.05 - .045 * k, -.02, .036 - .003 * k, .032, .034 - .003 * k, hell(haar, .06 * (k % 2)), 0, zopfB, 6); g.kugel(q * .215, -.262, -.02, .022, .022, .022, ROT, 0, zopfB, 5); g.kugel(q * .222, -.30, -.02, .018, .028, .018, haar, 0, zopfB, 5); } }
  if (st === 'dutt') { haube(); pony(lp); if (hut !== 'baecker' && hut !== 'zauber' && hut !== 'muetze') g.kugel(0, hut === 'stroh' ? -.02 : hut === 'keiner' || hut === 'ohren' || hut === 'kranz' || hut === 'krone' ? .195 : .06, hut === 'keiner' || hut === 'ohren' || hut === 'kranz' || hut === 'krone' ? -.06 : -.20, .068, .060, .066, hell(haar, .04), 0, ko, 8); else g.kugel(0, -.03, -.20, .06, .055, .055, hell(haar, .04), 0, ko, 7); }
  if (st === 'pferdeschwanz') { haube(); pony(lp); g.kugel(0, .05, -.195, .03, .034, .022, ROT, 0, ko, 5); g.weich([0, -.05, -.23], [[0, .02, -.215, .055, .06, .05], [0, -.08, -.235, .062, .12, .05], [0, -.20, -.215, .04, .10, .035]], hell(haar, .04), 0, zopfB, 10, 12, 40); }
  if (st === 'kranz') for (let i = 0; i < 13; i++) { const w = -.2 + 3.54 * i / 12; g.kugel(.150 * cos(w), .02 * sin(w * 5), -.04 - .115 * sin(w), .046, .052, .044, haar, 0, ko, 6); }
  // Gesicht
  for (const q of [-1, 1]) {
    const ex = q * .062, ez = .142, au = B.augen;
    g.kugel(ex, 0, ez - .004, .033, .043, .016, WEISS, 0, au, 7); g.kugel(ex, -.002, ez + .006, .026, .036, .012, iris, 0, au, 7); g.kugel(ex, -.002, ez + .012, .0165, .024, .009, AUGE, 0, au, 6); g.kugel(ex + .009, .014, ez + .019, .0088, .0095, .004, [1, 1, 1], 4, au, 4); g.kugel(ex - .008, -.015, ez + .018, .0045, .0045, .003, [1, 1, 1], 4, au, 3);
    g.schlauch([[ex - q * .020, .0415, ez + .010], [ex - q * .004, .0465, ez + .0125], [ex + q * .012, .0445, ez + .0115], [ex + q * .026, .034, ez + .006], [ex + q * .034, .020, ez + .003]], .0032, .0052, dunkel(haar, .6), 0, au, 4, 2);
    if (a.wimpern) { g.schlauch([[ex + q * .031, .026, ez + .004], [ex + q * .047, .033, ez - .003]], .0038, .0014, AUGE, 0, au, 3); g.schlauch([[ex + q * .026, .033, ez + .006], [ex + q * .040, .046, ez - .001]], .0036, .0013, AUGE, 0, au, 3); }
    g.schlauch([[ex - .028, -.008, ez + .002], [ex - .015, .006, ez + .009], [ex, .012, ez + .013], [ex + .015, .006, ez + .009], [ex + .028, -.008, ez + .002]], .0062, .0062, AUGE, 0, B.froh, 5, 2);
    g.schlauch([[ex - .026, .076, ez - .008], [ex, .084, ez - .002], [ex + .026, .076, ez - .010]], .0058, .0045, dunkel(haar, .25), 0, ko, 4, 2);
    g.kugel(q * .098, -.052, .112, .030, .022, .014, misch(haut, farbe('#fb8d84'), .62), 0, ko, 6);
    if (a.sommer) for (const [x, y] of [[.078, -.036], [.095, -.030], [.088, -.048], [.108, -.044]]) g.kugel(q * x, y, .134 - (x - .07) * .75, .0045, .0045, .003, misch(haut, farbe('#a8613c'), .55), 0, ko, 3);
  }
  g.kugel(0, -.030, .158, .013, .010, .011, misch(haut, farbe('#f08a70'), .28), 0, ko, 5);
  const mz = -.066, lippe = farbe('#a4483f'); g.schlauch([[-.034, mz + .012, .142], [-.018, mz - .001, .150], [0, mz - .006, .152], [.018, mz - .001, .150], [.034, mz + .012, .142]], .0052, .0052, lippe, 0, B.laecheln, 5, 2);
  g.kugel(0, mz + .002, .143, .030, .026, .010, farbe('#8e2a34'), 0, B.mund, 6); g.kugel(0, mz - .013, .149, .018, .010, .006, farbe('#f58a8a'), 0, B.mund, 4); g.kugel(0, mz + .018, .148, .022, .007, .005, WEISS, 0, B.mund, 4);
  // Bart
  if (a.bart !== 'keiner') {
    const c = farbe(a.bartfarbe || a.haar);
    if (a.bart === 'voll') { for (let i = 0; i < 9; i++) { const w = PI * i / 8, s = abs(sin(w)); g.kugel(-.118 * cos(w), -.085 - .07 * s * s, .045 + .085 * s, .044, .058, .040, hell(c, .05 * (i % 2)), 0, ko, 6); } g.kugel(0, -.165, .105, .062, .070, .045, c, 0, ko, 7); }
    if (a.bart === 'stoppeln') g.weich([0, -.05, .03], [...Array(9)].map((_, i) => { const w = .1 + (PI - .2) * i / 8, s = abs(sin(w)); return [-.105 * cos(w), -.090 - .055 * s * s, .042 + .074 * s, .036, .036, .029]; }), misch(c, haut, .25), 0, ko, 12, 18, 40);
    if (a.bart !== 'stoppeln') for (const q of [-1, 1]) g.kugel(q * .030, -.050, .158, .036, .016, .016, hell(c, .06), 0, ko, 6, [0, 0, q * -.3]);
  }
  // Brille
  if (a.brille !== 'keine') for (const q of [-1, 1]) {
    g.schlauch([...Array(15)].map((_, i) => { const w = i / 14 * 2 * PI; return [q * .062 + .042 * cos(w), .042 * sin(w), .168 - .012 * abs(cos(w))]; }), .0048, .0048, a.brille === 'sonne' ? AUGE : GOLD, 3, ko, 4, 1);
    if (a.brille === 'sonne') g.kugel(q * .062, 0, .162, .040, .040, .007, farbe('#3a3040'), 2, ko, 7);
    g.schlauch([[q * .102, .004, .156], [q * .150, .006, .07], [q * .162, 0, .0]], .0042, .0042, a.brille === 'sonne' ? AUGE : GOLD, 3, ko, 4, 2); if (q > 0) g.schlauch([[-.02, .004, .168], [0, .010, .172], [.02, .004, .168]], .0048, .0048, a.brille === 'sonne' ? AUGE : GOLD, 3, ko, 4, 2);
  }
  // Kopfbedeckung
  const hf = farbe(a.hutfarbe), neig = (y, z, r) => new THREE.Matrix4().makeTranslation(0, y, z).multiply(new THREE.Matrix4().makeRotationX(r));
  if (hut === 'stroh') { const r = .148; g.rein(neig(.088, -.022, -.16)); g.dreh([[r * 2, 0], [r * 1.95, r * .1], [r, r * .18], [r * .98, r * .55], [r * .8, r * .95], [.001, r * 1.05]], STROH, 0, ko, 22); g.dreh([[r * 1.03, r * .16], [r * 1.02, r * .42]], hf, 0, ko, 22, false); g.raus(); g.bluete([.10, .135, .118], .036, WEISS, [.5, .5, 1], ko); g.bluete([.055, .135, .140], .030, farbe('#f59ab8'), [.2, .6, 1], ko); }
  if (hut === 'muetze') { g.kugel(0, .105, -.02, .194, .108, .19, hf, 0, ko, 10); g.kugel(0, .075, .135, .130, .016, .078, dunkel(hf, .15), 0, ko, 8, [.2, 0, 0]); g.kugel(0, .211, -.02, .018, .018, .018, hf, 0, ko, 4); }
  if (hut === 'wolle') { g.weich([0, .1, -.02], [[0, .10, -.02, .186, .135, .178]], (x, y, z) => sin(Math.atan2(x, z) * 16) > 0 ? hf : dunkel(hf, .14), 0, ko, 12, 40, 40); g.rein(neig(0, -.02, -.1)); g.dreh([[.180, .060], [.192, .075], [.192, .105], [.182, .118]], hell(hf, .45), 0, ko, 22, false); g.raus(); for (let i = 0; i < 9; i++) g.kugel(.028 * sin(i * 2.4), .258 + .02 * cos(i * 1.7), -.03 + .028 * cos(i * 2.4), .03, .03, .03, hell(hf, .55), 0, ko, 4); }
  if (hut === 'baecker') { g.rein(neig(0, -.015, -.06)); g.dreh([[.160, .068], [.162, .125]], WEISS, 0, ko, 20); for (let i = 0; i < 8; i++) { const w = i * PI / 4; g.kugel(.105 * cos(w), .170, .10 * sin(w), .078, .062, .075, WEISS, 0, ko, 7); } g.kugel(0, .195, 0, .12, .06, .115, WEISS, 0, ko, 7); g.raus(); }
  if (hut === 'kapitaen') { g.rein(neig(0, -.015, 0)); g.dreh([[.168, .062], [.170, .115]], farbe('#22385e'), 0, ko, 20); g.raus(); g.kugel(0, .135, 0, .192, .045, .182, WEISS, 0, ko, 9); g.kugel(0, .072, .14, .105, .012, .065, farbe('#22283a'), 2, ko, 7, [.24, 0, 0]); g.bluete([0, .100, .166], .026, GOLD, [0, .1, 1], ko, 6); }
  if (hut === 'zauber') { const c = a.oben && a.kleidung === 'mantel' ? oben : hf; g.rein(neig(0, -.02, -.14)); g.dreh([[.27, .075], [.26, .088], [.160, .10], [.128, .20], [.078, .33], [.032, .45], [.001, .50]], c, 0, ko, 22); g.dreh([[.163, .095], [.154, .127]], GOLD, 0, ko, 22, false); for (const [x, y, z] of [[.06, .20, .118], [-.05, .27, .102], [.01, .36, .074]]) g.bluete([x, y, z], .026, GOLD, [x, .3, 1], ko); g.raus(); }
  if (hut === 'kranz') for (let i = 0; i < 16; i++) { const w = i / 16 * 2 * PI, x = .162 * cos(w), z = -.02 + .154 * sin(w); g.blatt([x, .105, z], [cos(w), .8, sin(w)], .06, .032, BLATT, [0, 1, 0], .2, 0, ko); g.bluete([x * 1.04, .110, z * 1.04], .034, [farbe('#f59ab8'), WEISS, farbe('#9a7bd0'), GOLD][i % 4], [cos(w), .9, sin(w)], ko); }
  if (hut === 'tuch') { g.weich([0, .08, -.04], [[0, .082, -.035, .184, .108, .172]], hf, 0, ko, 12, 20, 40); for (const q of [-1, 1]) g.kugel(q * .045, .02, -.2, .05, .03, .018, hf, 0, ko, 5, [0, 0, q * .5]); for (let i = 0; i < 9; i++) { const w = i * 2.4, e = .3 + .1 * i, d = [cos(w) * cos(e), sin(e), sin(w) * cos(e)]; if (d[2] > -.2) g.bluete([d[0] * .184, .082 + d[1] * .108, -.035 + d[2] * .172], .022, WEISS, d, ko); } }
  if (hut === 'ohren') { const w = [...Array(9)].map((_, i) => { const t = -.15 + (PI + .3) * i / 8; return [.166 * cos(t), .02 + .172 * sin(t), -.01]; }); g.schlauch(w, .009, .009, dunkel(hf, .1), 0, ko, 5, 2); for (const q of [-1, 1]) { g.rein(new THREE.Matrix4().makeTranslation(q * .095, .155, -.005).multiply(new THREE.Matrix4().makeRotationZ(-q * .32)).multiply(new THREE.Matrix4().makeScale(1, 1, .5))); g.dreh([[.055, 0], [.047, .035], [.026, .085], [.003, .125]], hf, 0, ko, 12); g.rein(new THREE.Matrix4().makeTranslation(0, .008, .02)); g.dreh([[.038, 0], [.030, .03], [.014, .07], [.002, .095]], farbe('#f7b1c4'), 0, ko, 10); g.raus(); g.raus(); } }
  if (hut === 'krone') { g.rein(neig(.115, -.02, -.12)); g.dreh([[.105, 0], [.110, .012], [.108, .045]], GOLD, 3, ko, 20, false); for (let i = 0; i < 7; i++) { const w = i / 7 * 2 * PI; g.blatt([.108 * cos(w), .035, .108 * sin(w)], [cos(w) * .15, 1, sin(w) * .15], .065, .062, GOLD, [cos(w), 0, sin(w)], 0, 3, ko); g.kugel(.116 * cos(w), .102, .116 * sin(w), .011, .011, .011, [ROT, farbe('#5aa8dc')][i % 2], 2, ko, 4); } g.raus(); }
  if (a.extra === 'blume' || beere && hut === 'keiner') { g.beere([.128, .078, .078], .030, ko); g.bluete([.100, .108, .105], .036, WEISS, [.6, .5, 1], ko); }
  g.raus();
  if (a.extra === 'fluegel') for (const q of [-1, 1]) { const k = q < 0 ? B.fluegelL : B.fluegelR; g.blatt([q * .03, .52, -.075], [q, .75, -.35], .44, .27, farbe('#c9ecff'), [0, .2, -1], 0, 6, k); g.blatt([q * .03, .48, -.075], [q, -.25, -.35], .30, .20, farbe('#ddd0ff'), [0, .2, -1], 0, 6, k); }
  return g.fertig();
}

// ---------------------------------------------------------------- Werkzeuge in der Hand
const geraete = {};
function geraet(n) {
  if (geraete[n]) return geraete[n]; const g = new Bau();
  if (n === 'kanne') { const c = farbe('#d9824a'); g.rein(new THREE.Matrix4().makeTranslation(0, -.06, .05)); g.dreh([[.055, -.05], [.052, .05], [.055, .055]], c, 3, 0, 14); g.schlauch([[0, -.02, .05], [0, .03, .12], [0, .08, .16]], .013, .010, c, 3, 0, 6); g.rein(new THREE.Matrix4().makeTranslation(0, .078, .158).multiply(new THREE.Matrix4().makeRotationX(.9))); g.dreh([[.010, 0], [.028, .02]], c, 3, 0, 10); g.raus(); g.schlauch([[0, .045, -.05], [0, .05, -.10], [0, -.02, -.09], [0, -.04, -.05]], .009, .009, c, 3, 0, 5); g.raus(); }
  if (n === 'korb') { g.rein(new THREE.Matrix4().makeTranslation(-.07, -.02, .06)); g.dreh([[.07, -.05], [.095, .04], [.09, .045]], farbe('#d9a768'), 0, 0, 16); g.schlauch([[-.09, .03, 0], [-.06, .1, 0], [0, .13, 0], [.06, .1, 0], [.09, .03, 0]], .009, .009, farbe('#b07a45'), 0, 0, 5); for (let i = 0; i < 7; i++) g.beere([.05 * cos(i * 2.4) * (i ? 1 : 0), .06, .05 * sin(i * 2.4) * (i ? 1 : 0)], .03, 0); g.raus(); }
  if (n === 'saat') { g.kugel(0, -.05, .03, .05, .055, .045, farbe('#d8bd8c'), 0, 0, 7); g.dreh([[.02, 0], [.034, .035]], farbe('#d8bd8c'), 0, 0, 10); g.schlauch([[-.022, -.002, .03], [0, -.002, .052], [.022, -.002, .03]], .006, .006, ROT, 0, 0, 4); }
  if (n === 'angel') { g.schlauch([[0, -.05, -.06], [0, .32, .36], [.02, .60, .80]], .014, .005, farbe('#b8803f'), 0, 0, 6, 4); g.schlauch([[0, -.09, -.10], [0, .02, .03]], .020, .020, BRAUN, 0, 0, 6); g.kugel(.02, .06, .06, .022, .022, .016, GOLD, 3, 0, 6); }
  return geraete[n] = g.fertig();
}

// ---------------------------------------------------------------- Mensch: Form, Knochen und Bewegung
export const werkzeugwahl = { axt: 1, hacke: 1, sichel: 1, kanne: 0, angel: 0, gleiter: 1, kescher: 1, bogen: 1 }; let werkzeugholer = () => null; export const holeWerkzeug = f => { werkzeugholer = f; };
const haltung = {   // Arme als [vor, seitlich] in Grad: links, rechts
  steht: { a: [[8, 12], [8, 12]] }, saeen: { a: [[35, 10], [62, 20]], lehn: 9, kopf: 12, geraet: 'saat', hand: 'L', wackel: 14 }, giessen: { a: [[20, 14], [62, 10]], lehn: 8, kopf: 12, geraet: 'kanne', hand: 'R', wackel: 5 }, ernten: { a: [[66, 8], [66, 8]], lehn: 10, kopf: 8, geraet: 'korb', hand: 'R', wackel: 10, mund: 1 },
  streicheln: { a: [[20, 14], [72, 12]], lehn: 15, kopf: 7, froh: 1, wackel: 12 }, jubel: { a: [[170, 28], [170, 28]], mund: 1, froh: 1, huepf: .16 }, angeln: { a: [[40, -6], [58, -4]], geraet: 'angel', hand: 'R', kopf: 6, wackel: 1.5 }, ziehen: { a: [[66, -6], [96, -4]], lehn: -9, geraet: 'angel', hand: 'R', mund: 1, wackel: 5 },
  hacken: { a: [[60, -8], [60, -4]], geraet: 'axt', hand: 'R', hieb: 1, lehn: 4 }, picken: { a: [[60, -8], [60, -4]], geraet: 'hacke', hand: 'R', hieb: 1, lehn: 7 }, maehen: { a: [[30, 16], [70, 10]], geraet: 'sichel', hand: 'R', schwung: 1, lehn: 14, kopf: 8 }, sammeln: { a: [[58, 4], [58, 4]], lehn: 26, kopf: 6, wackel: 12 }, ruetteln: { a: [[86, 2], [86, 2]], lehn: 4, wackel: 16, mund: 1 }, springen: { a: [[60, 40], [60, 40]], mund: 1, beine: 30 }, gleiten: { a: [[172, 10], [172, 10]], geraet: 'gleiter', hand: 'O', lehn: 20, beine: -22, froh: 0 }, klettern: { a: [[150, 6], [150, 6]], kraxel: 1, kopf: -12 },
  fangen: { a: [[20, 12], [80, 8]], geraet: 'kescher', hand: 'R', hieb: 1, lehn: 6 }, zielen: { a: [[88, 26], [92, -10]], geraet: 'bogen', hand: 'R', kopf: 0 }, essen: { a: [[20, 10], [112, -14]], wackel: 10, mund: 1 }, sitzen: { a: [[24, 6], [24, 6]] }, reiten: { a: [[40, 8], [40, 8]] },
  winken: { a: [[8, 12], [158, 26]], mund: 1, froh: 1, wackel: 22, wackelR: 1 }, bauen: { a: [[60, 10], [84, 8]], lehn: 6, wackel: 26 }, reden: { a: [[24, 18], [34, 20]], wackel: 7 }
};
let stoffMensch = null;
export class Mensch extends THREE.Group {
  constructor(aussehen, o = {}) {
    super(); this.innen = new THREE.Group(); this.add(this.innen); this.knochen = []; KNOCHEN.forEach(([n, e, x, y, z]) => { const b = new THREE.Bone(); b.name = n; const q = e < 0 ? [0, 0, 0] : KNOCHEN[e].slice(2); b.position.set(x - q[0], y - q[1], z - q[2]); b.userData.ruhe = b.position.clone(); if (e >= 0) this.knochen[e].add(b); this.knochen.push(b); });
    this.innen.add(this.knochen[0]); this.eigenesMaterial = o.material; this.tempo = 0; this.pose = 'steht'; this.zeit = Math.random() * 9; this.blinzel = 2; this.redet = false; this.stimmung = ''; this.ist = {}; this.setze(aussehen);
  }
  setze(a) {
    this.aussehen = { ...STANDARD, ...a }; const f = menschForm(this.aussehen);
    if (this.netz) { this.innen.remove(this.netz); this.netz.geometry.dispose(); this.netz.skeleton.dispose(); }
    const [, , ...L] = [0, 0]; const wd = this.aussehen.breite; for (const [n, s] of [['armL', -1], ['armR', 1]]) this.knochen[B[n]].userData.ruhe.x = this.knochen[B[n]].position.x = s * .092 * wd; for (const [n, s] of [['beinL', -1], ['beinR', 1]]) this.knochen[B[n]].userData.ruhe.x = this.knochen[B[n]].position.x = s * .052 * wd;
    this.knochen.forEach(b => { b.position.copy(b.userData.ruhe); b.rotation.set(0, 0, 0); b.scale.set(1, 1, 1); }); this.innen.scale.setScalar(1); this.innen.position.set(0, 0, 0);
    const w = this.matrixWorld.clone(), p = this.parent; this.updateMatrixWorld(true);
    this.netz = new THREE.SkinnedMesh(f, this.eigenesMaterial || (stoffMensch ||= stoff())); this.netz.castShadow = true; this.netz.receiveShadow = true; this.netz.frustumCulled = false; this.innen.add(this.netz); this.netz.updateMatrixWorld(true); this.netz.bind(new THREE.Skeleton(this.knochen), this.netz.matrixWorld);
    this.innen.scale.setScalar(this.aussehen.groesse); this.nimm(null);
  }
  nimm(n) { if (n && werkzeugwahl[n] !== undefined) { const st = werkzeugwahl[n]; if (st > 0) { const kn = n + '|' + st; if (this.geraetName === kn && this.geraetNetz) return; if (this.geraetNetz) this.geraetNetz.removeFromParent(); this.geraetName = kn; const m = this.geraetNetz = new THREE.Mesh(werkzeugholer(n, st), stoffMensch || (stoffMensch = stoff())); m.castShadow = true; const o = Object.values(haltung).find(x => x.geraet === n).hand === 'O'; if (o) { m.position.set(0, .36, 0); this.knochen[B.brust].add(m); m.scale.setScalar(1.5); m.position.set(0, .82, .05); } else { m.position.set(0, -.125, 0); if (n === 'kanne') m.rotation.x = 1.15; if (n === 'angel' || n === 'kescher') m.rotation.x = n === 'angel' ? 1 : .25; this.knochen[B.unterR].add(m); } return; } if (!['kanne', 'angel'].includes(n)) n = null; }
    if (this.geraetName === n && this.geraetNetz) return; if (this.geraetNetz) { this.geraetNetz.removeFromParent(); this.geraetNetz = null; } this.geraetName = n; if (!n) return; const h = Object.values(haltung).find(x => x.geraet === n), m = new THREE.Mesh(geraet(n), stoffMensch || (stoffMensch = stoff())); m.castShadow = true; m.position.set(0, -.125, .0); if (n === 'kanne') m.rotation.x = 1.15; if (n === 'korb') m.rotation.x = 1.2; if (n === 'angel') m.rotation.x = 1.0; if (n === 'saat') m.rotation.x = 1; this.knochen[B[h.hand === 'L' ? 'unterL' : 'unterR']].add(m); this.geraetNetz = m; }
  setzePose(p) { if (this.pose === p) return; this.pose = p; this.posenZeit = 0; const h = haltung[p] || haltung.steht; this.nimm(h.geraet || null); }
  /** Wie hoch die Handspitze der Angel gerade ist (Welt) */
  rutenspitze(v) { if (!this.geraetNetz) return this.getWorldPosition(v); return this.geraetNetz.localToWorld(v.set(.02, .60, .80)); }
  bewege(dt) {
    this.zeit += dt; this.posenZeit = (this.posenZeit || 0) + dt; const t = this.zeit, h = haltung[this.pose] || haltung.steht, k = this.knochen, I = this.ist, g = min(1, dt * 11), weich = (n, z) => I[n] = I[n] === undefined ? z : I[n] + (z - I[n]) * g, R = PI / 180;
    this.sitzt = this.pose === 'sitzen'; this.reitet = this.pose === 'reiten'; const lauf = min(1, this.tempo / 1.6), rennt = max(0, min(1, (this.tempo - 2.4) / 2)); this.schritt = (this.schritt || 0) + dt * (5.2 + this.tempo * 2.1) * (this.tempo > .05 ? 1 : 0); const s = sin(this.schritt), schwung = lauf * (30 + rennt * 16);
    const w = h.wackel ? sin(this.posenZeit * (h.wackelR ? 9 : 7)) * h.wackel : 0, atem = sin(t * 1.9), frei = this.pose === 'steht' || this.pose === 'reden';
    let aL = [...h.a[0]], aR = [...h.a[1]]; if (this.tempo > .05 && frei) { aL = [6 - schwung * s, 12]; aR = [6 + schwung * s, 12]; } else { aR[h.wackelR ? 1 : 0] += w; if (h.wackel > 9 || this.pose === 'reden') aL[0] += w * (this.pose === 'reden' ? -.7 : .5); if (this.pose === 'reden') { aL[0] += sin(t * 2.3) * 6; aR[0] += sin(t * 1.7) * 9; } aL[1] += atem * .8; aR[1] += atem * .8; }
    let gs = g; if (h.hieb) { const p = (this.posenZeit / (this.hiebdauer || .62)) % 1, u = p < .42 ? 60 + 95 * sin(p / .42 * PI / 2) : p < .62 ? 155 - 137 * ((p - .42) / .20) ** 1.6 : 18 + 42 * ((p - .62) / .38) ** 2; aR[0] = u; aL[0] = u - 6; gs = min(1, dt * 40); } if (h.kraxel) { const q = sin(t * 6) * (this.tempo > .1 ? 34 : 4); aL[0] += q; aR[0] -= q; }
    const arm = (n, a, q) => { const b = k[B[n]], u = k[B[n] + 1]; b.rotation.x = I[n + 'x'] = I[n + 'x'] === undefined ? -a[0] * R : I[n + 'x'] + (-a[0] * R - I[n + 'x']) * gs; b.rotation.z = weich(n + 'z', q * a[1] * R); u.rotation.x = weich(n + 'u', -(28 + rennt * 40 * (this.tempo > .05 ? 1 : 0)) * R); }; arm('armL', aL, -1); arm('armR', aR, 1);
    const bein = (n, a) => { k[B[n]].rotation.x = weich(n, -a * R); k[B[n] + 1].rotation.x = weich(n + 'k', max(0, -a) * (.9 + rennt * .8) * R + (this.sitzt ? 1.5 : 0)); }; const hu = h.huepf ? abs(sin(this.posenZeit * 7)) : 0;
    if (this.sitzt) { k[B.beinL].rotation.x = k[B.beinR].rotation.x = weich('beinL', -1.45); k[B.beinL + 1].rotation.x = k[B.beinR + 1].rotation.x = weich('beinLk', 1.35); } else if (this.reitet) { k[B.beinL].rotation.x = k[B.beinR].rotation.x = weich('beinL', -.62); k[B.beinL].rotation.z = -1.0; k[B.beinR].rotation.z = 1.0; k[B.beinL + 1].rotation.x = k[B.beinR + 1].rotation.x = weich('beinLk', .75); } else if (h.beine) { bein('beinL', h.beine); bein('beinR', -h.beine * .6); } else if (h.kraxel) { const q = sin(t * 6) * (this.tempo > .1 ? 40 : 0); bein('beinL', 20 + q); bein('beinR', 20 - q); } else { bein('beinL', schwung * s - hu * 24); bein('beinR', -schwung * s + hu * 20); }
    if (!this.reitet && k[B.beinL].rotation.z) k[B.beinL].rotation.z = k[B.beinR].rotation.z = 0; k[0].position.y = weich('huefte', HUEFTE + (this.sitzt ? -.13 : 0)) + hu * (h.huepf || 0) + lauf * abs(cos(this.schritt)) * (.018 + rennt * .02); k[B.becken].rotation.y = lauf * s * .10; k[B.brust].rotation.y = -lauf * s * .14 + (h.schwung ? weich('dreher', .75 * cos(min(1, this.posenZeit / .5) * PI)) : 0);
    k[B.brust].rotation.x = weich('lehn', ((h.lehn || 0) + lauf * 4 + rennt * 8) * R); k[B.brust].scale.setScalar(1 + atem * .006); const kp = k[B.kopf]; kp.rotation.x = weich('kopf', ((h.kopf || 0) - (this.stimmung === 'stolz' ? 5 : 0) + (this.stimmung === 'geruehrt' ? 5 : 0)) * R) + (this.redet ? sin(t * 6.1) * .035 : 0); kp.rotation.y = weich('blick', this.blick || 0) + sin(t * .7) * .05; kp.rotation.z = weich('neige', this.stimmung === 'neugierig' ? .14 : 0) + sin(t * 1.1) * .02;
    this.blinzel -= dt; if (this.blinzel < -.13) this.blinzel = 1.6 + Math.random() * 3.4; const froh = h.froh || this.stimmung === 'froh', zu = froh ? 1 : this.blinzel < 0 ? .92 : 0; k[B.augen].scale.set(1, max(.02, 1 - zu) * (this.stimmung === 'ueberrascht' ? 1.14 : 1), froh ? .02 : 1); k[B.augen].position.z = k[B.augen].userData.ruhe.z - (froh ? .06 : 0); k[B.froh].scale.setScalar(froh ? 1 : .001);
    const auf = h.mund || this.redet || this.stimmung === 'ueberrascht', oeff = this.redet ? .35 + .65 * abs(sin(t * 11) * sin(t * 4.3 + 1)) : this.stimmung === 'ueberrascht' ? .8 : 1; k[B.mund].scale.set(auf ? (this.stimmung === 'ueberrascht' ? .6 : 1) : .001, auf ? oeff : .001, auf ? 1 : .001); k[B.laecheln].scale.setScalar(auf ? .001 : 1);
    k[B.zopf].rotation.x = weich('zopf', lauf * .22 + rennt * .35) + sin(t * 2 + this.schritt) * .03; k[B.zopf].rotation.z = lauf * s * .10; const f = sin(t * (this.tempo > .1 ? 22 : 5)) * .3; k[B.fluegelL].rotation.y = -f; k[B.fluegelR].rotation.y = f;
  }
}
