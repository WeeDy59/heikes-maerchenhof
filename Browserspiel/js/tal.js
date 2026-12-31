// Was das Leben im Tal ausmacht: Wunschbaum, Ansehen, Plaudereien, Wochenwuensche, Herzensmensch und Reittiere. Nur Regeln, kein Bild.
import { S, D, T, daten, ware, warenname, menge, lege, nimm, sag, melde, zaehle, zaehler, zahl, verdiene, zahle, jetzt, heute, streu, wahl, zusatzwaren, speichereBald, Erfahrung } from './kern.js';
import { Handwerk } from './handwerk.js';
import { Koennen, FALTER } from './koennen.js';
import { Freundschaft, Gespraech } from './geschichte.js';
import { PLAUSCH, HERZ } from './plausch.js';
const { floor, min, max, round } = Math;
zusatzwaren([
  { id: 'mondperle', name: 'Mondperle', plural: 'Mondperlen', category: 'material', price: 20, level: 1, text: 'Schimmert wie ein Tropfen Mondlicht. Auf dem Mondmarkt ist sie mehr wert als Gold.' },
  { id: 'herzband', name: 'Herzband', plural: 'Herzbänder', category: 'besonderes', price: 0, level: 1, text: 'Ein geflochtenes Band für einen ganz besonderen Menschen.' }
]);
const w = () => Handwerk.stand();

// ---------------------------------------------------------------- Der Wunschbaum: vier Aeste mit je vier Buendeln
const B = (name, was, gabe) => ({ name, was: Object.entries(was), gabe });
export const AESTE = [
  { id: 'feld', name: 'Ast der Felder', bild: 'item_weizen', text: 'Er wünscht sich, was auf den Beeten wächst.', lohn: { sterne: 12, moebel: 'mondlampe', text: 'Von nun an wächst an deinem Hof alles ein wenig williger: Pflanzen reifen 5 % schneller.' }, buendel: [B('Frühlingsgruß', { walderdbeere: 10, salat: 6, radieschen: 6, tulpe: 4 }, { taler: 300 }), B('Suppengrün', { karotte: 10, kartoffel: 8, zwiebel: 8, mais: 6 }, { taler: 700 }), B('Blumenstrauß', { sonnenblume: 6, kamille: 6, lavendel: 6, margerite: 6 }, { sterne: 6 }), B('Zauberkorb', { mondbeere: 6, sternenblume: 5, kristallmohn: 4, rose: 5 }, { ware: ['kristall', 12] })] },
  { id: 'wasser', name: 'Ast des Wassers', bild: 'item_bachforelle', text: 'Seine Blätter plätschern leise. Er träumt von Fischen.', lohn: { sterne: 12, moebel: 'aquarium', text: 'Ab jetzt beißen die Fische schneller an.' }, buendel: [B('Aus dem Bach', { stichling: 3, elritze: 3, bachforelle: 2, flusskrebs: 2 }, { taler: 400 }), B('Buntes Wasser', { regenbogenforelle: 2, goldfisch: 2, mondaal: 1, rotauge: 2 }, { sterne: 6 }), B('Aus der Tiefe', { flussbarsch: 2, karpfen: 2, hecht: 1, seerosenwels: 1 }, { ware: ['barren', 12] }), B('Meeresrauschen', { hering: 3, scholle: 2, makrele: 2, krabbe: 2 }, { ware: ['mondperle', 40] })] },
  { id: 'luft', name: 'Ast der Lüfte', bild: 'falter_schwalbenschwanz', text: 'Hier rascheln tausend Flügel. Zeig ihm, wen du schon getroffen hast.', lohn: { sterne: 12, moebel: 'traumfaenger', text: 'Falter und Käfer lassen dich ein gutes Stück näher heran.' }, buendel: [B('Sommerwiese', { 'f:zitronenfalter': 1, 'f:kohlweissling': 1, 'f:marienkaefer': 1, feder: 3 }, { taler: 350 }), B('Farbenfroh', { 'f:blaeuling': 1, 'f:admiral': 1, 'f:pfauenauge': 1, 'f:libelle': 1 }, { taler: 800 }), B('Waldgeflüster', { 'f:schwalbenschwanz': 1, 'f:rosenkaefer': 1, feder: 8, flocke: 8 }, { sterne: 6 }), B('Nachtschwärmer', { 'f:mondfalter': 1, 'f:gluehwuermchen': 1, 'f:hirschkaefer': 1, schimmer: 1 }, { ware: ['mondperle', 40] })] },
  { id: 'wald', name: 'Ast des Waldes', bild: 'item_feenholz', text: 'Knorrig, ernst und sehr gemütlich. Er mag alles, was aus Wald und Berg kommt.', lohn: { sterne: 12, moebel: 'spieluhrchen', text: 'Bäume und Felsen wachsen jetzt doppelt so schnell nach.' }, buendel: [B('Handvoll Wald', { holz: 30, faser: 30, harz: 6, stein: 30 }, { taler: 400 }), B('Gut geschmiedet', { barren: 10, kohle: 12, brett: 20, seil: 8 }, { taler: 900 }), B('Gedeckter Tisch', { beerenschale: 2, eintopf: 2, pfannkuchen: 2, ruehrei: 2 }, { sterne: 6 }), B('Funkelschatz', { kristall: 15, feenholz: 12, sternerz: 5, harz: 12 }, { ware: ['schimmer', 3] })] }
];
export const Wunschbaum = {
  stand() { return w().wunsch ||= {}; },
  hat(a, b, id) { const n = AESTE[a].buendel[b].was.find(q => q[0] === id)[1]; return min(n, (this.stand()[a + '.' + b] || {})[id] || 0); },
  da(id) { return id.startsWith('f:') ? (w().falter || []).some(q => q.id === id.slice(2)) ? 1 : 0 : menge(id); }, name(id, n = 2) { return id.startsWith('f:') ? FALTER.find(f => f.id === id.slice(2)).name : warenname(id, n); }, bild(id) { return id.startsWith('f:') ? 'falter_' + id.slice(2) : 'item_' + id; },
  fertig(a, b) { return AESTE[a].buendel[b].was.every(([id, n]) => this.hat(a, b, id) >= n); }, ast(a) { return AESTE[a].buendel.every((_, b) => this.fertig(a, b)); },
  segen(id) { return !!(S && S.werk && S.werk.wunsch) && this.ast(AESTE.findIndex(q => q.id === id)); }, zahl() { let n = 0; AESTE.forEach((A, a) => A.buendel.forEach((_, b) => { if (this.fertig(a, b)) n++; })); return n; },
  gebbar() { return AESTE.some((A, a) => A.buendel.some((Q, b) => Q.was.some(([id, n]) => this.hat(a, b, id) < n && this.da(id) > 0))); },
  gib(a, b, id) {
    const Q = AESTE[a].buendel[b], n = Q.was.find(q => q[0] === id)[1], fehlt = n - this.hat(a, b, id); if (fehlt <= 0) return 0; let g; if (id.startsWith('f:')) { if (!this.da(id)) return 0; g = 1; } else { g = min(fehlt, menge(id)); if (g < 1 || !nimm(id, g)) return 0; }
    const st = this.stand(), k = a + '.' + b; (st[k] ||= {})[id] = this.hat(a, b, id) + g; Erfahrung.dazu(3 + floor(g / 2)); if (this.fertig(a, b)) { const q = Q.gabe; if (q.taler) verdiene(q.taler + S.level * 20); if (q.sterne) verdiene(0, q.sterne); if (q.ware) lege(...q.ware); Erfahrung.dazu(40 + S.level * 4); zaehle('buendel'); melde('wunsch', 'buendel', a, b); if (this.ast(a)) { const l = AESTE[a].lohn; verdiene(0, l.sterne); melde('moebelgeschenk', l.moebel); melde('wunsch', 'ast', a, b); } } speichereBald(); return g;
  },
  gabeText(q) { return q.taler ? zahl(q.taler + S.level * 20) + ' Hof-Taler' : q.sterne ? q.sterne + ' Sternentaler' : q.ware[1] + 'x ' + warenname(q.ware[0], 2); }, gabeBild(q) { return q.taler ? 'icon_taler' : q.sterne ? 'icon_stern' : 'item_' + q.ware[0]; }
};

// ---------------------------------------------------------------- Ansehen: alles, was man tut, zaehlt
const R = (ab, titel, taler, sterne, text, extra) => ({ ab, titel, taler, sterne, text, extra });
export const RAENGE = [
  R(0, 'Neu im Tal', 0, 0, 'Alle sind schon neugierig auf dich.'), R(150, 'Gern gesehener Gast', 100, 1, 'Man grüßt dich über den Gartenzaun.'), R(350, '{Gute Nachbarin|Guter Nachbar|Gute Seele von nebenan}', 200, 2, 'Bei dir klopft man gern mal an.', { ware: ['mondperle', 10] }),
  R(650, 'Freund{in||schaft in Person} des Waldes', 350, 3, 'Sogar die Igel nicken dir zu.', { ware: ['harz', 10] }), R(1050, 'Stolz der Nachbarschaft', 500, 4, 'Man erzählt sich Geschichten über dich. Nur gute!', { ware: ['mondperle', 25] }), R(1600, '{Meisterin|Meister|Große Kunst} der kleinen Dinge', 800, 5, 'Du siehst, was andere übersehen.', { moebel: 'spieluhrchen' }),
  R(2300, 'Leuchten des Erdbeertals', 1200, 6, 'Wo du hingehst, wird es ein bisschen heller.', { ware: ['mondperle', 50] }), R(3200, 'Vertraute{|r|} der Feen', 1800, 8, 'Sie zeigen dir ihre geheimen Wege. Und kichern dabei.', { ware: ['schimmer', 3] }), R(4300, '{Sternenwandlerin|Sternenwandler|Sternenwanderseele}', 2600, 10, 'Der Mond kennt deinen Namen.', { moebel: 'sternenteleskop' }),
  R(5600, 'Legende des Tals', 4000, 15, 'Über dich wird man noch in hundert Jahren singen. Auf dem Kamm.', { ware: ['mondperle', 150] })
];
export const Ansehen = {
  quellen() { const k = Koennen.summe(), h = S.friends.reduce((a, f) => a + f.hearts, 0), e = S.friends.reduce((a, f) => a + f.episodes, 0), W = w(); return [['Hoflevel', S.level * 6, 'icon_ep'], ['Geschichte', (S.chapter - 1) * 15, 'icon_quest'], ['Fähigkeiten', k * 6, 'werk_axt_2'], ['Freundschaft', h * 4 + e * 20, 'icon_herz'], ['Werkbuch', (W.schritt || 0) * 12, 'werk_bank_2'], ['Naturbuch', ((W.falter || []).length + (W.tiere || []).length) * 12 + S.fish.length * 8, 'falter_pfauenauge'], ['Wunschbaum', Wunschbaum.zahl() * 45, 'icon_geschenk'], ['Entdeckte Orte', (S.orte || []).length * 10, 'icon_karte'], ['Zuhause', this.heim(), 'icon_haus'], ['Mondmarkt', min(200, zaehler('mondspiel') * 4), 'item_mondperle'], ['Erfolge', S.achievements.length * 10, 'icon_stern']]; },
  heim() { const h = S.werk && S.werk.heim; if (!h) return 0; const z = Object.values(h.zimmer || {}); return z.length * 40 + min(250, new Set([...h.st, ...z.flatMap(q => q.st)].map(m => m.i)).size * 4); },
  wert() { return this.quellen().reduce((a, q) => a + q[1], 0); }, rang() { const p = this.wert(); let r = 0; while (r < RAENGE.length - 1 && p >= RAENGE[r + 1].ab) r++; return r; }, titel(i = this.gewaehlt()) { return T(RAENGE[i].titel); }, gewaehlt() { return min(w().titel ?? this.geholt(), RAENGE.length - 1); }, geholt() { return w().rang || 0; },
  abholbar() { return this.rang() > this.geholt(); },
  hole() { if (!this.abholbar()) return null; const W = w(); W.rang = this.geholt() + 1; W.titel = W.rang; const r = RAENGE[W.rang]; verdiene(r.taler, r.sterne); if (r.extra) { if (r.extra.ware) lege(...r.extra.ware); if (r.extra.moebel) melde('moebelgeschenk', r.extra.moebel); } melde('ansehen', W.rang); speichereBald(); return r; }
};

// ---------------------------------------------------------------- Plaudern, Wochenwunsch, Herzensmensch
export const woche = () => floor((jetzt() / 86400 + 3) / 7);
export const Naehe = {
  stand() { return w().naehe ||= { plausch: {}, nr: {}, wo: 0, erfuellt: [] }; }, kannPlaudern(id) { return !!PLAUSCH[id] && Freundschaft.bekannt(id) && this.stand().plausch[id] !== heute(); },
  plaudere(id, dann) { if (!this.kannPlaudern(id)) return false; const st = this.stand(), L = PLAUSCH[id], n = (st.nr[id] || 0) % L.length, [text, ...a] = L[n]; st.plausch[id] = heute(); st.nr[id] = n + 1; const zeile = { speaker: id, mood: 'froehlich', text, wahl: a.map(([ich, sie]) => [ich, [{ speaker: 'held', mood: 'froehlich', text: ich }, { speaker: id, mood: 'froehlich', text: sie }]]) }; Gespraech.spiele('Plausch', [zeile], () => { Freundschaft.herz(id); Erfahrung.dazu(4 + floor(S.level / 3)); zaehle('plausch'); melde('auftraege'); speichereBald(); dann && dann(); }); return true; },
  /** Jede Woche hat jeder Freund einen besonderen Wunsch, passend zu dem, was man schon kennt */
  wunsch(id) { const s = woche(), f = daten('freund', id), L = D.items.items.filter(d => ['feld', 'obst', 'tier', 'fisch'].includes(d.category) && d.level <= S.level && d.level >= max(1, S.level - 25) && !d.zutaten), g = f.gifts.filter(i => ware(i).level <= S.level), h = streu(id + s); const i = g.length && h % 2 ? g[(h >> 3) % g.length] : L.length ? L[(h >> 3) % L.length].id : f.gifts[0]; return { id: i, n: ware(i).price > 60 ? 1 : ware(i).price > 20 ? 2 : 4 }; },
  erfuellt(id) { const s = this.stand(); if (s.wo !== woche()) { s.wo = woche(); s.erfuellt = []; } return s.erfuellt.includes(id); },
  erfuelle(id) { const q = this.wunsch(id); if (this.erfuellt(id) || !nimm(q.id, q.n)) return false; this.stand().erfuellt.push(id); const s = Freundschaft.stand(id); s.hearts += 2; Freundschaft.herz(id); verdiene(40 + S.level * 12 + ware(q.id).price * q.n, 1); Erfahrung.dazu(15 + S.level * 2); zaehle('wochenwunsch'); speichereBald(); return true; },
  // ------------------------------------------------------------ Ein Mensch fuers Herz
  herz() { return w().herz || ''; }, bandKosten: { seil: 2, feder: 3, flocke: 3, harz: 1 }, darfHerz(id) { return !!HERZ[id] && Freundschaft.stand(id).hearts >= 20; },
  frage(id, dann) { if (!this.darfHerz(id) || this.herz() === id || !Handwerk.bezahle(this.bandKosten)) return false; w().herz = id; w().herzTag = heute(); zaehle('herzband'); Gespraech.spiele('Das Herzband', [{ speaker: 'erzaehler', mood: 'froehlich', text: 'Du holst das Herzband hervor. Es ist ein bisschen schief geflochten, aber es leuchtet im Abendlicht.' }, { speaker: 'held', mood: 'geruehrt', text: 'Das habe ich für dich gemacht. Weil du mir so wichtig bist. Magst du mein Herzensmensch sein?' }, { speaker: id, mood: 'geruehrt', text: HERZ[id][0] }, { speaker: 'puenktchen', mood: 'geruehrt', text: 'Piiiep! Ich weine gar nicht! Mir ist nur ein Körnchen Glück ins Auge geflogen!' }], () => { verdiene(0, 5); melde('herzensmensch', id); speichereBald(); dann && dann(); }); return true; },
  /** Einmal am Tag bringt der Herzensmensch etwas vorbei */
  gabe() { const id = this.herz(); if (!id || w().herzTag === heute() || !S.tutorialDone) return null; return id; },
  nimmGabe() { const id = this.gabe(); if (!id) return false; w().herzTag = heute(); const g = daten('freund', id).gifts.filter(i => ware(i).level <= S.level + 4), i = wahl(g.length ? g : ['walderdbeere']), n = ware(i).price > 60 ? 1 : 3; Gespraech.spiele('Ein kleiner Gruß', [{ speaker: id, mood: 'geruehrt', text: HERZ[id][1] }], () => { lege(i, n); Freundschaft.herz(id); sag('Du bekommst ' + n + 'x ' + warenname(i, n) + '.', 'item_' + i); speichereBald(); }); return true; }
};

// ---------------------------------------------------------------- Reittiere
const Q = (id, art, name, was, text, tempo, gross, hoch, kosten, stufe, extra = {}) => ({ id, art, name, was, text, tempo, gross, hoch, kosten, stufe, ...extra });
export const REITTIERE = [
  Q('schweinchen', 'schwein', 'Rosalinde', 'Rennschwein', 'Startet langsam, bremst schlecht und grinst dabei die ganze Zeit.', 1.4, 1.12, .23, { seil: 3, brett: 6, karotte: 12 }, 1),
  Q('pony', 'pony', 'Karamell', 'Pony', 'Weich wie sein Name und immer in Richtung Karotte unterwegs.', 1.65, 1.12, .43, { seil: 5, brett: 10, barren: 4 }, 2),
  Q('alpaka', 'alpaka', 'Flauschi', 'Alpaka', 'Es schaut ein wenig von oben herab. Aber sehr, sehr bequem.', 1.7, 1.12, .38, { seil: 6, flocke: 12, barren: 6 }, 2),
  Q('hirsch', 'reh', 'Haselbart', 'Waldreh', 'Es springt über Wurzeln, als wären sie gar nicht da.', 1.85, 1.2, .36, { seil: 6, feenholz: 10, kristall: 8 }, 3),
  Q('einhorn', 'einhorn', 'Sternchen', 'Einhorn', 'Wo es hintritt, funkelt das Gras. Es behauptet, das sei Absicht.', 2.1, 1.15, .43, { seil: 8, schimmer: 4, sternerz: 6 }, 4)
];
export const Reiten = {
  hat(id) { return (w().ritt || []).includes(id); }, wahl() { return REITTIERE.find(r => r.id === w().rittW) || null; }, baue(id) { const r = REITTIERE.find(q => q.id === id); if (this.hat(id) || Handwerk.hat('bank') < r.stufe || !Handwerk.bezahle(r.kosten)) return false; (w().ritt ||= []).push(id); w().rittW = id; zaehle('reittier'); Erfahrung.dazu(30 * r.stufe); Handwerk.pruefe(); speichereBald(); return true; }
};
