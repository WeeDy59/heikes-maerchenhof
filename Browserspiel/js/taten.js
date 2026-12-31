// Was die Spielfigur draussen alles tun kann: faellen, abbauen, schneiden, fangen, pirschen, springen, lagern.
import { S, jetzt, sag, melde, hoere, zahl, warenname, menge, nimm, zaehle, daten, T } from './kern.js';
import { Handwerk, WERKZEUGE, ZELT } from './handwerk.js';
import { Koennen, Naturbuch, KOENNEN, Schwung } from './koennen.js';
import { WERKPLATZ, warenform } from './natur.js';
import { Beet, Raster, ort } from './hof.js';
import { Klang } from './klang.js';
import { werkzeugwahl, holeWerkzeug } from './figur.js';
import { werkzeugform } from './werkformen.js';
import { Wildleben } from './wildleben.js';
const { hypot, sin, cos, PI, min, max, random, abs, atan2 } = Math; let Sp = null; const kl = (n, h) => Klang.spiele(n, h);
holeWerkzeug(werkzeugform);
export const Taten = {
  an(s) {
    Sp = s; Sp.wild = new Wildleben(Sp.welt); Sp.wild.istNacht = () => Sp.zeit.nacht > .5; Sp.welt.natur.angekommen = () => { if (jetzt.t !== performance.now() >> 6) { jetzt.t = performance.now() >> 6; Klang.spiele('plopp', 1.1 + random() * .5, .35); } };
    hoere('werk', (id, st) => { this.zeug(); if (id === 'bank') { Sp.welt.werkbankNeu(); const p = WERKPLATZ; for (let i = 0; i < 6; i++) setTimeout(() => { Sp.welt.funken.staub({ x: p.x + random() * 3 - 1.5, y: .3, z: p.z + .3 }, 8); Sp.welt.funken.glitzer({ x: p.x + random() * 3 - 1.5, y: 1, z: p.z }, 10); }, i * 150); } });
    hoere('sprung', a => { if (a === 'ab') kl('sprung', .95 + random() * .1); else if (a === 'auf') { kl('gleit'); this.flugStart = Sp.held.p.y; } else if (a === 'nass') { kl('platsch'); Sp.welt.funken.tropfen({ ...Sp.held.p, y: 0 }, 30); sag('Platsch! Das war erfrischend.', 'portrait_puenktchen_ueberrascht'); } else { Sp.welt.funken.staub(Sp.held.p, 5); if (this.flugStart !== undefined) { if (this.flugStart - Sp.held.p.y > 2.2) { zaehle('gleitflug'); Handwerk.pruefe(); } this.flugStart = undefined; } } }); hoere('puste', () => { sag('Puh, die Puste ist weg! Kurz verschnaufen, dann geht es weiter.', 'portrait_held_ueberrascht'); });
  },
  /** Richtet das Werkzeug in der Hand nach dem Spielstand */
  zeug() { Handwerk.stand(); for (const k in werkzeugwahl) werkzeugwahl[k] = Handwerk.hat(k); const k = Sp.held && Sp.held.k; if (k) { k.nimm(null); } },
  anfang() { this.zeug(); Sp.welt.natur.anfang(); Sp.welt.werkbankNeu(); Sp.welt.lagerNeu(); Sp.wild.leere(); Handwerk.pruefe(); },

  natur(o) {
    const h = Sp.held, m = Handwerk.moeglich(o), N = Sp.welt.natur, F = Sp.welt.funken; if (!o.da) return; if (!m) return sag(o.art === 'baum' ? 'Hier liegen gerade keine losen Äste mehr. Der nächste Baum hilft bestimmt.' : 'Hier liegt gerade nichts Loses mehr. Such dir den nächsten Stein.', o.art === 'baum' ? 'item_holz' : 'item_stein');
    if (m.grund) return h.mach(o, 'steht', .3, () => { kl('nein'); sag(m.grund, o.art === 'baum' ? 'werk_axt_2' : 'werk_hacke_' + (o.sorte === 'sternerz' ? 3 : o.sorte === 'kristall' ? 2 : 1)); });
    const da = y => ({ x: o.x, y: o.y + y, z: o.z });
    if (m.tat === 'ruetteln' || m.tat === 'aufheben') return h.mach(o, m.tat === 'ruetteln' ? 'ruetteln' : 'sammeln', .95, () => { N.schlag(o, h.p); kl(m.tat === 'ruetteln' ? 'schnitt' : 'plopp', .8); if (o.art === 'baum') F.blaetter(da(1.4 * o.g), 14); else F.staub(da(.2), 5); const L = Handwerk.beute(o, m.tat); N.beutel(L, da(o.art === 'baum' ? 1.1 : .3)); this.zeige(L, da(.8)); });
    if (m.tat === 'rupfen') return h.mach(o, Handwerk.hat('sichel') ? 'maehen' : 'sammeln', Handwerk.hat('sichel') ? .5 : .8, () => { if (!o.da) return; const L = Handwerk.beute(o, 'rupfen'); kl('schnitt', .95 + random() * .2); F.blaetter(da(.3), 12); N.weg(o); N.beutel(L, da(.3)); this.zeige(L, da(.6)); Sp.brumm(); });
    const schlag = () => {
      if (!o.da) return; const voll = Handwerk.schlaege(o); if (!o.leben) o.leben = voll; o.leben--; N.schlag(o, h.p); const holz = o.art === 'baum', a = atan2(h.p.x - o.x, h.p.z - o.z), wo = { x: o.x + sin(a) * (o.r + .05), y: o.y + (holz ? .5 : .35), z: o.z + cos(a) * (o.r + .05) }; kl(holz ? 'axt' : 'fels', .92 + random() * .16); Sp.brumm(); F.stoss(wo, 9, { form: 'konfetti', farbe: holz ? (o.zauber ? ['#8fa4e0', '#e6d8ff'] : ['#e6bd84', '#a8703e', '#f3d9a8']) : { kristall: ['#8fe2f4', '#ffffff'], sternerz: ['#ffe07a', '#6a5ac0'], erz: ['#d46f38', '#a59d92'], kohle: ['#3a3638', '#8b8782'] }[o.sorte] || ['#c8c2b8', '#8f8a82'], vy: 1.7, fall: 7, dauer: .6, gross: .07, dreh: 9 }, .8); if (holz) F.blaetter(da(1.7 * o.g), 5);
      this.balken = { o, v: o.leben / voll, t: 2.5 }; if (o.leben > 0) return h.mach(o, holz ? 'hacken' : 'picken', .62, schlag); this.balken = null; this.fertig(o);
      if (holz && Handwerk.hat('axt') > 3) N.nahe(o.x, o.z, 4.2).filter(q => q.art === 'baum' && q !== o).slice(0, 2).forEach((q, i) => setTimeout(() => q.da && this.fertig(q), 260 + i * 260));
    }; h.mach(o, o.art === 'baum' ? 'hacken' : 'picken', .62, schlag);
  },
  fertig(o) {
    const N = Sp.welt.natur, F = Sp.welt.funken, h = Sp.held, da = y => ({ x: o.x, y: o.y + y, z: o.z }); if (o.art === 'baum') { kl('faellt'); const L = Handwerk.beute(o, 'faellen'); N.faelle(o, h.p); const f = N.fallend[N.fallend.length - 1]; const los = () => { const a = f ? f.a : 0, w = d => ({ x: o.x + sin(a) * d, y: o.y + .3, z: o.z + cos(a) * d }); for (const d of [1, 2, 3]) { F.staub(w(d), 7); F.blaetter(w(d), 9); } N.beutel(L, w(1.4)); this.zeige(L, w(1.2)); }; if (f && f.o === o) f.fertig = los; else los(); }
    else { const L = Handwerk.beute(o, 'brechen'); kl('fels', .7); N.weg(o); F.staub(da(.3), 16); if (o.sorte === 'kristall' || o.sorte === 'sternerz') F.glitzer(da(.5), 20); N.beutel(L, da(.4)); this.zeige(L, da(.8)); }
  },
  zeige(L, p) { for (const [id, n] of L) melde('gewonnen', id, n, p); },

  // ------------------------------------------------------------ Ernten und Giessen mit gutem Werkzeug
  runde(o, w, passt) { const p = ort(o); return w ? S.objects.filter(q => q !== o && Beet.ist(q) && q.zone === o.zone && passt(q) && hypot(ort(q).x - p.x, ort(q).z - p.z) <= w + .35) : []; },
  ernte(o) {
    const h = Sp.held, si = Handwerk.hat('sichel'); h.mach(o, si ? 'maehen' : 'ernten', si ? .46 : .6, () => {
      const L = [o, ...this.runde(o, Handwerk.weite('sichel'), Beet.reif.bind(Beet))]; L.forEach((q, i) => { if (!Beet.reif(q)) return; const id = q.crop, p = ort(q), y = Sp.welt.h(p.x, p.z); const form = warenform(id), doppelt = Koennen.glueck('garten') || si > 3 && random() < .12; const vor = menge(id); if (!Beet.ernte(q)) return; const n = menge(id) - vor; if (doppelt) { melde('gewonnen', id, n, p); Beet.extra(id, n); } if (si) zaehle('sichelernte'); Koennen.dazu('garten', 2 + (daten('pflanze', id).level || 1) * .12); Sp.welt.funken.blaetter({ x: p.x, y: .25, z: p.z }, si ? 9 : 6); Sp.welt.natur.sammel(form[0], min(4, n), { x: p.x, y: y + .3, z: p.z }, form[1], i * .04); }); kl(si ? 'schnitt' : 'plopp', .95 + random() * .1); Sp.brumm(); Handwerk.pruefe();
    });
  },
  giesse(o) { const h = Sp.held; h.mach(o, 'giessen', .85, () => { const L = [o, ...this.runde(o, Handwerk.weite('kanne'), q => Beet.waechst(q) && !q.watered)]; let n = 0; for (const q of L) if (Beet.giesse(q)) { n++; const p = ort(q); Sp.welt.funken.tropfen({ x: p.x, y: .3, z: p.z }, 12); } if (n) { Koennen.dazu('garten', n * .6); kl('wasser'); Sp.brumm(); } }); },

  // ------------------------------------------------------------ Fangen und Pirschen
  fange(e) {
    const h = Sp.held; if (!Handwerk.hat('kescher')) return sag('Dafür brauchst du einen Kescher. Den kannst du an der Werkbank bauen.', 'werk_kescher_1'); h.halt(); h.schau(e.x, e.z); h.mach({ x: h.p.x + sin(atan2(e.x - h.p.x, e.z - h.p.z)) * .5, z: h.p.z + cos(atan2(e.x - h.p.x, e.z - h.p.z)) * .5 }, 'fangen', .5, () => {
      kl('gleit', 1.6); const W = Sp.wild, d = hypot(e.x - h.p.x, e.z - h.p.z), weit = 1.55 + Handwerk.hat('kescher') * .2; if (!W.f.includes(e)) return; const ch = e.flucht ? .55 : .97 - e.o.selten * .05; if (d > weit || random() > ch + Koennen.stufe('falter') * .01) { e.flucht = 1.8; const a = atan2(e.x - h.p.x, e.z - h.p.z); e.zx = e.x + sin(a) * 8; e.zz = e.z + cos(a) * 8; e.ruh = 0; return sag('Knapp daneben! ' + e.o.name + ' macht sich davon.', 'falter_' + e.o.id); }
      Sp.szene.remove(e.m); W.f.splice(W.f.indexOf(e), 1); const { neu, t } = Naturbuch.gefangen(e.o); Sp.welt.funken.glitzer({ x: e.x, y: e.y, z: e.z }, 14); melde('gewonnen', 'taler', t, { x: e.x, y: e.y, z: e.z }); kl(neu ? 'level' : 'glitzer'); melde('naturfund', 'falter', e.o, neu); });
  },
  pirsche(e) {
    const h = Sp.held; if (!menge('pfeil')) return sag('Du hast keine Blütenpfeile mehr. An der Werkbank machst du im Nu neue.', 'item_pfeil'); h.halt(); h.schau(e.x, e.z); h.mach({ x: h.p.x + sin(atan2(e.x - h.p.x, e.z - h.p.z)) * .5, z: h.p.z + cos(atan2(e.x - h.p.x, e.z - h.p.z)) * .5 }, 'zielen', .75, () => { if (!nimm('pfeil', 1)) return; kl('schuss'); Sp.brumm(); h.schau(e.x, e.z); Sp.wild.schuss(h.p, e, (da, q) => { if (!da) return sag('Vorbei! Aber die Wiese duftet jetzt herrlich.', 'item_pfeil'); kl('glitzer'); if (Sp.wild.trifft(q)) { const { neu, n } = Naturbuch.beglueckt(q.o); const p = { x: q.x, y: q.y + .5, z: q.z }; melde('gewonnen', q.o.gabe, n, p); const f = warenform(q.o.gabe); Sp.welt.natur.sammel(f[0], n, p, f[1], .3); melde('naturfund', 'tiere', q.o, neu); } }); });
  },

  // ------------------------------------------------------------ Lager
  lagerHier() { const h = Sp.held, w = Sp.welt, x = h.p.x + sin(h.dreh) * 1.8, z = h.p.z + cos(h.dreh) * 1.8; if (!w.wieseFrei(x, z) || w.gelaende.h(x, z) < .05 || w.natur.nahe(x, z, 1.7).some(o => o.art !== 'busch')) { sag('Hier ist es zu eng. Such dir ein freies Plätzchen in der Natur, weg von Feldern und Häusern.', 'werk_zelt'); return false; } const l = Handwerk.stand(); l.lager = { x: +x.toFixed(2), z: +z.toFixed(2), ry: +(h.dreh + PI).toFixed(2) }; w.lagerNeu(); zaehle('lager'); Handwerk.pruefe(); kl('bauen'); for (let i = 0; i < 4; i++) w.funken.staub({ x: x + random() - .5, y: w.h(x, z) + .3, z: z + random() - .5 }, 8); sag('Dein Lager steht! Über die Karte kommst du jederzeit hierher zurück.', 'werk_zelt'); melde('auftraege'); Sp.speichere(); return true; },
  schlafen() { const z = Sp.zeit; Sp.ui.blende(() => { z.versatz += ((1.07 - z.tag) % 1) * 1440; Beet.fuelle(); sag('Guten Morgen! Du hast herrlich geschlafen, und die Gießkanne ist auch wieder voll.', 'portrait_puenktchen_froehlich'); kl('piep'); }); },

  /** Was liegt gerade vor der Nase? pruef(x, z, abstand, gewicht, angebot) */
  nah(pruef, P, bx, bz) {
    const W = Sp.welt, p = WERKPLATZ, d0 = hypot(P.x - p.x, P.z - p.z); if (abs(P.x - p.x) < 2.5 && abs(P.z - p.z) < 1.8) pruef(p.x - .2, p.z, .3, .7, { text: Handwerk.hat('bank') ? 'Werkbank' : 'Aufbauen', bild: 'werk_bank_' + max(1, Handwerk.hat('bank')), p, tun: () => { Sp.held.halt(); Sp.held.schau(p.x - .2, p.z); Sp.ui.oeffne('werkbank'); } });
    for (const o of W.natur.nahe(P.x + bx * .4, P.z + bz * .4, 1.75)) { const d = hypot(o.x - P.x, o.z - P.z) - o.r; if (d > (o.art === 'busch' ? 1 : 1.25)) continue; const m = Handwerk.moeglich(o); if (!m) continue; pruef(o.x, o.z, max(0, d), o.art === 'busch' ? 2.1 : o.sorte && o.sorte !== 'stein' ? 1 : 1.35, { text: m.text, bild: o.art === 'busch' ? 'item_faser' : o.art === 'baum' ? Handwerk.hat('axt') ? 'werk_axt_' + Handwerk.hat('axt') : 'item_holz' : Handwerk.hat('hacke') && !m.grund ? 'werk_hacke_' + Handwerk.hat('hacke') : 'item_' + o.sorte, p: o, tun: () => this.natur(o) }); }
    for (const e of Sp.wild.f) { const d = hypot(e.x - P.x, e.z - P.z); if (d < 2.3) pruef(e.x, e.z, max(0, d - 1.4), .5, { text: 'Fangen', bild: 'falter_' + e.o.id, p: e, tun: () => this.fange(e) }); }
    if (Handwerk.hat('bogen')) { let b = null, bw = 1e9; for (const e of Sp.wild.t) { if (e.geht || e.froh > 0) continue; const dx = e.x - P.x, dz = e.z - P.z, d = hypot(dx, dz), w = (dx * bx + dz * bz) / (d || 1); if (d < Sp.wild.weite() && w > .8 && d * (2 - w) < bw) { bw = d * (2 - w); b = e; } } if (b) pruef(P.x + bx, P.z + bz, .75, 1.1, { text: 'Blütenpfeil', bild: 'werk_bogen_' + Handwerk.hat('bogen'), p: b, tun: () => this.pirsche(b) }); this.tier = b; }
    const l = S.werk.lager; if (l && hypot(l.x - P.x, l.z - P.z) < 2) pruef(l.x, l.z, .4, .9, { text: 'Ausruhen', bild: 'werk_zelt', p: l, tun: () => Sp.ui.oeffne('lager') });
  },
  treffer(kugel, P) { const W = Sp.welt, p = WERKPLATZ; for (const x of [-1.2, -.2, .9]) kugel(p.x + x, .5, p.z, .6, { werkbank: 1 }); for (const o of W.natur.nahe(P.x, P.z, 13)) { const f = { natur: o }; if (o.art === 'baum') { kugel(o.x, o.y + .45, o.z, .32, f); kugel(o.x, o.y + 1.1, o.z, .34, f); } else if (o.art === 'fels') kugel(o.x, o.y + .25 * o.g, o.z, .42 * o.g, f); else if (hypot(o.x - P.x, o.z - P.z) < 7) kugel(o.x, o.y + .2, o.z, .26, f); } for (const e of Sp.wild.f) if (hypot(e.x - P.x, e.z - P.z) < 9) kugel(e.x, e.y, e.z, .34, { falter: e }); for (const e of Sp.wild.t) kugel(e.x, e.y + .4, e.z, .55, { wildtier: e }); const l = S.werk.lager; if (l && hypot(l.x - P.x, l.z - P.z) < 25) kugel(l.x, W.gelaende.h(l.x, l.z) + .6, l.z, .9, { lager: l }); },
  tipp(t) {
    const h = Sp.held; if (t.werkbank) { h.halt(); h.geh(WERKPLATZ.x - .2, WERKPLATZ.z + 1.35, () => { h.schau(WERKPLATZ.x - .2, WERKPLATZ.z); Sp.ui.oeffne('werkbank'); }); return true; } if (t.natur) { h.halt(); this.natur(t.natur); return true; }
    if (t.falter) { const e = t.falter, d = hypot(e.x - h.p.x, e.z - h.p.z); if (d < 2.3) this.fange(e); else { h.halt(); h.geh(e.x, e.z); } return true; } if (t.wildtier) { const e = t.wildtier; if (!Handwerk.hat('bogen')) sag(e.o.name + ' schaut dich neugierig an. Mit einem Blütenbogen von der Werkbank könntest du ihm eine Freude machen.', 'werk_bogen_1'); else if (hypot(e.x - h.p.x, e.z - h.p.z) < Sp.wild.weite() + 1) this.pirsche(e); else { h.halt(); h.geh(e.x, e.z); } return true; }
    if (t.lager) { h.halt(); h.geh(t.lager.x + sin(t.lager.ry) * 1.5, t.lager.z + cos(t.lager.ry) * 1.5, () => Sp.ui.oeffne('lager')); return true; } return false;
  },
  tick(dt) { Sp.welt.natur.tick(dt, Sp.held.p); Sp.wild.tick(dt, Sp.held); if (this.balken && (this.balken.t -= dt) < 0) this.balken = null; }
};
