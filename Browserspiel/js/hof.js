// Regeln fuer alles, was auf dem Hof steht: Bauen, Beete, Baeume, Staelle, Werkstuben, Gebiete, Wildnis und Fundstellen.
import { D, S, daten, ware, warenname, melde, sag, jetzt, Uhr, dauer, wahl, ganz, klemme, wuerfle, zaehle, kannZahlen, zahle, verdiene, menge, lege, nimm, Erfahrung, speichereBald, zahl } from './kern.js';
const { floor, round, max, min, random } = Math;
const erlebt = (art, ziel, n) => melde('fortschritt', art, ziel, n);

// ---------------------------------------------------------------- Lage: jedes Gebiet hat ein Feld aus 24 x 24 Kaestchen, 4 x 3 Landstuecke. Reihe 0 liegt vorn (Sueden).
export const KACHEL = 48, FELD = 24, SPALTEN = 4, REIHEN = 3;
export const GEBIETSLAGE = { 9: [0, 0], 6: [1, 0], 3: [2, 0], 12: [3, 0], 7: [0, 1], 1: [1, 1], 2: [2, 1], 8: [3, 1], 10: [0, 2], 4: [1, 2], 5: [2, 2], 11: [3, 2] };
export const mitte = z => ({ x: (GEBIETSLAGE[z][0] - 1.5) * KACHEL, z: (GEBIETSLAGE[z][1] - 1) * KACHEL });
export const weltort = (zone, gx, gy, w = 1, h = 1) => { const m = mitte(zone); return { x: m.x - FELD / 2 + gx + w / 2, y: 0, z: m.z + FELD / 2 - gy - h / 2 }; };
export const kaestchen = (zone, x, z) => { const m = mitte(zone); return [floor(x - m.x + FELD / 2), floor(m.z + FELD / 2 - z)]; };
export const gebietBei = (x, z) => { const a = klemme(floor(x / KACHEL + 2), 0, 3), b = klemme(floor(z / KACHEL + 1.5), 0, 2); return +Object.keys(GEBIETSLAGE).find(k => GEBIETSLAGE[k][0] === a && GEBIETSLAGE[k][1] === b); };
export const imFeld = (gx, gy) => gx >= 0 && gy >= 0 && gx < FELD && gy < FELD;
export const landstueck = (gx, gy) => imFeld(gx, gy) ? floor(gy / 8) * SPALTEN + floor(gx / 6) : -1;
export const landmitte = (zone, p) => weltort(zone, p % SPALTEN * 6, floor(p / SPALTEN) * 8, 6, 8);

// ---------------------------------------------------------------- Katalog
export const Art = { Beet: 'beet', Baum: 'baum', Stall: 'stall', Stube: 'stube', Bau: 'bau', Deko: 'deko', Wild: 'hindernis' };
let katalog = [], kmap = new Map(); export const Katalog = () => katalog; export const bauplan = id => kmap.get(id);
export const FUND = 'obst_fund', SCHWEIN = 'deko_gluecksschwein';
export function katalogBauen() {
  katalog = []; const a = d => katalog.push({ key: d.id, name: '', text: '', season: '', level: 1, cost: 0, stars: 0, w: 1, h: 1, max: 999, charm: 0, buyable: true, flach: false, ...d });
  a({ id: 'plot_1x1', name: 'Kleines Beet', text: 'Ein Feld für vier Früchte. Gibt pro Platz den größten Ertrag.', art: Art.Beet, cost: 10, flach: true });
  a({ id: 'plot_1x2', name: 'Langes Beet', text: 'Zwei Felder, mit einem Handgriff versorgt.', art: Art.Beet, cost: 18, h: 2, flach: true, level: 2 });
  a({ id: 'plot_2x2', name: 'Großes Beet', text: 'Vier Felder auf einmal. Spart Wege und Saatgut.', art: Art.Beet, cost: 34, w: 2, h: 2, flach: true, level: 3 });
  for (const t of D.trees.trees) a({ id: 'baum_' + t.id, key: t.id, name: t.name, text: t.text, art: Art.Baum, level: t.level, cost: t.cost });
  for (const t of D.animals.animals) a({ id: 'stall_' + t.id, key: t.id, name: t.stable, text: t.text, art: Art.Stall, level: t.level, cost: t.cost, w: 3, h: 3, max: 4 });
  for (const w of D.workshops.workshops) { const n = w.id === 'muehle' ? 2 : 3; a({ id: w.id, name: w.name, text: w.text, art: Art.Stube, level: w.level, cost: w.cost, w: n, h: n, max: 1 }); }
  for (const b of D.buildings.buildings) if (!katalog.some(k => k.id === b.id)) a({ id: b.id, name: b.name, text: b.text, art: Art.Bau, level: b.level, cost: b.cost, w: b.w, h: b.h, max: b.max, buyable: b.buyable });
  for (const d of D.decorations.decorations) a({ id: 'deko_' + d.id, key: d.id, name: d.name, text: d.text, art: Art.Deko, level: d.level, cost: d.cost, stars: d.stars, w: d.size, h: d.size, charm: d.charm, season: d.season, buyable: d.season !== 'tag', flach: d.path });
  a({ id: 'obst_unkraut', name: 'Wildes Unkraut', text: 'Zupf, zupf – und schon ist Platz.', art: Art.Wild, cost: 4, buyable: false });
  a({ id: 'obst_stein', name: 'Moosstein', text: 'Schwer, rund und überraschend freundlich.', art: Art.Wild, cost: 10, buyable: false });
  a({ id: 'obst_stumpf', name: 'Alter Baumstumpf', text: 'Hier saß bestimmt schon mancher Zwerg.', art: Art.Wild, cost: 16, buyable: false });
  a({ id: FUND, name: 'Fundstelle', text: 'Hier wächst etwas Gutes, ganz ohne dein Zutun.', art: Art.Wild, buyable: false });
  kmap = new Map(katalog.map(k => [k.id, k]));
}
/** Name des Modells fuer ein Ding in seinem jetzigen Zustand */
export function modellname(d, o) {
  switch (d.art) {
    case Art.Beet: return d.id + (o && (o.watered || Uhr.regen) ? '_wet' : '');
    case Art.Baum: return 'tree_' + d.key + (o && (o.ready === 0 || o.ready > jetzt()) ? '_0' : '_1');
    case Art.Stall: return 'st_' + d.key;
    case Art.Stube: return d.id === 'muehle' ? 'bld_windmill' : d.id;
    case Art.Deko: return 'deco_' + d.key;
    case Art.Bau: if (d.id === 'haus') { const l = o ? o.level : 1; return l >= 3 ? 'bld_haus_3' : l === 2 ? 'bld_farmhouse' : 'bld_haus_1'; }
      if (d.id === 'brunnen') return S && S.repairs.includes('brunnen') ? 'bld_well' : 'bld_well_alt'; return { scheune: 'bld_barn', stand: 'bld_stand', markt: 'bld_market', kompost: 'bld_compost' }[d.id] || 'bld_silo';
    default: return d.id;
  }
}
export const groesse = (d, r) => r % 2 ? [d.h, d.w] : [d.w, d.h];
export const ort = o => { const [w, h] = groesse(bauplan(o.id), o.rotated); return weltort(o.zone, o.gx, o.gy, w, h); };

// ---------------------------------------------------------------- Raster
export const Raster = {
  deckt(o, gx, gy) { const [w, h] = groesse(bauplan(o.id), o.rotated); return gx >= o.gx && gx < o.gx + w && gy >= o.gy && gy < o.gy + h; },
  bei(zone, gx, gy, ohne = -1) { return S.objects.find(o => o.zone === zone && o.uid !== ohne && this.deckt(o, gx, gy)) || null; },
  frei(zone, gx, gy, ohne) { return imFeld(gx, gy) && Gebiet.landFrei(zone, landstueck(gx, gy)) && !this.bei(zone, gx, gy, ohne); },
  passt(d, zone, gx, gy, r, ohne) { const [w, h] = groesse(d, r); for (let x = 0; x < w; x++) for (let y = 0; y < h; y++) if (!this.frei(zone, gx + x, gy + y, ohne)) return false; return true; },
  platz(d, zone, nah) { let best = 1e9, r = null; for (let x = 0; x < FELD; x++) for (let y = 0; y < FELD; y++) { const p = weltort(zone, x, y, d.w, d.h), k = (p.x - nah.x) ** 2 + (p.z - nah.z) ** 2; if (k < best && this.passt(d, zone, x, y, 0)) { best = k; r = [x, y]; } } return r; },
  anzahl: id => S.objects.filter(o => o.id === id).length,
  imLager: id => (S.storage.find(x => x.id === id) || { count: 0 }).count,
  preis(d) { return d.art === Art.Stall ? round(d.cost * (1 + .8 * this.anzahl(d.id))) : d.cost; },
  warumNicht(d) { const l = this.imLager(d.id); if (l) return ''; if (d.level > S.level) return 'Ab Level ' + d.level; if (this.anzahl(d.id) >= d.max) return 'Schon gebaut'; return kannZahlen(this.preis(d), d.stars) ? '' : 'Noch etwas sparen'; },
  stelle(d, zone, gx, gy, r = 0) {
    if (this.warumNicht(d) || !this.passt(d, zone, gx, gy, r)) return null; const o = neuesDing(d.id, zone, gx, gy, r), l = S.storage.find(x => x.id === d.id);
    if (l) { if (--l.count <= 0) S.storage.splice(S.storage.indexOf(l), 1); const i = S.counters.findIndex(c => c.id === 'stufe:' + d.id); if (i >= 0) o.level = max(1, S.counters.splice(i, 1)[0].count); } else zahle(this.preis(d), d.stars);
    if (d.art === Art.Baum) Obst.pflanze(o); if (d.id === 'kompost') o.start = jetzt(); S.objects.push(o); zaehle('build:' + (d.art === Art.Deko ? 'deko' : d.id)); erlebt('build', d.id, 1); melde('hof'); speichereBald(); return o;
  },
  verschiebe(o, zone, gx, gy, r) { if (!this.passt(bauplan(o.id), zone, gx, gy, r, o.uid)) return false; Object.assign(o, { zone, gx, gy, rotated: r }); melde('hof'); speichereBald(); return true; },
  warumBleibt(o) { return o.id === 'haus' || o.id === 'brunnen' ? 'Das gehört fest zu deinem Hof. Verschieben kannst du es aber!' : o.crop && Beet.ist(o) ? 'Hier wächst gerade noch etwas.' : o.jobs.length ? 'Hier wird gerade noch gearbeitet.' : o.id.startsWith('stall_') && o.ready > 0 ? 'Die Tiere sind gerade beim Essen.' : ''; },
  weg(o) { S.objects.splice(S.objects.indexOf(o), 1); },
  lagere(o) { const w = this.warumBleibt(o); if (w) { sag(w, 'icon_schloss'); return false; } this.weg(o); let l = S.storage.find(x => x.id === o.id); if (!l) S.storage.push(l = { id: o.id, count: 0 }); l.count++; if (o.level > 1) S.counters.push({ id: 'stufe:' + o.id, count: o.level }); melde('hof'); speichereBald(); return true; },
  wert: d => floor(d.cost / 2),
  verkaufe(o) { const w = this.warumBleibt(o); if (w) { sag(w, 'icon_schloss'); return false; } const d = bauplan(o.id), p = ort(o); this.weg(o); verdiene(this.wert(d), floor(d.stars / 2)); melde('gewonnen', 'taler', this.wert(d), p); melde('hof'); speichereBald(); return true; }
};
export const neuesDing = (id, zone, gx, gy, r = 0) => ({ uid: S.nextUid++, id, zone, gx, gy, level: 1, rotated: r, crop: '', lastCrop: '', start: 0, ready: 0, watered: false, fertilized: false, doubled: false, lastPet: 0, jobs: [] });

// ---------------------------------------------------------------- Beete
export const Beet = {
  ist: o => !!o && o.id.startsWith('plot_'), felder: o => o.id === 'plot_2x2' ? 4 : o.id === 'plot_1x2' ? 2 : 1, saatgut(o) { return o.id === 'plot_2x2' ? 3 : this.felder(o); },
  leer(o) { return this.ist(o) && !o.crop; }, reif(o) { return this.ist(o) && !!o.crop && o.ready <= jetzt(); }, waechst(o) { return this.ist(o) && !!o.crop && o.ready > jetzt(); },
  stufe(o) { if (!o.crop) return -1; const n = jetzt(); if (o.ready <= n) return 3; const t = (n - o.start) / max(1, o.ready - o.start); return t < .2 ? 0 : t < .55 ? 1 : 2; },
  frei: c => c.storyOnly ? S.chapter > 10 || Beet.gebraucht(c.id) : c.level <= S.level, gebraucht: () => false,
  dauer(c, zone) { let s = c.seconds; if (c.magic && (zone === 3 || zone === 6)) s *= .8; if (c.magic && zone === 12) s *= .75; return max(5, round(s)); },
  saee(o, id) {
    const c = daten('pflanze', id); if (!c || !this.leer(o) || !this.frei(c)) return false; let p = c.seedCost * this.saatgut(o); if (id === 'walderdbeere' && !kannZahlen(p)) p = 0;   // Niemand bleibt je stecken
    if (!zahle(p)) { sag('Für diese Samen fehlen noch ein paar Hof-Taler.', 'icon_taler'); return false; }
    o.crop = o.lastCrop = id; o.start = jetzt(); o.ready = o.start + this.dauer(c, o.zone); o.watered = o.fertilized = o.doubled = false; if (Erfahrung.anteil >= 1) S.lastCrop = id; zaehle('plant', this.felder(o)); erlebt('plant', id, 1);
    if (!Uhr.fest && Uhr.regen) this.nass(o); melde('ding', o); speichereBald(); return true;
  },
  nass(o) { const c = daten('pflanze', o.crop); if (!c) return; o.watered = true; o.ready = max(jetzt(), o.ready - round(this.dauer(c, o.zone) * .25)); },
  kanne: () => S.repairs.includes('brunnen') ? 60 : 30,
  giesse(o, eigene) {
    if (!this.waechst(o) || o.watered) return false; if (!eigene && S.water <= 0) { S.water = this.kanne(); sag('Du hast frisches Wasser geschöpft.', 'icon_wasser'); } if (!eigene) S.water--;
    const id = o.crop; this.nass(o); zaehle('water'); Erfahrung.dazu(1); erlebt('water', id, 1); melde('geldbeutel'); melde('ding', o); speichereBald(); return true;
  },
  fuelle() { S.water = this.kanne(); melde('geldbeutel'); },
  regen() { for (const o of S.objects) if (this.waechst(o) && !o.watered) { this.nass(o); melde('ding', o); } },
  duenge(o, was) {
    if (!o.crop || menge(was) <= 0) return false; const c = daten('pflanze', o.crop);
    if (was === 'hofmist') { if (!this.waechst(o) || o.fertilized) return false; o.fertilized = true; o.ready = max(jetzt(), o.ready - round(this.dauer(c, o.zone) * .15)); } else if (was === 'feenduenger') { if (!this.waechst(o)) return false; o.ready = jetzt(); } else if (was === 'zaubergiesskanne') { if (o.doubled) return false; o.doubled = true; } else return false;
    nimm(was, 1); melde('ding', o); speichereBald(); return true;
  },
  ertrag(o, c, wurf) {
    let n = c.yieldAmount * (o.id === 'plot_2x2' ? 3 : o.id === 'plot_1x2' ? 1.75 : 1); if (o.zone === 2 && c.berry || o.zone === 7 && !c.berry && !c.magic || c.magic && (o.zone === 3 || o.zone === 6)) n *= 1.15; if (c.magic && o.zone === 12) n *= 1.25; if (o.doubled) n *= 2;
    const g = floor(n + .001); return wurf && random() < n - g ? g + 1 : g;
  },
  ernte(o) {
    if (!this.reif(o)) return false; const c = daten('pflanze', o.crop), id = o.crop; o.crop = ''; if (!c) return false; o.crop = id; const n = this.ertrag(o, c, true), f = this.felder(o), p = ort(o); o.crop = ''; o.start = o.ready = 0; o.watered = o.fertilized = o.doubled = false;
    lege(id, n); melde('gewonnen', id, n, p); Erfahrung.dazu(round(c.ep * (f === 4 ? 3 : f === 2 ? 1.8 : 1)), p); zaehle('harvest', n); erlebt('harvest', id, n); melde('ding', o); speichereBald(); return true;
  }
};

// ---------------------------------------------------------------- Obstbaeume
export const Obst = {
  art: o => daten('baum', o.id.slice(5)), ist: o => o.id.startsWith('baum_'), reif: o => o.ready > 0 && o.ready <= jetzt(), pflanze(o) { o.start = jetzt(); o.ready = o.start + this.art(o).growSeconds; },
  gewachsen(o) { const t = this.art(o), n = jetzt(); return o.ready > n && o.ready - o.start === t.growSeconds ? .55 + .45 * klemme((n - o.start) / t.growSeconds, 0, 1) : 1; },
  ernte(o) { const t = this.art(o); if (!t || !this.reif(o)) return false; const n = wuerfle(t.amount * (o.zone === 2 ? 1.15 : o.zone === 10 ? 1.25 : 1)), p = ort(o); o.start = jetzt(); o.ready = o.start + t.seconds; lege(t.fruit, n); melde('gewonnen', t.fruit, n, p); Erfahrung.dazu(t.ep, p); zaehle('collect', n); erlebt('collect', t.fruit, n); melde('ding', o); speichereBald(); return true; }
};

// ---------------------------------------------------------------- Staelle
export const Stall = {
  art: o => daten('tier', o.id.slice(6)), ist: o => o.id.startsWith('stall_'), hungrig: o => o.ready === 0, fertig: o => o.ready > 0 && o.ready <= jetzt(), futter: o => o.level, ausbau(o) { return this.art(o).cost * (o.level === 1 ? 3 : 7); }, ausbauLevel(o) { return this.art(o).level + o.level * 4; },
  fuettere(o) { const a = this.art(o); if (!this.hungrig(o)) return false; if (!nimm(a.feed, this.futter(o))) { sag('Dafür brauchst du ' + this.futter(o) + 'x ' + warenname(a.feed) + ' aus der Mühle.', 'item_' + a.feed); return false; } o.start = jetzt(); o.ready = o.start + a.seconds; zaehle('feed'); Erfahrung.dazu(2, ort(o)); erlebt('feed', a.id, 1); melde('ding', o); speichereBald(); return true; },
  sammle(o) { if (!this.fertig(o)) return false; const a = this.art(o), n = wuerfle((a.amount + o.level - 1) * (o.zone === 5 || o.zone === 11 ? 1.2 : 1)), p = ort(o); o.start = o.ready = 0; lege(a.product, n); lege('hofmist', 1); melde('gewonnen', a.product, n, p); melde('gewonnen', 'hofmist', 1, p); Erfahrung.dazu(a.ep + floor((o.level - 1) * a.ep / 3), p); zaehle('collect', n); erlebt('collect', a.product, n); melde('ding', o); speichereBald(); return true; },
  streichle(o) { const a = this.art(o), p = ort(o); melde('herzen', p, a.id); if (jetzt() - o.lastPet < 45) return false; o.lastPet = jetzt(); zaehle('pet'); Erfahrung.dazu(2, p); sag(a.petText, 'ani_' + a.id + '_1'); erlebt('pet', a.id, 1); speichereBald(); return true; }
};

// ---------------------------------------------------------------- Werkstuben
export const Stube = {
  plaetze: o => 2 + o.level + (o.id === 'muehle' && S.objects.some(x => x.id === 'silo') ? 2 : 0), tempo: o => (1 + (o.level - 1) * .2) * (o.zone === 9 ? 1.25 : 1), sekunden(o, r) { return max(5, round(r.seconds / this.tempo(o))); }, ausbau: o => daten('stube', o.id).cost * (o.level === 1 ? 3 : 8), ausbauLevel: o => daten('stube', o.id).level + o.level * 5,
  rezepte: id => D.workshops.recipes.filter(r => r.workshop === id), zutatenDa: r => r.ingredients.every(i => menge(i.item) >= i.amount),
  starte(o, r) { if (r.level > S.level) return false; if (o.jobs.length >= this.plaetze(o)) { sag('Hier ist gerade alles belegt.', 'icon_uhr'); return false; } if (!this.zutatenDa(r)) { sag('Dafür fehlen noch Zutaten.', 'icon_scheune'); return false; } for (const i of r.ingredients) nimm(i.item, i.amount); let b = jetzt(); for (const j of o.jobs) b = max(b, j.ready); o.jobs.push({ recipe: r.id, start: b, ready: b + this.sekunden(o, r) }); melde('ding', o); speichereBald(); return true; },
  fertig: o => { const n = jetzt(); return o.jobs.filter(j => j.ready <= n).length; }, arbeitet: o => { const n = jetzt(); return o.jobs.some(j => j.ready > n); },
  hole(o) { const n = jetzt(), p = ort(o); let da = false; for (const j of [...o.jobs]) { if (j.ready > n) continue; o.jobs.splice(o.jobs.indexOf(j), 1); const r = daten('rezept', j.recipe); if (!r) continue; da = true; lege(r.id, r.amount); melde('gewonnen', r.id, r.amount, p); Erfahrung.dazu(r.ep, p); zaehle('craft', r.amount); erlebt('craft', r.id, r.amount); } if (da) { melde('ding', o); speichereBald(); } return da; }
};
export const Kompost = { bereit: o => o.start ? klemme(floor((jetzt() - o.start) / 900), 0, 6) : 0, hole(o) { const n = this.bereit(o); if (!n) return false; o.start = jetzt(); lege('hofmist', n); melde('gewonnen', 'hofmist', n, ort(o)); melde('ding', o); speichereBald(); return true; } };

// ---------------------------------------------------------------- Ausbauten
export const Ausbau = {
  naechster(o) {
    if (o.level >= 3) return null; let f; if (o.id === 'haus') { const u = D.buildings.upgrades.find(x => x.target === 'haus' && x.stage === o.level + 1); if (!u) return null; f = { name: u.name, text: u.text, cost: u.cost, level: u.level }; }
    else if (Stall.ist(o)) f = { name: 'Größerer Stall', text: 'Ein Tier mehr und ein Produkt mehr je Runde.', cost: Stall.ausbau(o), level: Stall.ausbauLevel(o) }; else if (daten('stube', o.id)) f = { name: 'Bessere Einrichtung', text: '20 % schneller und ein Platz mehr in der Warteschlange.', cost: Stube.ausbau(o), level: Stube.ausbauLevel(o) }; else return null;
    f.sperre = S.level < f.level ? 'Ab Level ' + f.level : kannZahlen(f.cost) ? '' : 'Es fehlen noch ' + zahl(f.cost - S.taler) + ' Hof-Taler.'; return f;
  },
  kaufe(o) { const f = this.naechster(o); if (!f || f.sperre || !zahle(f.cost)) return false; o.level++; Erfahrung.dazu(20 + f.level * 6, ort(o)); erlebt('upgrade', o.id, 1); melde('ding', o); melde('hof'); speichereBald(); return true; }
};

// ---------------------------------------------------------------- Hindernisse und Fundstellen
export const Wildnis = {
  gefunden: () => {}, braucht: () => false,
  raeume(o) {
    if (o.id === FUND) return Fund.pfluecke(o); const d = bauplan(o.id); if (!d || d.art !== Art.Wild) return false; if (!zahle(d.cost)) { sag('Dafür fehlen noch ' + (d.cost - S.taler) + ' Hof-Taler.', 'icon_taler'); return false; }
    const p = ort(o); Raster.weg(o); Erfahrung.dazu(3 + floor(S.level / 2), p); zaehle('clear'); this.gefunden(1); if (o.id === 'obst_unkraut') { lege('hofmist', 1); melde('gewonnen', 'hofmist', 1, p); } else if (random() < .2) { lege('feenduenger', 1); melde('gewonnen', 'feenduenger', 1, p); } erlebt('clear', o.id, 1); melde('hof'); speichereBald(); return true;
  },
  anzahl: () => S.objects.filter(o => o.id.startsWith('obst_') && o.id !== FUND).length,
  wachse(zone, n) { const l = ['obst_unkraut', 'obst_unkraut', 'obst_stein', 'obst_stumpf']; let f = 0; for (let t = 0; t < n * 60 && f < n; t++) { const x = ganz(0, FELD), y = ganz(0, FELD); if (!Raster.frei(zone, x, y)) continue; S.objects.push(neuesDing(wahl(l), zone, x, y)); f++; } if (f) melde('hof'); return f; },
  sorge(n) { for (const z of S.zones) { const f = n - this.anzahl(); if (f <= 0) return; if (z.open) this.wachse(z.id, f); } }
};
export const Fund = {
  tick() { if (S.level < 3) return; const n = jetzt(); if (!S.nextFind) S.nextFind = n; if (n < S.nextFind) return; const neu = min(3, 1 + floor((n - S.nextFind) / 5400)); S.nextFind = n + 5400; let da = false; for (const z of S.zones) { if (!z.open) continue; const h = S.objects.filter(o => o.zone === z.id && o.id === FUND).length; for (let i = min(neu, 3 - h); i > 0; i--) da = this.wachse(z.id) || da; } if (da) { melde('hof'); speichereBald(); } },
  wachse(zone) { const l = daten('gebiet', zone).finds; if (!l.length) return false; for (let t = 0; t < 80; t++) { const x = ganz(0, FELD), y = ganz(0, FELD); if (!Raster.frei(zone, x, y)) continue; const o = neuesDing(FUND, zone, x, y), w = l.find(i => Wildnis.braucht(i)); o.crop = w && random() < .6 ? w : wahl(l); S.objects.push(o); return true; } return false; },
  menge(zone, id) { const n = klemme(round(70 / max(1, ware(id).price)), 1, 5) * (zone === 8 ? 2 : 1); return Wildnis.braucht(id) ? max(3, n) : n; },
  pfluecke(o) { if (o.id !== FUND || !S.objects.includes(o)) return false; Raster.weg(o); const id = ware(o.crop) ? o.crop : 'klee', n = this.menge(o.zone, id), p = ort(o); lege(id, n); melde('gewonnen', id, n, p); Erfahrung.dazu(4 + floor(S.level / 2), p); zaehle('forage'); erlebt('collect', id, n); melde('hof'); speichereBald(); return true; },
  korb(zone, wert, p) { const l = [...daten('gebiet', zone).finds]; for (let i = 0; i < 3 && l.length; i++) { const id = l.splice(ganz(0, l.length), 1)[0], n = klemme(round(wert * .1 / ware(id).price), 3, 15); lege(id, n); melde('gewonnen', id, n, { x: p.x + (i - 1) * 1.3, y: .3, z: p.z }); } }
};

// ---------------------------------------------------------------- Gebiete
export const Gebiet = {
  stand: z => S.zones.find(x => x.id === z), offen(z) { const s = this.stand(z); return !!s && s.open; }, landFrei(z, p) { const s = this.stand(z); return p >= 0 && !!s && s.open && s.freeParcels.includes(p); },
  landpreis(z) { const c = daten('gebiet', z).parcelCost * 1.28 ** max(0, this.stand(z).freeParcels.length - 3); return c < 200 ? round(c / 5) * 5 : round(c / 50) * 50; }, landlevel(z) { return daten('gebiet', z).parcelLevel + max(0, this.stand(z).freeParcels.length - 3); },
  beruehrt(z, p) { return this.stand(z).freeParcels.some(f => Math.abs(f % 4 - p % 4) + Math.abs(floor(f / 4) - floor(p / 4)) === 1); },
  warumLandNicht(z, p) { return !this.beruehrt(z, p) ? 'Erst das Land gleich neben deinem freilegen.' : S.level < this.landlevel(z) ? 'Ab Level ' + this.landlevel(z) : kannZahlen(this.landpreis(z)) ? '' : 'Es fehlen noch ' + zahl(this.landpreis(z) - S.taler) + ' Hof-Taler.'; },
  legeFrei(z, p) { const s = this.stand(z); if (!s || !s.open || p < 0 || s.freeParcels.includes(p) || this.warumLandNicht(z, p)) return false; const c = this.landpreis(z); zahle(c); s.freeParcels.push(p); const m = landmitte(z, p); Fund.korb(z, c, m); zaehle('land'); Erfahrung.dazu(10 + S.level * 2, m); Wildnis.gefunden(3); Wildnis.wachse(z, 2); melde('land', z, p); erlebt('land', '', 1); melde('hof'); speichereBald(); return true; },
  warumZu(z) { const d = daten('gebiet', z); return S.level < d.level ? 'Ab Level ' + d.level : S.chapter < d.chapter ? 'Erst geht die Geschichte weiter.' : z === 2 && !S.repairs.includes('bruecke') ? 'Zuerst muss die Holzbrücke repariert werden.' : d.needs > 1 && !this.offen(d.needs) ? 'Zuerst: ' + daten('gebiet', d.needs).name : kannZahlen(d.cost) ? '' : 'Es fehlen noch ' + zahl(d.cost - S.taler) + ' Hof-Taler.'; },
  oeffne(z) { if (this.offen(z) || this.warumZu(z)) return false; zahle(daten('gebiet', z).cost); const s = this.stand(z); s.open = true; s.freeParcels = [5, 6, 9]; Wildnis.wachse(z, 6); Erfahrung.dazu(30 + daten('gebiet', z).level * 10); for (let i = 0; i < 3; i++) Fund.wachse(z); erlebt('zone', String(z), 1); melde('offen', z); melde('hof'); speichereBald(); return true; },
  warumKaputt(id) { const d = daten('bau', id); return S.level < d.level ? 'Ab Level ' + d.level : kannZahlen(d.cost) ? '' : 'Es fehlen noch ' + zahl(d.cost - S.taler) + ' Hof-Taler.'; },
  repariere(id) { if (S.repairs.includes(id) || this.warumKaputt(id)) return false; const d = daten('bau', id); zahle(d.cost); S.repairs.push(id); Erfahrung.dazu(15 + d.level * 8); if (id === 'brunnen') Beet.fuelle(); melde('repariert', id); erlebt('repair', id, 1); melde('hof'); speichereBald(); return true; }
};

// ---------------------------------------------------------------- Hof-Charme
export const Charme = {
  wert() { let c = 0; for (const o of S.objects) { const d = bauplan(o.id); if (d && d.charm > 0) c += o.zone === 4 ? d.charm * 2 : d.charm; else if (o.id === 'haus') c += (o.level - 1) * 20; } return c; },
  epStunde() { return round(this.wert() * .35 * (1 + S.level * .05)); },
  tick() { const n = jetzt(); if (!S.nextPassiveEp) { S.nextPassiveEp = n + 600; return; } if (n < S.nextPassiveEp) return; const t = min(72, 1 + floor((n - S.nextPassiveEp) / 600)); S.nextPassiveEp = n + 600; const e = round(this.epStunde() / 6 * t); if (e > 0) Erfahrung.dazu(e); },
  geschenkDa() { return this.wert() >= 20 && jetzt() >= S.nextCharmGift; },
  nimm(p) { if (!this.geschenkDa()) return false; const c = this.wert(); S.nextCharmGift = jetzt() + max(3600, 14400 - c * 12); const t = 15 * S.level + floor(c / 2); verdiene(t); melde('gewonnen', 'taler', t, p); const id = random() < .35 ? 'feenduenger' : random() < .4 ? 'zaubergiesskanne' : 'hofmist', n = id === 'hofmist' ? 4 : 1; lege(id, n); melde('gewonnen', id, n, p); sag('Pünktchen hat dir etwas mitgebracht: ' + n + 'x ' + warenname(id, n) + '!', 'portrait_puenktchen_froehlich'); speichereBald(); return true; }
};
