// Die Geschichte: Kapitel, Aufgaben, Freundschaften, Augenblicke, Feste, Kalender, Post, Maerchen und Erfolge. Dazu der allererste Tag im Tal.
import { D, S, T, held, daten, ware, warenname, sprecher, melde, hoere, sag, jetzt, datum, heute, wahl, ganz, klemme, zahl, zaehle, zaehler, kannZahlen, verdiene, menge, lege, nimm, gib, Erfahrung, speichereBald, setzeStand, leererStand, saubererName, streu } from './kern.js';
import { Art, bauplan, modellname, Raster, Gebiet, Charme, Wildnis, Beet, neuesDing, SCHWEIN, FUND, mitte } from './hof.js';
import { Angeln, Haustier, Helfer, Geschichte } from './leben.js';
const { floor, round, max, min, random } = Math;

// ---------------------------------------------------------------- Gespraeche: immer eine Runde nach der anderen
export const Gespraech = {
  reihe: [], laeuft: false, zeige: null, beschaeftigt() { return this.laeuft || this.reihe.length > 0; },
  spiele(titel, zeilen, fertig) { this.reihe.push([titel, zeilen, fertig]); this.weiter(); },
  weiter() { while (!this.laeuft && this.reihe.length) { const [t, z, f] = this.reihe.shift(); if (!this.zeige || !z || !z.length) { f && f(); continue; } this.laeuft = true; this.zeige(t, z, () => { this.laeuft = false; f && f(); this.weiter(); }); } },
  leere() { this.reihe = []; this.laeuft = false; }
};
/** Anzeige-Haken, die die Oberflaeche fuellt. Ohne Oberflaeche gilt alles sofort als gelesen. */
export const Zeigen = { belohnung: null, brief: (text, fertig) => fertig && fertig(), geburtstag: null, advent: null, feuerwerk: () => {}, regen: () => {}, klang: () => {}, heldOrt: () => mitte(S.currentZone) };
const sage = (wer, laune, text) => ({ speaker: wer, mood: laune, text: T(text) });

// ---------------------------------------------------------------- Ziele und Aufgaben
const steht = id => S.objects.some(o => o.id === id);
export const Aufgaben = {
  passt: (g, art, ziel) => g.type === art && (!g.target || (g.target === 'deko' ? ziel.startsWith('deko_') : g.target === ziel)),
  zustand(g) {
    switch (g.type) {
      case 'level': return S.level; case 'charme': return Charme.wert(); case 'land': return zaehler('land'); case 'zone': return Gebiet.offen(g.amount) ? g.amount : 0; case 'repair': return S.repairs.includes(g.target) ? 1 : 0;
      case 'upgrade': return S.objects.reduce((m, o) => o.id === g.target ? max(m, o.level) : m, 0); case 'build': return S.objects.filter(o => this.passt(g, 'build', o.id)).length + S.storage.reduce((n, i) => n + (this.passt(g, 'build', i.id) ? i.count : 0), 0); default: return -1;
    }
  },
  text(g) {
    const t = g.target || '', eins = warenname(t, g.amount), leer = !t;
    switch (g.type) {
      case 'plant': return leer ? 'Beete bepflanzen' : 'Säen: ' + warenname(t, 2); case 'water': return 'Pflanzen gießen'; case 'harvest': return leer ? 'Feldfrüchte ernten' : 'Ernten: ' + eins; case 'clear': return 'Hindernisse wegräumen'; case 'land': return 'Wildnis freilegen'; case 'level': return 'Level ' + g.amount + ' erreichen'; case 'charme': return 'Hof-Charme sammeln'; case 'sell': return 'Waren verkaufen'; case 'order': return 'Bestellungen am Verkaufsstand erfüllen'; case 'pet': return 'Tiere streicheln'; case 'fish': return leer ? 'Fische angeln' : 'Angeln: ' + eins; case 'helper': return 'Helfer mit anpacken lassen';
      case 'feed': return leer ? 'Tiere füttern' : 'Füttern: ' + daten('tier', t).stable; case 'collect': return leer ? 'Früchte oder Tierprodukte sammeln' : 'Sammeln: ' + eins; case 'craft': return leer ? 'In Mühle oder Werkstuben herstellen' : 'Herstellen: ' + eins; case 'zone': return 'Neues Gebiet: ' + daten('gebiet', g.amount).name; case 'repair': return 'Reparieren: ' + daten('bau', t).name;
      case 'upgrade': return 'Ausbauen: ' + (t === 'haus' ? D.buildings.upgrades.find(u => u.stage === g.amount).name : bauplan(t).name); case 'build': return t === 'deko' ? 'Dekorationen aufstellen' : 'Bauen: ' + bauplan(t).name; default: return 'Aufgabe';
    }
  },
  bild(g) {
    const t = g.target || '';
    switch (g.type) { case 'plant': return t ? 'item_' + t : 'icon_saat'; case 'harvest': case 'collect': case 'craft': return t ? 'item_' + t : 'icon_ernte'; case 'water': return 'icon_wasser'; case 'clear': return 'obst_unkraut'; case 'land': return 'wild_1'; case 'level': return 'icon_ep'; case 'charme': return 'icon_charme'; case 'sell': return 'icon_taler'; case 'order': return 'bld_stand'; case 'pet': return 'icon_herz'; case 'fish': return t ? 'item_' + t : 'item_bachforelle'; case 'helper': return 'item_helfer'; case 'feed': return 'icon_futter'; case 'zone': return 'icon_karte'; case 'repair': return 'icon_bauen'; case 'upgrade': return t === 'haus' ? 'icon_haus' : 'icon_bauen'; case 'build': return t === 'deko' ? 'deco_blumenbeet' : modellname(bauplan(t)); default: return 'icon_quest'; }
  },
  machbar(g) {
    if (!g.target) switch (g.type) { case 'order': return steht('stand'); case 'fish': return Angeln.frei(); case 'pet': case 'feed': return S.objects.some(o => o.id.startsWith('stall_')); case 'craft': return steht('muehle'); case 'collect': return S.objects.some(o => o.id.startsWith('stall_') || o.id.startsWith('baum_')); default: return true; }
    if (g.type === 'build') { const d = bauplan(g.target); return !d || d.level <= S.level; } return this.herstellbar(g.target);
  },
  herstellbar(id) {
    const d = ware(id); if (!d || d.level > S.level) return false; const c = daten('pflanze', id); if (c) return !c.storyOnly; if (d.category === 'fisch') return Angeln.bekannt(id);
    for (const t of D.trees.trees) if (t.fruit === id) return steht('baum_' + t.id); for (const a of D.animals.animals) if (a.product === id) return steht('stall_' + a.id) && steht('muehle'); const r = daten('rezept', id); return !!r && steht(r.workshop) && r.ingredients.every(i => this.herstellbar(i.item));
  },
  kapitel: () => daten('kapitel', S.chapter) || null, haupt() { const c = this.kapitel(); return c && S.questIndex >= 0 && c.quests[S.questIndex] || null; }, geschafft() { let n = 0; for (let i = 0; i < S.chapter - 1 && i < D.story_chapters.chapters.length; i++) n += D.story_chapters.chapters[i].quests.length; return n + max(0, S.questIndex); },
  beginne(q) { S.quest = { id: q.id, values: q.goals.map(() => 0) }; for (const g of q.goals) if (g.type === 'clear') Wildnis.sorge(g.amount + 1); melde('auftraege'); },
  stand(q, i) { const g = q.goals[i]; let v = this.zustand(g); if (v < 0) v = S.quest.id === q.id ? S.quest.values[i] || 0 : 0; return klemme(v, 0, g.amount); }, fertig(q) { return q.goals.every((g, i) => this.stand(q, i) >= g.amount); },
  fortschritt(art, ziel, n) {
    const q = this.haupt(); if (q && S.quest.id === q.id) q.goals.forEach((g, i) => { if (this.passt(g, art, ziel)) S.quest.values[i] = (S.quest.values[i] || 0) + n; });
    for (const k of S.sideQuests) { if (k.finished || !this.passt(k.goal, art, ziel)) continue; k.progress = min(k.goal.amount, k.progress + n); if (k.progress >= k.goal.amount) { k.finished = true; sag('Geschafft: ' + k.title + '! ' + sprecher(k.giver) + ' freut sich auf dich.', 'icon_haken'); } }
    for (const d of S.daily) { if (d.claimed || d.progress >= d.goal.amount || !this.passt(d.goal, art, ziel)) continue; d.progress = min(d.goal.amount, d.progress + n); if (d.progress >= d.goal.amount) sag('Tagesaufgabe geschafft! Hol dir im Questbuch deine Belohnung ab.', 'icon_haken'); } Fest.fortschritt(art, ziel, n); melde('auftraege');
  },
  tick() { if (S.dailyDay !== heute()) this.neueTagesaufgaben(); if (S.chapter < 2) return; const n = jetzt(); if (!S.nextSideQuest) S.nextSideQuest = n + 60; if (S.sideQuests.length >= 3 || n < S.nextSideQuest) return; S.nextSideQuest = n + 720; const q = this.neueBitte(); if (!q) return; S.sideQuests.push(q); sag(sprecher(q.giver) + ' hat eine Bitte an dich.', 'portrait_' + q.giver + '_neugierig'); melde('auftraege'); },
  neueBitte() { const l = D.side_quests.sideQuests.filter(t => (t.giver === 'puenktchen' || Freundschaft.bekannt(t.giver)) && !S.sideQuests.some(x => x.giver === t.giver || x.goal.type === t.type)); for (let k = 0; k < 12 && l.length; k++) { const t = wahl(l), g = this.ziel(t.type, 1); if (g) return { giver: t.giver, title: t.title, start: t.start, done: t.done, goal: g, progress: 0, finished: false, taler: this.lohn(g, 1.5), ep: max(8, floor(Erfahrung.wert(S.level) / 16)) }; } return null; },
  lohn(g, f) { const d = ware(g.target); return round((20 + 9 * S.level ** 1.25 + (d ? d.price * g.amount * .5 : 0)) * f); },
  ziel(art, m) {
    const lv = S.level, g = { type: art, target: '', amount: 1 }; if (!this.machbar(g)) return null; const w = 1 + min(lv, 40) * .05;
    switch (art) {
      case 'harvest': { const c = wahl(D.crops.crops.filter(x => x.level <= lv && x.level >= floor(min(lv, 80) / 4) && !x.storyOnly)); g.target = c.id; g.amount = max(4, round((c.seconds < 600 ? 14 : c.seconds < 3600 ? 10 : 6) * w * m)); return g; }
      case 'craft': { const l = D.workshops.recipes.filter(x => x.level <= lv && this.herstellbar(x.id)); if (!l.length) return null; const r = wahl(l); g.target = r.id; g.amount = r.workshop === 'muehle' ? 6 : r.seconds > 1500 ? 1 : 2; return g; }
      case 'collect': { const l = D.items.items.filter(x => (x.category === 'obst' || x.category === 'tier') && this.herstellbar(x.id)); if (!l.length) return null; g.target = wahl(l).id; g.amount = round(4 * m) + 2; return g; }
      case 'water': g.amount = round(10 * w * m); return g; case 'feed': g.amount = round(3 * m) + 1; return g; case 'fish': g.amount = round(4 * m); return g; case 'pet': g.amount = round(5 * m); return g; case 'sell': g.amount = round(16 * w * m); return g; case 'order': g.amount = round(3 * m); return g; case 'clear': g.amount = 3; Wildnis.sorge(4); return g; default: return null;
    }
  },
  gibBitteAb(q) { const i = S.sideQuests.indexOf(q); if (!q.finished || i < 0) return false; S.sideQuests.splice(i, 1); verdiene(q.taler); Erfahrung.dazu(q.ep); if (q.giver !== 'puenktchen') Freundschaft.herz(q.giver); zaehle('side'); melde('auftraege'); speichereBald(); return true; },
  neueTagesaufgaben() { S.dailyDay = heute(); S.daily = []; const l = [...D.side_quests.daily]; for (let k = 0; k < 40 && S.daily.length < 3 && l.length; k++) { const t = l.splice(ganz(0, l.length), 1)[0], g = this.ziel(t.type, 1.3); if (!g) continue; if (t.type !== 'harvest') g.target = ''; S.daily.push({ goal: g, progress: 0, claimed: false, text: t.text.replace('{0}', g.amount).replace('{1}', t.type === 'harvest' ? warenname(g.target, 2) : ''), taler: this.lohn(g, 1.2), ep: max(8, floor(Erfahrung.wert(S.level) / 18)) }); } melde('auftraege'); },
  holeTag(d) { if (d.claimed || d.progress < d.goal.amount) return false; d.claimed = true; verdiene(d.taler); Erfahrung.dazu(d.ep); if (S.daily.every(x => x.claimed)) { verdiene(0, 1); sag('Alle Tagesaufgaben geschafft! Ein Sternentaler extra für dich.', 'icon_stern'); } melde('auftraege'); speichereBald(); return true; },
  abholbar: () => S.sideQuests.some(x => x.finished) || S.daily.some(d => !d.claimed && d.progress >= d.goal.amount), gebraucht(id) { const q = this.haupt(); return !!q && q.goals.some(g => g.target === id); }
};
hoere('fortschritt', (a, z, n) => { if (S) Aufgaben.fortschritt(a, z, n); });
Erfahrung.wartet = () => { const c = Aufgaben.kapitel(); if (!c) return false; if (S.questIndex < 0) return S.level < c.level; const q = Aufgaben.haupt(); return !!q && q.goals.some(g => g.type === 'level' && g.amount > S.level); };
Beet.gebraucht = id => Aufgaben.gebraucht(id); Wildnis.braucht = id => { const q = Aufgaben.haupt(); return !!q && q.goals.some(g => g.type === 'collect' && g.target === id); };

// ---------------------------------------------------------------- Die grosse Geschichte
export const Erzaehlung = {
  ruhe: 0,
  /** Ein Herzschlag des Tals; besetzt = ein Fenster ist offen */
  tick(dt, besetzt) {
    Charme.tick(); Fundtick(); Aufgaben.tick(); if (besetzt || Gespraech.beschaeftigt() || !S.letterRead || this.weiter()) return;
    if (this.ruhe > 0) this.ruhe -= dt; else if (Neujahr.tick() || Kalender.tick() || Post.tick() || Haustier.tick() || Augenblick.tick()) this.ruhe = 15;
  },
  weiter() {
    const c = Aufgaben.kapitel(); if (!c) return false; if (S.questIndex < 0) { if (S.level < c.level) return false; Gespraech.spiele('Kapitel ' + c.number + ': ' + c.title, c.intro, () => this.starte(c, 0)); return true; }
    const q = Aufgaben.haupt(); if (!q) { this.kapitelende(c); return true; } if (S.quest.id !== q.id) { Aufgaben.beginne(q); return true; } if (!Aufgaben.fertig(q)) return false; Gespraech.spiele(q.title, q.done, () => this.geschafft(c, q)); return true;
  },
  starte(c, i) { S.questIndex = i; const q = c.quests[i]; Aufgaben.beginne(q); speichereBald(); Gespraech.spiele(q.title, q.start, () => sag('Neue Aufgabe: ' + q.title, 'icon_quest')); },
  geschafft(c, q) { if (S.quest.id !== q.id) return; verdiene(q.taler, q.stars); S.questIndex++; S.quest = { id: '', values: [] }; Erfahrung.dazu(q.ep); Zeigen.belohnung && Zeigen.belohnung('Aufgabe geschafft!', q.title, q.taler, q.stars, q.ep); melde('auftraege'); speichereBald(); if (S.questIndex < c.quests.length) this.starte(c, S.questIndex); },
  kapitelende(c) {
    Gespraech.spiele(c.title, c.outro, () => {
      if (S.chapter !== c.number) return; S.chapter++; S.questIndex = -1; S.quest = { id: '', values: [] }; verdiene(c.rewardTaler, c.rewardStars);
      const e = { 10: 'Du bist jetzt {die Meisterin|der Meister|das Herz} des Erdbeertals!', 20: 'Du bist jetzt {die Hüterin|der Hüter|die gute Seele} des Sternensees!', 24: 'Der Zirkus Sternenzelt kommt jetzt jeden Sommer wieder.', 28: 'Hundert Lichter brennen, und eines davon ist deins. Aber wer klopft denn da am Gartentor?', 38: 'Vom Bach bis ans Meer: Du bist jetzt das Herz des Tals!', 48: 'Das große Buch hat keine letzte Seite. Dein Hof lebt für immer weiter, und jeden Tag schreibst du eine neue Zeile dazu.' }[c.number];
      Zeigen.belohnung && Zeigen.belohnung('Kapitel ' + c.number + ' geschafft!', '„' + c.title + '“' + (e ? '\n' + T(e) : ''), c.rewardTaler, c.rewardStars, 0, true); melde('auftraege'); melde('geldbeutel'); speichereBald();
    });
  },
  gefunden(n) { S.findings += n; const p = D.diary.pages; while (S.diaryPages < p.length && S.findings >= 4 + S.diaryPages * 5) { S.diaryPages++; sag('Du hast eine Seite aus Rosalies Tagebuch gefunden: „' + p[S.diaryPages - 1].title + '“', 'item_tagebuch'); verdiene(0, S.diaryPages % 4 ? 0 : 2); } }
};
import { Fund } from './hof.js'; const Fundtick = () => Fund.tick(); Wildnis.gefunden = n => Erzaehlung.gefunden(n);

export const Augenblick = {
  gesehen: id => S.moments.includes(id), kann(m) { return !(this.gesehen(m.id) || S.level < m.level || S.chapter < m.chapter || m.fishing && !S.fish.length || m.zone > 0 && !Gebiet.offen(m.zone)) && m.helpers.every(h => Helfer.stand(h)) && m.pets.every(p => Haustier.stand(p)); },
  tick() { if (S.level < 2) return false; if (!S.nextMoment) S.nextMoment = jetzt() + 480; if (jetzt() < S.nextMoment) return false; const m = D.moments.moments.find(x => this.kann(x)); if (!m) return false; S.nextMoment = jetzt() + 1500; Gespraech.spiele(m.title, this.zeilen(m), () => { if (this.gesehen(m.id)) return; S.moments.push(m.id); lege(m.item, m.count); verdiene(m.taler); zaehle('moment'); Erfahrung.dazu(8 + m.level * 3); sag('Eine kleine Aufmerksamkeit: ' + m.count + 'x ' + warenname(m.item, m.count) + ' und ' + zahl(m.taler) + ' Hof-Taler', 'item_' + m.item); speichereBald(); }); return true; },
  zeilen: m => m.lines.map(l => ({ ...l, text: l.text.split('{hund}').join(Haustier.name('hund')).split('{katze}').join(Haustier.name('katze')) }))
};
export const Freundschaft = {
  stufen: [2, 5, 9, 14, 20, 27, 35, 44], stand: id => S.friends.find(f => f.id === id), bekannt(id) { const f = daten('freund', id); return !!f && (S.chapter > f.chapter || S.chapter === f.chapter && S.questIndex >= (id === 'fridolin' ? 6 : id === 'jonas' ? 5 : 1)); },
  kannSchenken(id) { return this.bekannt(id) && this.stand(id).lastGiftDay !== heute(); }, schenke(id, was) { if (!this.kannSchenken(id) || !daten('freund', id).gifts.includes(was) || !nimm(was, 1)) return false; this.stand(id).lastGiftDay = heute(); this.herz(id); Erfahrung.dazu(max(5, floor(Erfahrung.wert(S.level) / 40))); speichereBald(); return true; },
  herz(id) { const s = this.stand(id); if (!s) return; s.hearts++; sag(sprecher(id) + ' hat dich noch ein bisschen lieber.', 'icon_herz'); if (this.bereit(id)) sag(sprecher(id) + ' möchte dir etwas erzählen!', 'portrait_' + id + '_froehlich'); },
  bereit(id) { const s = this.stand(id); return !!s && s.episodes < 8 && s.hearts >= this.stufen[s.episodes] && S.chapter > daten('freund', id).episodes[s.episodes].chapter; },
  erzaehle(id) { if (!this.bereit(id)) return; const s = this.stand(id), e = daten('freund', id).episodes[s.episodes]; Gespraech.spiele(e.title, e.lines, () => { s.episodes++; verdiene(0, 1 + s.episodes); Erfahrung.dazu(floor(Erfahrung.wert(S.level) / 12)); Zeigen.belohnung && Zeigen.belohnung('Freundschaft', '„' + e.title + '“', 0, 1 + s.episodes, 0); speichereBald(); }); }
};
Geschichte.herstellbar = id => Aufgaben.herstellbar(id); Geschichte.bekannt = id => Freundschaft.bekannt(id); Geschichte.herz = id => Freundschaft.herz(id); Geschichte.jahresfest = () => Fest.jetzt().id; Geschichte.spiele = (...a) => Gespraech.spiele(...a);

// ---------------------------------------------------------------- Feste im Jahr
export const Fest = {
  jetzt() { const l = D.events.events, w = l.find(x => x.id === S.settings.season); if (w) return w; const n = datum(), m = n.getMonth() + 1, h = m * 100 + n.getDate(); return l.find(x => x.from > 0 && (x.from <= x.to ? h >= x.from && h <= x.to : h >= x.from || h <= x.to)) || l.find(x => (x.months || []).includes(m)) || l[0]; },
  schnee() { const e = this.jetzt().effect; return e === 'schnee' || e === 'feuerwerk'; }, neujahr() { return this.jetzt().id === 'neujahr'; },
  stand() { const e = this.jetzt(), n = datum(), j = n.getFullYear() + (n.getMonth() === 11 ? 1 : 0); let s = S.seasons.find(x => x.id === e.id && x.year === j); if (!s) { S.seasons = S.seasons.filter(x => x.year >= j - 1); S.seasons.push(s = { id: e.id, year: j, progress: [], claimed: [], gift: false, midnight: false }); for (const t of e.tasks) if (t.goal.type === 'clear') Wildnis.sorge(t.goal.amount); } while (s.progress.length < e.tasks.length) s.progress.push(0); return s; },
  fortschritt(a, z, n) { const e = this.jetzt(), s = this.stand(); e.tasks.forEach((t, i) => { if (s.claimed.includes(i) || !Aufgaben.passt(t.goal, a, z)) return; const v = s.progress[i]; s.progress[i] = min(t.goal.amount, v + n); if (v < t.goal.amount && s.progress[i] >= t.goal.amount) sag('Festaufgabe geschafft: ' + t.title + '!', 'icon_fest'); }); },
  hole(i) { const s = this.stand(), e = this.jetzt(), t = e.tasks[i]; if (s.claimed.includes(i) || s.progress[i] < t.goal.amount) return false; s.claimed.push(i); verdiene(60 + 30 * S.level, t.stars); Erfahrung.dazu(floor(Erfahrung.wert(S.level) / 10)); if (s.claimed.length === e.tasks.length) { verdiene(0, 5); lege('zaubergiesskanne', 3); sag('Alle Festaufgaben geschafft! 5 Sternentaler für dich!', 'icon_fest'); } speichereBald(); return true; }, abholbar() { const s = this.stand(); return this.jetzt().tasks.some((t, i) => s.progress[i] >= t.goal.amount && !s.claimed.includes(i)); }
};
/** Stellt etwas Geschenktes gleich neben der Spielfigur auf; ist kein Platz frei, wartet es im Lager. Falsch, wenn es schon da ist. */
export function ueberreiche(id) { const d = bauplan(id); if (!d || Raster.anzahl(id) + Raster.imLager(id) > 0) return false; S.storage.push({ id, count: 1 }); const p = Raster.platz(d, S.currentZone, Zeigen.heldOrt()); if (p) Raster.stelle(d, S.currentZone, p[0], p[1], 0); return true; }
export const Neujahr = {
  tick() {
    if (!Fest.neujahr() || !S.tutorialDone) return false; const s = Fest.stand(), n = datum(); if (!s.midnight && n.getMonth() === 0 && n.getDate() === 1 && n.getHours() === 0) { s.midnight = true; sag('Es ist Mitternacht. Ein frohes neues Jahr ' + n.getFullYear() + '!', 'icon_fest'); Zeigen.feuerwerk(14); speichereBald(); return true; }
    if (s.gift) return false; const e = Fest.jetzt(), a = Raster.anzahl(SCHWEIN) + Raster.imLager(SCHWEIN) > 0; Zeigen.feuerwerk(5); Gespraech.spiele(e.name, a ? e.again : e.hello, () => { if (s.gift) return; s.gift = true; const t = 100 + S.level * 30; verdiene(t, 3); if (a) lege('gluecksklee', 13); else { ueberreiche(SCHWEIN); S.nextLuck = 0; } sag('Dein Neujahrsgeschenk: ' + (a ? '13x Glücksklee' : 'ein Glücksschweinchen') + ', ' + zahl(t) + ' Hof-Taler und 3 Sternentaler!', a ? 'item_gluecksklee' : 'deco_gluecksschwein'); Zeigen.klang('level'); Zeigen.feuerwerk(8); melde('hof'); speichereBald(); }); return true;
  }
};

// ---------------------------------------------------------------- Kalender, Geburtstag und Advent
export const MONATE = ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember'];
const tag = (j, m, t) => new Date(j, m - 1, t), plus = (d, n) => new Date(d.getFullYear(), d.getMonth(), d.getDate() + n), nurTag = () => { const n = datum(); return tag(n.getFullYear(), n.getMonth() + 1, n.getDate()); };
export const Kalender = {
  datumstext: (t, m) => t + '. ' + MONATE[m - 1],
  ostern(j) { const a = j % 19, b = floor(j / 100), c = j % 100, h = (19 * a + b - floor(b / 4) - floor((b - floor((b + 8) / 25) + 1) / 3) + 15) % 30, l = (32 + 2 * (b % 4) + 2 * floor(c / 4) - h - c % 4) % 7, m = floor((a + 11 * h + 22 * l) / 451), n = h + l - 7 * m + 114; return tag(j, floor(n / 31), n % 31 + 1); },
  am(d, j) { if (d.easter !== undefined && d.easter > -999) return plus(this.ostern(j), d.easter); if (d.nth > 0) { const e = tag(j, d.month, 1); return plus(e, (7 - e.getDay()) % 7 + (d.nth - 1) * 7); } return tag(j, floor(d.date / 100), d.date % 100); },
  hatGeburtstag: () => S.settings.birthDay > 0 && S.settings.birthMonth > 0, geburtstag(j) { const m = klemme(S.settings.birthMonth, 1, 12); return tag(j, m, klemme(S.settings.birthDay, 1, new Date(j, m, 0).getDate())); }, drin: (a, l) => { const n = nurTag(); return n >= a && n < plus(a, l); },
  naechste(k) { const l = [], n = nurTag(); for (let j = n.getFullYear(); j <= n.getFullYear() + 1; j++) { for (const d of D.calendar.days) { const a = this.am(d, j); if (plus(a, d.length || 1) > n) l.push({ name: d.name, text: d.text, am: a, heute: a <= n }); } if (this.hatGeburtstag() && this.geburtstag(j) >= n) l.push({ name: 'Dein Geburtstag', text: 'Psst! Das ganze Tal hat etwas vor.', am: this.geburtstag(j), heute: +this.geburtstag(j) === +n }); } return l.sort((a, b) => a.am - b.am).slice(0, k); },
  tick() {
    if (S.level < 2 || !S.tutorialDone) return false; const j = datum().getFullYear(); if (this.hatGeburtstag() && this.drin(this.geburtstag(j), 3) && !this.war('geburtstag', j)) { this.party(j); return true; }
    for (const d of D.calendar.days) if (this.drin(this.am(d, j), d.length || 1) && !this.war(d.id, j)) { this.feiere(d, j); return true; } if (Advent.tick()) return true; if (S.birthdayAsked || S.chapter < 4) return false; S.birthdayAsked = true; if (this.hatGeburtstag()) return false;
    Gespraech.spiele('Eine wichtige Frage', [sage('puenktchen', 'neugierig', 'Du, {name}? Wann hast du eigentlich Geburtstag? Ich frage nur so. Aus reiner Neugier. Es hat nichts mit Kuchen zu tun.'), sage('held', 'froehlich', 'Gar nichts mit Kuchen?'), sage('puenktchen', 'geruehrt', '… Ein bisschen mit Kuchen.')], () => Zeigen.geburtstag && Zeigen.geburtstag()); return true;
  },
  war: (id, j) => S.days.includes(id + ':' + j), merke(id, j) { if (this.war(id, j)) return false; S.days = S.days.filter(x => !x.endsWith(':' + (j - 2))); S.days.push(id + ':' + j); return true; },
  feiere(d, j) {
    Zeigen.regen(d.effect); const g = () => { if (!this.merke(d.id, j)) return; const l = d.gifts.map(x => { lege(x.id, x.count); return x.count + 'x ' + warenname(x.id, x.count); }); let s = 2; if (d.decoration) { if (ueberreiche('deko_' + d.decoration)) l.unshift(daten('deko', d.decoration).name); else s += 3; } const t = 60 + S.level * 25; verdiene(t, s); zaehle('festtag'); sag(d.name + ': ' + l.join(', ') + ', ' + zahl(t) + ' Hof-Taler und ' + s + ' Sternentaler für dich!', d.decoration ? 'deco_' + d.decoration : 'item_' + d.gifts[0].id); Zeigen.klang('level'); Zeigen.regen(d.effect); melde('hof'); speichereBald(); };
    if (S.chapter >= (d.chapter || 0)) Gespraech.spiele(d.name, d.lines, g); else Zeigen.brief(T('{Liebe|Lieber|Hallo} {name}!') + '\nHeute ist etwas Besonderes: ' + d.name + '.\n' + d.text + '\nWir denken an dich. Dein Tal', g, 'Alle aus dem Tal', 'puenktchen', d.gifts[0]);
  },
  party(j) { Zeigen.regen('konfetti'); Gespraech.spiele('Alles Gute zum Geburtstag!', D.calendar.birthday, () => { if (!this.merke('geburtstag', j)) return; const k = ueberreiche('deko_geburtstagstorte'), t = 300 + S.level * 40; verdiene(t, 10); lege('erdbeerkuchen', 3); sag('Dein Geburtstag: ' + (k ? 'eine Geburtstagstorte für den Hof, ' : '') + '3x Erdbeerkuchen, ' + zahl(t) + ' Hof-Taler und 10 Sternentaler!', 'deco_geburtstagstorte'); Zeigen.klang('level'); Zeigen.regen('herzen'); Zeigen.feuerwerk(12); melde('hof'); speichereBald(); }); }
};
export const Advent = {
  da() { const n = datum(); return n.getMonth() === 11 && n.getDate() <= 26; }, tueren() { const j = datum().getFullYear(); if (S.adventYear !== j) { S.adventYear = j; S.adventDoors = []; } return S.adventDoors; }, offen(t) { return this.tueren().includes(t); }, kann(t) { return this.da() && t <= datum().getDate() && !this.offen(t); }, wartet() { return this.da() && D.calendar.advent.some(d => this.kann(d.day)); }, alle() { return this.tueren().length >= D.calendar.advent.length; },
  tick() { if (!this.da() || S.adventShown === heute() || !this.wartet() || !Zeigen.advent) return false; S.adventShown = heute(); if (this.tueren().length) { Zeigen.advent(); return true; } Gespraech.spiele('Der Adventskalender', [sage('puenktchen', 'ueberrascht', '{name}! {name}! Es ist ADVENT! Und schau, was wir gebastelt haben! Vierundzwanzig Türchen, und hinter jedem steckt etwas!'), sage('held', 'geruehrt', 'Für mich? Das ist ja das ganze Tal, in klein! Mit der Mühle und dem Bach!'), sage('puenktchen', 'stolz', 'Die Mühle habe ich angemalt. Man erkennt es daran, dass sie Flügelabdrücke hat.')], () => Zeigen.advent()); return true; },
  menge: d => d.gift.id === 'taler' ? d.gift.count * (150 + S.level * 25) : d.gift.count,
  oeffne(d) { if (!this.kann(d.day)) return false; const l = this.tueren(); l.push(d.day); gib(d.gift.id, this.menge(d)); if (l.length === 1 && ueberreiche('deko_adventskranz')) sag('Dazu gibt es einen Adventskranz für deinen Hof!', 'deco_adventskranz'); if (this.alle()) { verdiene(0, 10); sag('Alle vierundzwanzig Türchen sind offen! 10 Sternentaler für dich und frohe Weihnachten!', 'icon_fest'); } zaehle('advent'); melde('hof'); speichereBald(); return true; }
};

// ---------------------------------------------------------------- Post, Maerchen, Erfolge
export const Post = {
  tick() {
    if (S.level < 3 || !S.tutorialDone) return false; if (!S.nextLetter) { S.nextLetter = jetzt() + 900; return false; } if (jetzt() < S.nextLetter) return false; const d = D.letters.letters.find(l => !S.letters.includes(l.id) && S.chapter >= (l.chapter || 0)), n = S.freeLetters, l = d ? this.fest(d) : this.frei(n), p = S.chapter > 29;
    Zeigen.brief(l.text, () => { if (d) { if (S.letters.includes(d.id)) return; S.letters.push(d.id); } else if (S.freeLetters++ !== n) return; S.nextLetter = jetzt() + 129600; lege(l.gabe.id, l.gabe.count); const t = 20 + S.level * 10; verdiene(t); zaehle('post'); Erfahrung.dazu(5 + S.level * 2); sag((p ? 'Pauline klingelt und winkt' : 'Der Postbote Emil winkt dir zu') + '. Im Umschlag: ' + l.gabe.count + 'x ' + warenname(l.gabe.id, l.gabe.count) + ' und ' + zahl(t) + ' Hof-Taler', 'item_' + l.gabe.id); speichereBald(); }, l.von, l.bild, l.gabe); return true;
  },
  fest: d => ({ von: d.sender, bild: d.portrait || '', text: d.text, gabe: d.gift }),
  frei(n) { const l = D.letters, na = D.customers.names, h = l.hello[n % l.hello.length], g = ['walderdbeere', 'honig', 'apfel', 'gluecksklee', 'ei', 'himbeere', 'schafwolle', 'sonnenblume', 'feenduenger', 'walnuss', 'milch'][n * 3 % 11], von = na[(n * 7 + 2) % na.length]; let m = l.middle[(n * 5 + 3) % l.middle.length]; if (h.endsWith('!')) m = m[0].toUpperCase() + m.slice(1); return { von, bild: '', text: h + '\n' + m + '\n' + l.bye[(n * 3 + 1) % l.bye.length] + '\n' + von, gabe: { id: g, count: g === 'feenduenger' || g === 'gluecksklee' ? 1 : 2 + n % 4 } }; }
};
export const Maerchen = {
  gelesen: id => S.tales.includes(id), kennt(t) { if (t.teller === 'held' || t.teller === 'puenktchen' || Freundschaft.bekannt(t.teller)) return true; const h = daten('helfer', t.teller); return !!h && Helfer.frei(h); }, wartet() { return S.level < 4 || jetzt() < S.nextTale ? null : D.tales.tales.find(t => !this.gelesen(t.id) && this.kennt(t)) || null; },
  fertig(t) { if (this.gelesen(t.id)) return; S.tales.push(t.id); S.nextTale = jetzt() + 216000; verdiene(0, 2); Erfahrung.dazu(10 + S.level * 4); sag('Ein neues Märchen für die Lesestube: „' + t.title + '“. Dazu 2 Sternentaler!', 'item_tagebuch'); speichereBald(); }
};
export const Erfolge = {
  wert(a) { switch (a.goal) { case 'charme': return Charme.wert(); case 'diary': return S.diaryPages; case 'friend': return S.friends.reduce((n, f) => n + f.episodes, 0); case 'tale': return S.tales.length; case 'fishbook': return S.fish.length; case 'quest': return Aufgaben.geschafft(); default: return zaehler(a.goal); } },
  geholt: id => (S.achievements.find(x => x.id === id) || { count: 0 }).count, kann(a) { const c = this.geholt(a.id); return c < a.steps.length && this.wert(a) >= a.steps[c]; }, abholbar() { return D.achievements.achievements.some(a => this.kann(a)); },
  hole(a) { if (!this.kann(a)) return false; let s = S.achievements.find(x => x.id === a.id); if (!s) S.achievements.push(s = { id: a.id, count: 0 }); s.count++; verdiene(50 * s.count ** 2, s.count + 1); speichereBald(); return true; }
};

// ---------------------------------------------------------------- Neues Spiel und Pflege alter Staende
export function neuesSpiel(h) {
  const s = leererStand(); if (h) s.held = { ...s.held, ...h }; setzeStand(s); s.zones.push({ id: 1, open: true, freeParcels: [5, 6, 9] });
  const l = [['haus', 7, 17], ['brunnen', 14, 12], ['plot_1x1', 12, 9], ['plot_1x1', 13, 9], ['plot_1x1', 12, 8], ['plot_1x1', 13, 8], ['obst_unkraut', 8, 10], ['obst_stein', 7, 13], ['obst_unkraut', 16, 9], ['obst_stumpf', 9, 8], ['obst_unkraut', 16, 15], ['obst_stein', 17, 10], ['obst_unkraut', 6, 15]];
  for (const [id, x, y] of l) s.objects.push(neuesDing(id, 1, x, y)); s.inventory.push({ id: 'feenduenger', count: 2 }); pflege(s); return s;
}
export function pflege(s) {
  const l = leererStand(); for (const k in l) if (s[k] === undefined || s[k] === null) s[k] = l[k]; s.settings = { ...l.settings, ...s.settings }; s.held = { ...l.held, ...s.held }; s.held.name = saubererName(s.held.name) || 'Mia'; s.held.hof = saubererName(s.held.hof, 24) || 'Märchenhof';
  for (const z of D.zones.zones) if (!s.zones.some(x => x.id === z.id)) s.zones.push({ id: z.id, open: false, freeParcels: [] }); for (const f of D.friends.friends) if (!s.friends.some(x => x.id === f.id)) s.friends.push({ id: f.id, hearts: 0, episodes: 0, lastGiftDay: '' });
  s.objects = s.objects.filter(o => o && bauplan(o.id)); for (const o of s.objects) { o.crop ||= ''; o.lastCrop ||= ''; o.jobs ||= []; o.rotated = +o.rotated || 0; } s.helpers = s.helpers.filter(h => h && daten('helfer', h.id)); s.pets = s.pets.filter(p => p && daten('haustier', p.id)); s.fish = s.fish.filter(f => f && daten('fisch', f.id)); s.level = max(1, s.level); s.taler = max(0, s.taler); return s;
}
export const glaubhaft = s => !!s && s.version >= 1 && s.level >= 1 && Array.isArray(s.objects) && Array.isArray(s.zones) && s.zones.length > 0;
