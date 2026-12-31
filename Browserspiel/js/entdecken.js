// Draussen im Tal gibt es viel zu finden: besondere Orte, Schatzkisten und jeden Tag neue wilde Fundstellen.
import { S, D, daten, ware, warenname, melde, sag, heute, streu, zahl, lege, verdiene, zaehle, Erfahrung, speichereBald } from './kern.js';
import { Fund } from './hof.js';
import { ORTE, RANDX, RANDZ, gebietBei, wuerfel, GEGEND } from './karte.js';
import { geometrie, setzeModell } from './modelle.js';
const { floor, round, max, min, hypot, abs, PI } = Math;
export const Entdecken = {
  stand() { S.orte ||= []; S.kisten ||= []; if (!S.wild || S.wild.tag !== heute()) S.wild = { tag: heute(), weg: [] }; return S; },
  bekannt(id) { return this.stand().orte.includes(id); },
  /** Schaut nach, ob hier etwas Neues zu entdecken ist */
  schau(p) { this.stand(); for (const o of ORTE) { if (S.orte.includes(o.id) || hypot(p.x - o.x, p.z - o.z) > o.r + 2.5) continue; S.orte.push(o.id); const t = 30 + S.level * 8; verdiene(t); Erfahrung.dazu(10 + S.level * 3); zaehle('ort'); if (S.orte.length === ORTE.length) { verdiene(0, 25); lege('zaubergiesskanne', 5); sag('Du hast jeden Winkel des Tals entdeckt! 25 Sternentaler und 5 Zaubergießkannen für dich!', 'icon_stern'); } melde('entdeckt', o, t); speichereBald(); return o; } return null; },
  truhen() { this.stand(); return ORTE.map((o, i) => ({ id: o.id, o, x: o.x + (i % 2 ? -1 : 1) * o.r * .72, z: o.z + o.r * .42, ry: (i % 2 ? .5 : -.5), offen: S.kisten.includes(o.id) })); },
  oeffne(t) { if (S.kisten.includes(t.id)) return false; S.kisten.push(t.id); const n = 80 + S.level * 22, g = [['feenduenger', 2], ['hofmist', 6], ['zaubergiesskanne', 1], ['fischbrot', 6], ['gluecksklee', 2]][streu(t.id) % 5]; verdiene(n, 2); lege(...g); melde('gewonnen', 'taler', n, t); melde('gewonnen', 'stars', 2, t); melde('gewonnen', ...g, t); zaehle('kiste'); Erfahrung.dazu(12 + S.level * 2, t); sag('In der Schatzkiste lagen ' + zahl(n) + ' Hof-Taler, 2 Sternentaler und ' + g[1] + 'x ' + warenname(...g) + '!', 'icon_geschenk'); melde('hof'); speichereBald(); return true; },
  funde(welt) {
    this.stand(); const m = heute() + ':' + floor(S.level / 5); if (this.merk !== m) {
      this.merk = m; this.liste = []; const r = wuerfel(streu('wild' + heute())); for (let i = 0; i < 4000 && this.liste.length < 150; i++) { const x = (r() * 2 - 1) * (RANDX - 8), z = (r() * 2 - 1) * (RANDZ - 8), w = r(), y = r(); if (!welt.fest || welt.fest[welt.zelle(x, z)] || !welt.wieseFrei(x, z) || welt.gelaende.h(x, z) < .03) continue; const Z = gebietBei(x, z), l = daten('gebiet', Z).finds.filter(id => ware(id).level <= S.level + 3), alt = ['klee', 'walderdbeere', 'kamille', 'himbeere', 'waldpilz', 'haselnuss'].filter(id => ware(id)), id = l.length ? l[floor(w * l.length)] : alt[floor(w * alt.length)]; this.liste.push({ id: 'w' + this.liste.length, ware: id, zone: Z, x, z, ry: y * 6.28 }); }
    } return this.liste.filter(f => !S.wild.weg.includes(f.id));
  },
  pfluecke(f) { if (S.wild.weg.includes(f.id)) return false; S.wild.weg.push(f.id); const n = min(6, Fund.menge(1, f.ware) + 1); lege(f.ware, n); melde('gewonnen', f.ware, n, f); Erfahrung.dazu(4 + floor(S.level / 2), f); zaehle('forage'); melde('fortschritt', 'collect', f.ware, n); melde('hof'); speichereBald(); return true; }
};
/** Eine kleine Schatzkiste aus Holz mit goldenen Beschlaegen */
export function truheBauen() {
  const P = [], N = [], A = [], C = [], I = []; const kiste = (x, y, z, w, h, t, f, art = 0) => { for (const [n, u, v] of [[[1, 0, 0], [0, 1, 0], [0, 0, 1]], [[-1, 0, 0], [0, 0, 1], [0, 1, 0]], [[0, 1, 0], [0, 0, 1], [1, 0, 0]], [[0, 0, 1], [1, 0, 0], [0, 1, 0]], [[0, 0, -1], [0, 1, 0], [1, 0, 0]]]) { const o = P.length / 3, s = [w / 2, h / 2, t / 2]; for (const [a, b] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { for (let k = 0; k < 3; k++) P.push([x, y, z][k] + (n[k] + u[k] * a + v[k] * b) * s[k]); N.push(...n); A.push(art); const d = 1 - .12 * (b < 0 ? 1 : 0); C.push(f[0] * d, f[1] * d, f[2] * d, 255); } I.push(o, o + 1, o + 2, o, o + 2, o + 3); } };
  kiste(0, .13, 0, .62, .26, .40, [168, 104, 58]); const n = 8; for (let i = 0; i < n; i++) { const a = i / n * PI, b = (i + 1) / n * PI, o = P.length / 3; for (const [q, x] of [[a, -.32], [b, -.32], [b, .32], [a, .32]]) { P.push(x, .27 + Math.sin(q) * .17, Math.cos(q) * .21); N.push(0, Math.sin(q), Math.cos(q)); A.push(0); C.push(188, 120, 68, 255); } I.push(o, o + 1, o + 2, o, o + 2, o + 3); for (const x of [-.32, .32]) { const m = P.length / 3; P.push(x, .27, 0, x, .27 + Math.sin(a) * .17, Math.cos(a) * .21, x, .27 + Math.sin(b) * .17, Math.cos(b) * .21); for (let k = 0; k < 3; k++) { N.push(Math.sign(x), 0, 0); A.push(0); C.push(150, 92, 50, 255); } I.push(m, m + 1, m + 2); } }
  const g = [250, 200, 84]; for (const x of [-.22, .22]) { kiste(x, .15, 0, .07, .29, .43, g, 3); for (let i = 0; i < n; i++) { const a = i / n * PI, b = (i + 1) / n * PI, o = P.length / 3; for (const [q, y] of [[a, x - .035], [b, x - .035], [b, x + .035], [a, x + .035]]) { P.push(y, .27 + Math.sin(q) * .185, Math.cos(q) * .225); N.push(0, Math.sin(q), Math.cos(q)); A.push(3); C.push(...g, 255); } I.push(o, o + 1, o + 2, o, o + 2, o + 3); } } kiste(0, .27, .21, .12, .13, .05, g, 3); kiste(0, .25, .24, .03, .05, .01, [70, 44, 26]);
  const f = geometrie(new Float32Array(P), new Float32Array(N), new Uint8Array(A), new Uint8Array(C), new Uint16Array(I)); setzeModell('deco_truhe', f); return f;
}
