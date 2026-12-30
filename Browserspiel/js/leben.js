// Regeln fuer alle, die auf dem Hof leben und vorbeikommen: Helfer, Hund und Katze, Kundschaft, Markt, Fische, Geschenke und Glueck.
import { D, S, daten, ware, warenname, sprecher, melde, sag, jetzt, heute, Uhr, still, streu, wahl, ganz, klemme, wuerfle, zahl, zaehle, kannZahlen, zahle, verdiene, menge, lege, nimm, gib, Erfahrung, speichereBald, T } from './kern.js';
import { Beet, Obst, Stall, Fund, FUND, SCHWEIN, ort, Raster } from './hof.js';
const { floor, round, max, min, random, sqrt } = Math;
export const Geschichte = { herstellbar: () => false, bekannt: () => false, herz: () => {}, jahresfest: () => null, spiele: (t, l, f) => f && f() };   // wird von geschichte.js gefuellt

// ---------------------------------------------------------------- Helfer
export const STUNDEN = [2, 8, 24], HOECHST = 72 * 3600, OFFLINE = 90;
export const Helfer = {
  bericht: null, stand: id => S.helpers.find(h => h.id === id), frei: h => S.level >= h.level, eben: s => !s.paused && s.until <= jetzt() && jetzt() - s.until < 43200, jemandFertig() { return S.helpers.some(this.eben); },
  rest: s => !s ? 0 : s.paused ? s.left : max(0, min(HOECHST, s.until - jetzt())), restText(s) { const m = Math.ceil(this.rest(s) / 60), t = m % 60 + ' Min.'; return m < 60 ? t : floor(m / 60) + ' Std.' + (m % 60 ? ' ' + t : ''); }, arbeitet: s => !!s && !s.paused && s.until > jetzt(),
  pause(s) { const l = this.rest(s); s.paused = !s.paused; s.left = l; s.until = jetzt() + l; speichereBald(); melde('helfer'); },
  kann: { saeen: ['Säen', 'icon_saat'], giessen: ['Gießen', 'icon_wasser'], ernten: ['Ernten', 'icon_ernte'], obst: ['Obst pflücken', 'item_apfel'], tiere: ['Tiere füttern und versorgen', 'icon_futter'] },
  lohn(h, p) { const n = STUNDEN[p] * (8 + S.level * 2.2) * h.wage * [1, .9, .8][p], s = n < 300 ? 5 : n < 3000 ? 10 : 50; return max(5, round(n / s) * s); },
  warumNicht(h, p) { if (!this.frei(h)) return 'Ab Level ' + h.level; const s = this.stand(h.id); if (s && this.rest(s) + STUNDEN[p] * 3600 > HOECHST) return 'Bis dahin ist schon alles bezahlt.'; const c = this.lohn(h, p); return kannZahlen(c) ? '' : 'Es fehlen noch ' + zahl(c - S.taler) + ' Hof-Taler.'; },
  bezahle(h, p) { if (this.warumNicht(h, p) || !zahle(this.lohn(h, p))) return false; let s = this.stand(h.id); if (!s) S.helpers.push(s = { id: h.id, until: 0, left: 0, done: 0, paused: false }); s.until = jetzt() + this.rest(s) + STUNDEN[p] * 3600; s.left = 0; s.paused = false; if (!S.helperTick) S.helperTick = jetzt(); speichereBald(); melde('helfer'); return true; },
  saat(o) { for (const id of [S.helperCrop, o.lastCrop, S.lastCrop]) { const c = id && daten('pflanze', id); if (!c || c.storyOnly || !Beet.frei(c)) continue; return kannZahlen(c.seedCost * Beet.saatgut(o)) || id === 'walderdbeere' ? id : null; } return 'walderdbeere'; },
  passt(o, k) { if (k === 'saeen') return Beet.leer(o) && !!this.saat(o); if (k === 'giessen') return Beet.waechst(o) && !o.watered && o.ready - jetzt() > 20; if (k === 'ernten') return Beet.reif(o) && !(daten('pflanze', o.crop) || {}).storyOnly; if (k === 'obst') return o.id === FUND || Obst.ist(o) && Obst.reif(o); return Stall.ist(o) && (Stall.fertig(o) || Stall.hungrig(o) && menge(Stall.art(o).feed) >= Stall.futter(o)); },
  finde(h, zone, vergeben, nah) {
    let best = null, wert = 1e9; for (let i = h.skills.length - 1; i >= 0; i--) { const k = h.skills[i], r = k === 'saeen' ? 40 : k === 'giessen' ? 80 : 0; for (const o of S.objects) { if (zone && o.zone !== zone || vergeben && vergeben.has(o.uid) || !this.passt(o, k)) continue; if (!nah) { if (r < wert) { wert = r; best = { skill: k, ziel: o }; } break; } const p = ort(o), w = r + Math.hypot(p.x - nah.x, p.z - nah.z); if (w < wert) { wert = w; best = { skill: k, ziel: o }; } } } return best;
  },
  nochDa(j) { return S.objects.includes(j.ziel) && this.passt(j.ziel, j.skill); },
  tue(s, j) {
    if (!this.arbeitet(s) || !this.nochDa(j)) return false; const o = j.ziel; let ok; Erfahrung.anteil = .5;
    try { ok = j.skill === 'saeen' ? Beet.saee(o, this.saat(o)) : j.skill === 'giessen' ? Beet.giesse(o, true) : j.skill === 'ernten' ? Beet.ernte(o) : j.skill === 'obst' ? (o.id === FUND ? Fund.pfluecke(o) : Obst.ernte(o)) : Stall.fertig(o) ? Stall.sammle(o) : Stall.fuettere(o); } finally { Erfahrung.anteil = 1; }
    if (ok) { s.done++; zaehle('helper'); melde('fortschritt', 'helper', s.id, 1); } return ok;
  },
  /** Holt nach, was seit dem letzten Mal geschafft wurde. */
  nachholen() {
    const n = jetzt(), von = S.helperTick; S.helperTick = n; if (von <= 0 || n - von < OFFLINE || !S.helpers.some(h => h.until > von && !h.paused)) return null;
    const vorher = new Map(S.inventory.map(i => [i.id, i.count])), taler = S.taler, r = { jobs: 0, saat: 0, ep: 0, dinge: [], wer: [] }, crew = S.helpers.filter(h => h.until > von && !h.paused), wann = crew.map((_, i) => von + OFFLINE + (i + 1) * 7); still.an = Erfahrung.sparen = true; Erfahrung.gespart = 0;
    try {
      for (let g = 0; g < 40000; g++) {
        let k = 0; for (let i = 1; i < crew.length; i++) if (wann[i] < wann[k]) k = i; if (wann[k] > n) break; Uhr.fest = wann[k]; const h = crew[k]; if (!this.arbeitet(h)) { wann[k] = Infinity; continue; }
        const j = this.finde(daten('helfer', h.id), 0, null, null); if (j && this.tue(h, j)) { r.jobs++; if (!r.wer.includes(h.id)) r.wer.push(h.id); wann[k] += OFFLINE; }
        else { const t = wann[k]; let w = Infinity; for (const o of S.objects) if (o.ready > t && o.ready < w) w = o.ready; wann.forEach((x, i) => { if (i !== k && x >= t && x < w) w = x; }); wann[k] = w === Infinity ? w : max(t + 15, w + 1); }
      }
    } finally { Uhr.fest = 0; still.an = Erfahrung.sparen = false; }
    if (!r.jobs) return null; for (const i of S.inventory) { const a = vorher.get(i.id) || 0; if (i.count > a) r.dinge.push({ id: i.id, count: i.count - a }); } r.dinge.sort((a, b) => b.count * ware(b.id).price - a.count * ware(a.id).price); r.saat = max(0, taler - S.taler); r.ep = Erfahrung.gespart; Erfahrung.gespart = 0; Erfahrung.dazu(r.ep);
    for (const e of ['geldbeutel', 'lager', 'auftraege', 'hof']) melde(e); for (const o of S.objects) melde('ding', o); speichereBald(); return this.bericht = r;
  }
};

// ---------------------------------------------------------------- Hund und Katze
export const Haustier = {
  stand: id => S.pets.find(p => p.id === id), name(id) { const s = this.stand(id); return s && s.name || daten('haustier', id).name; },
  tick() { for (const p of D.pets.pets) { if (p.level > S.level || this.stand(p.id)) continue; Geschichte.spiele(p.title, p.lines, () => { if (this.stand(p.id)) return; S.pets.push({ id: p.id, name: p.name, cuddles: 0, home: false, lastPet: 0, lastFind: '' }); Erfahrung.dazu(10 + p.level * 4); sag(p.name + ' wohnt jetzt bei dir!', 'ani_' + p.id + '_1'); melde('haustiere'); speichereBald(); }); return true; } return false; },
  streichle(id, p) {
    const s = this.stand(id), d = daten('haustier', id); if (!s) return; melde('herzen', p, id); const name = this.name(id);
    if (s.lastFind !== heute()) { s.lastFind = heute(); const w = random() < .3 ? 'feenduenger' : random() < .5 ? 'hofmist' : Angeln.frei() ? 'fischbrot' : 'hofmist', n = w === 'feenduenger' ? 1 : 3, t = 10 + S.level * 6; lege(w, n); verdiene(t); melde('gewonnen', w, n, p); melde('gewonnen', 'taler', t, p); sag(d.find.replace('{0}', name) + ' ' + n + 'x ' + warenname(w, n), 'item_' + w); }
    if (jetzt() - s.lastPet < 45) return; s.lastPet = jetzt(); s.cuddles++; zaehle('pet'); melde('fortschritt', 'pet', id, 1); Erfahrung.dazu(2, p); if (s.cuddles % 3 === 1) sag(wahl(d.texts).replace('{0}', name), 'ani_' + id + '_1'); speichereBald();
  }
};

// ---------------------------------------------------------------- Kundschaft am Stand
export const Kunden = {
  offen: () => S.objects.some(o => o.id === 'stand'),
  tick() { if (!this.offen() || S.orders.length >= 4 || jetzt() < S.nextOrder) return; const o = this.neu(); if (!o) return; S.orders.push(o); S.nextOrder = jetzt() + (S.orders.length < 2 ? 40 : 200); melde('bestellungen'); },
  neu() {
    const l = D.items.items.filter(i => i.category !== 'besonderes' && i.category !== 'futter' && i.level >= floor(S.level / 5) && Geschichte.herstellbar(i.id)); if (!l.length) return null; const o = { uid: S.nextUid++, wishes: [], friend: '' }, k = min(l.length, 1 + ganz(0, S.level < 4 ? 1 : S.level < 12 ? 2 : 3)); let w = 0;
    for (let i = 0; i < k; i++) { const d = l.splice(ganz(0, l.length), 1)[0], n = d.category === 'feld' ? ganz(3, 7 + min(8, floor(S.level / 4))) : d.category === 'leckerei' || d.category === 'fisch' ? ganz(1, 3) : ganz(2, 5); o.wishes.push({ id: d.id, count: n }); w += d.price * n; }
    const t = D.customers, f = D.friends.friends.filter(x => Geschichte.bekannt(x.id)); o.greeting = wahl(t.greetings); if (f.length && random() < .3) { o.friend = wahl(f).id; o.customer = sprecher(o.friend); o.look = o.friend; } else { o.customer = wahl(t.names); o.look = /^(Herr|Der|Onkel) /.test(o.customer) ? 'gast2' : streu(o.customer) % 2 ? 'gast3' : 'gast1'; }
    o.taler = round(w * 1.75 + 10 + S.level * 3); o.ep = max(6, round(Erfahrung.wert(S.level) * .035 + w * .05)); return o;
  },
  kann: o => o.wishes.every(w => menge(w.id) >= w.count),
  bediene(o) { if (!this.kann(o) || !S.orders.includes(o)) return null; S.orders.splice(S.orders.indexOf(o), 1); for (const w of o.wishes) nimm(w.id, w.count); verdiene(o.taler); Erfahrung.dazu(o.ep); zaehle('order'); if (o.friend) Geschichte.herz(o.friend); melde('fortschritt', 'order', '', 1); S.nextOrder = min(S.nextOrder, jetzt() + 45); melde('bestellungen'); speichereBald(); return wahl(D.customers.thanks); },
  lehneAb(o) { S.orders.splice(S.orders.indexOf(o), 1); S.nextOrder = jetzt() + 60; melde('bestellungen'); speichereBald(); return wahl(D.customers.goodbyes); }
};

// ---------------------------------------------------------------- Markt
let mTag = '', mLevel = 0, mListe = []; const los = s => streu(heute() + s);
export const Markt = {
  gefragt() { if (mTag === heute() && mLevel === S.level) return mListe; mTag = heute(); mLevel = S.level; mListe = []; const l = D.items.items.filter(i => i.level <= S.level && i.category !== 'besonderes' && i.category !== 'futter' && i.id !== 'goldene_erdbeere' && (i.category !== 'fisch' || Angeln.bekannt(i.id))); for (let k = 0; k < 40 && mListe.length < 3 && l.length; k++) { const id = l[los('markt' + k) % l.length].id; if (!mListe.includes(id)) mListe.push(id); } return mListe; },
  istGefragt(id) { return this.gefragt().includes(id); }, laune(id) { if (this.istGefragt(id)) return 1; const v = los(id) % 31 - 15; return v < -5 ? -1 : v > 5 ? 1 : 0; },
  preis(id) { const d = ware(id); if (!d) return 0; let p = this.istGefragt(id) ? d.price * 1.6 : d.price * (1 + (los(id) % 31 - 15) / 100); if (S.objects.some(o => o.id === 'markt')) p *= 1.1; return max(1, round(p)); },
  verkaufe(id, n) { if (id === 'goldene_erdbeere' || !nimm(id, n)) return false; verdiene(this.preis(id) * n); zaehle('sell', n); melde('fortschritt', 'sell', id, n); speichereBald(); return true; }
};

// ---------------------------------------------------------------- Angeln
export const Angeln = {
  frei: () => S.level >= 4, stand: id => S.fish.find(f => f.id === id), bekannt(id) { return !!this.stand(id); }, brot: () => menge('fischbrot'), brotpreis: () => 40 + S.level * 3, dunkel: () => Uhr.phase === 'nacht' || Uhr.phase === 'abend',
  platz: z => z === 1 || z === 8 || z === 10 ? 'bach' : z === 4 ? (S.repairs.includes('quelle') ? 'bach' : '') : z === 5 ? 'see' : z === 11 ? 'meer' : '',
  kaufe() { if (!zahle(this.brotpreis())) return false; lege('fischbrot', 10); speichereBald(); return true; }, willkommen() { if (S.fishingKnown) return false; S.fishingKnown = true; lege('fischbrot', 12); speichereBald(); return true; },
  beisst(f, p) { return f.spot === p && f.level <= S.level && (!f.time || (f.time === 'nacht') === this.dunkel()); },
  wer(p) { const l = D.fish.fish.filter(f => this.beisst(f, p)), g = f => f.weight * (this.bekannt(f.id) ? 1 : 1.8); let r = random() * l.reduce((s, f) => s + g(f), 0); for (const f of l) { r -= g(f); if (r <= 0) return f; } return l[l.length - 1]; },
  lande(f) {
    nimm('fischbrot', 1); const c = { fisch: f, cm: round(f.min + (f.max - f.min) * random() ** 1.7), taler: 0, stars: 0, brief: '' }; let s = this.stand(f.id); c.neu = !s; if (!s) S.fish.push(s = { id: f.id, count: 0, best: 0 }); c.rekord = !c.neu && c.cm > s.best; s.count++; s.best = max(s.best, c.cm); const w = ware(f.id); if (w) lege(f.id, 1); else c.stars = c.neu ? 5 : 1; c.ep = 3 + round(sqrt(w ? w.price : 400) * (c.neu ? 3 : 1)); if (c.neu) c.taler = 20 + f.level * 8;
    if (S.fishLetters < D.fish.letters.length && this.frei() && random() < (S.fishLetters ? .07 : .2)) { c.brief = D.fish.letters[S.fishLetters++]; c.taler += 25 + S.level * 5; if (S.fishLetters % 4 === 0) c.stars++; } verdiene(c.taler, c.stars); zaehle('fish'); melde('fortschritt', 'fish', f.id, 1); Erfahrung.dazu(c.ep); speichereBald(); return c;
  }
};

// ---------------------------------------------------------------- Geschenke, Glueck, Erfolge
export const Tagesgeschenk = {
  da: () => S.lastGiftDay !== heute(), platz: () => S.giftIndex % 7, liste: () => [['taler', 40 + 20 * S.level], ['hofmist', 5], ['stars', 1], ['feenduenger', 2], ['taler', 80 + 40 * S.level], ['zaubergiesskanne', 2], ['stars', 3]],
  nimm() { if (!this.da()) return null; const g = this.liste()[this.platz()]; S.lastGiftDay = heute(); S.giftIndex++; gib(...g); speichereBald(); return g; }
};
export const Glueck = {
  bereit: () => jetzt() >= S.nextLuck, warten: () => max(0, S.nextLuck - jetzt()),
  nimm(p) {
    if (!this.bereit()) return false; const r = random(); let g; if (r < .28) g = ['taler', 40 + S.level * 20]; else if (r < .4) g = ['gluecksklee', 2]; else if (r < .54) g = ['feenduenger', 2]; else if (r < .63) g = ['zaubergiesskanne', 1]; else if (r < .71) g = ['stars', 1]; else { const id = wahl(daten('gebiet', wahl(S.zones.filter(z => z.open)).id).finds); g = [id, klemme(floor(140 / max(1, ware(id).price)), 2, 10)]; }
    S.nextLuck = jetzt() + (Geschichte.jahresfest() === 'neujahr' ? 5400 : 10800); gib(...g); melde('gewonnen', ...g, p); zaehle('luck'); sag('Glück gehabt! Im Schweinchen steckte ein Geschenk: ' + zahl(g[1]) + ' ' + warenname(g[0], g[1]), 'deco_gluecksschwein'); speichereBald(); return true;
  }
};
