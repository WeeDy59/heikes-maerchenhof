// Das Fundament: Texte und Daten, Spielstand, Uhr, Ereignisse, Geldbeutel, Lager und Erfahrung. Ganz ohne Bild, damit sich alles auch still durchrechnen laesst.
const { floor, round, max, min, random } = Math;
export const klemme = (x, a, b) => min(b, max(a, x));
export const wahl = l => l[floor(random() * l.length)];
export const ganz = (a, b) => a + floor(random() * (b - a));           // a bis b-1
export const zahl = n => String(round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, '.');
export const wuerfle = x => floor(x) + (random() < x - floor(x) ? 1 : 0);
export function streu(text) { let h = 2166136261; for (const c of text) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } h ^= h >>> 15; h = Math.imul(h, 2246822519); h ^= h >>> 13; return (h >>> 0) & 0x7fffffff; }

// ---------------------------------------------------------------- Ereignisse
const hoerer = {};
export const still = { an: false };                                    // Waehrend die Helfer eine lange Abwesenheit nachholen, bleibt die Anzeige ruhig
const immer = new Set(['hof', 'fortschritt', 'level', 'einstellungen', 'gebiet', 'bestellungen']);
export const hoere = (n, f) => { (hoerer[n] ||= []).push(f); return f; };
export const melde = (n, ...a) => { if (still.an && !immer.has(n)) return; for (const f of hoerer[n] || []) f(...a); };
export const sag = (text, bild = '') => melde('meldung', text, bild);

// ---------------------------------------------------------------- Uhr
export const Uhr = { versatz: 0, fest: 0 };
export const jetzt = () => Uhr.fest || floor(Date.now() / 1000) + Uhr.versatz;
export const datum = () => new Date(jetzt() * 1000);
const zwei = n => String(n).padStart(2, '0');
export const tagText = d => d.getFullYear() + '-' + zwei(d.getMonth() + 1) + '-' + zwei(d.getDate());
export const heute = () => tagText(datum());
export function dauer(s) {
  s = max(0, floor(s)); if (s < 60) return s + ' Sek.';
  if (s < 3600) return floor(s / 60) + (s % 60 && s < 600 ? ':' + zwei(s % 60) : '') + ' Min.';
  const m = floor(s % 3600 / 60); return floor(s / 3600) + (m ? ':' + zwei(m) : '') + ' Std.';
}

// ---------------------------------------------------------------- Texte und Daten
const extra = []; export const zusatzwaren = l => { extra.push(...l); };
let rohtext = ''; export let D = null; const karte = {};
export const saubererName = (t, laenge = 16) => String(t || '').replace(/[<>{}|\\"„“\n\r\t]/g, '').replace(/\s+/g, ' ').trim().slice(0, laenge);
export const genitiv = n => n + (/[sxzß]$/i.test(n) ? '’' : 's');
export function setzeEin(t, h) {
  t = t.split('{names}').join(genitiv(h.name)).split('{name}').join(h.name).split('{hof}').join(h.hof);
  const i = h.anrede === 'er' ? 2 : h.anrede === 'neutral' ? 3 : 1; return t.replace(/\{([^{}|]*)\|([^{}|]*)\|([^{}|]*)\}/g, (...m) => m[i]);
}
/** Eigener Text im Programm mit denselben Platzhaltern wie die Daten */
export const T = t => setzeEin(t, held());
export const held = () => S ? S.held : { name: 'Mia', hof: 'Märchenhof', anrede: 'sie' };
export function textLaden(t) { rohtext = t; datenAuffrischen(); }
export function datenAuffrischen() {
  D = JSON.parse(setzeEin(rohtext, held())); D.items.items.push(...extra); const m = (n, l, k = 'id') => karte[n] = new Map(l.map(x => [x[k], x]));
  m('ware', D.items.items); m('pflanze', D.crops.crops); m('baum', D.trees.trees); m('tier', D.animals.animals); m('stube', D.workshops.workshops); m('rezept', D.workshops.recipes); m('deko', D.decorations.decorations);
  m('gebiet', D.zones.zones); m('bau', D.zones.repairs); m('freund', D.friends.friends); m('fisch', D.fish.fish); m('helfer', D.helpers.helpers); m('haustier', D.pets.pets); m('kapitel', D.story_chapters.chapters, 'number'); melde('texte');
}
export const daten = (art, id) => karte[art].get(id);
export const ware = id => karte.ware.get(id);
export const warenname = (id, n = 1) => { const d = ware(id); return d ? (n === 1 ? d.name : d.plural) : id === 'taler' ? 'Hof-Taler' : id === 'stars' ? 'Sternentaler' : id; };
export const sprecher = id => id === 'held' ? held().name : id === 'puenktchen' ? 'Pünktchen' : id === 'erzaehler' ? '' : (daten('freund', id) || daten('helfer', id) || { name: id }).name;

// ---------------------------------------------------------------- Spielstand
export let S = null;
export const setzeStand = s => { S = s; };
let baldSpeichern = null; export const speicherWunsch = f => { baldSpeichern = f; }; export const speichereBald = () => { if (baldSpeichern && !still.an) baldSpeichern(); };
export const leererStand = () => ({
  version: 1, created: jetzt(), lastSaved: jetzt(), nextUid: 1, held: { name: 'Mia', hof: 'Märchenhof', anrede: 'sie', aussehen: null },
  level: 1, ep: 0, taler: 150, stars: 3, water: 30, currentZone: 1, x: 0, z: 0, blick: 0, inventory: [], storage: [], objects: [], zones: [], repairs: [], counters: [],
  chapter: 1, questIndex: -1, quest: { id: '', values: [] }, sideQuests: [], nextSideQuest: 0, dailyDay: '', daily: [], orders: [], nextOrder: 0, friends: [], diaryPages: 0, findings: 0,
  achievements: [], lastGiftDay: '', giftIndex: 0, nextCharmGift: 0, nextPassiveEp: 0, letterRead: false, tutorialDone: false, tipps: [], lastCrop: 'walderdbeere', helpers: [], helperTick: 0, helperCrop: '', pets: [], fish: [], fishLetters: 0,
  moments: [], nextMoment: 0, nextFind: 0, nextLuck: 0, seasons: [], fishingKnown: false, letters: [], tales: [], days: [], freeLetters: 0, adventYear: 0, adventDoors: [], nextLetter: 0, nextTale: 0, adventShown: '', birthdayAsked: false,
  werk: null,
  settings: { music: .7, nature: .7, sfx: .8, bigFont: false, haptics: true, alwaysSunny: false, quality: 'auto', stick: true, season: 'auto', birthDay: 0, birthMonth: 0 }
});

// ---------------------------------------------------------------- Zaehler, Geldbeutel, Lager
export const zaehler = id => (S.counters.find(c => c.id === id) || { count: 0 }).count;
export function zaehle(id, n = 1) { let c = S.counters.find(x => x.id === id); if (!c) S.counters.push(c = { id, count: 0 }); c.count += n; }
export const kannZahlen = (t, s = 0) => S.taler >= t && S.stars >= s;
export function zahle(t, s = 0) { if (!kannZahlen(t, s)) return false; S.taler -= t; S.stars -= s; melde('geldbeutel'); return true; }
export function verdiene(t, s = 0) { S.taler += t; S.stars += s; melde('geldbeutel'); }
export const menge = id => (S.inventory.find(x => x.id === id) || { count: 0 }).count;
export function lege(id, n) { if (n <= 0) return; let s = S.inventory.find(x => x.id === id); if (!s) S.inventory.push(s = { id, count: 0 }); s.count += n; melde('lager'); }
export function nimm(id, n) { const s = S.inventory.find(x => x.id === id); if (!s || s.count < n) return false; s.count -= n; if (s.count <= 0) S.inventory.splice(S.inventory.indexOf(s), 1); melde('lager'); return true; }
export function lagerliste(art, suche, sorte) {
  const q = (suche || '').trim().toLowerCase();
  return S.inventory.filter(s => { const d = ware(s.id); return d && s.count > 0 && (art === 'alles' || d.category === art) && (!q || d.name.toLowerCase().includes(q) || d.plural.toLowerCase().includes(q)); })
    .sort((a, b) => (sorte === 'menge' ? b.count - a.count : sorte === 'wert' ? ware(b.id).price - ware(a.id).price : 0) || ware(a.id).name.localeCompare(ware(b.id).name, 'de'));
}
export function gib(id, n) { if (id === 'taler') verdiene(n); else if (id === 'stars') verdiene(0, n); else if (id === 'ep') Erfahrung.dazu(n); else lege(id, n); }

// ---------------------------------------------------------------- Erfahrung und Level
export const Erfahrung = {
  anteil: 1, sparen: false, gespart: 0, wartet: () => false,
  bedarf(lv) { const l = D.levels.levels; return lv <= l.length ? max(1, l[lv - 1].ep) : l[l.length - 1].ep + (lv - l.length) * 500; },
  wert(lv) { const l = D.levels.levels; return lv <= l.length ? max(1, l[lv - 1].worth) : l[l.length - 1].worth + (lv - l.length) * 100; },
  info(lv) { const l = D.levels.levels; return l[klemme(lv, 1, l.length) - 1]; },
  titel() {
    const c = S.chapter; return c > 48 ? T('{name} vom Märchenhof') : c > 38 ? 'Das Herz des Tals' : c > 28 ? 'Die gute Seele des Tals' : c > 20 ? T('{Hüterin|Hüter|Gute Seele} des Sternensees') : c > 10 ? T('{Meisterin|Meister|Herz} des Erdbeertals') : this.info(S.level).title;
  },
  dazu(n, ort) {
    if (n <= 0) return; if (this.anteil < 1) n = max(1, round(n * this.anteil)); if (this.sparen) { this.gespart += n; return; }
    if (this.wartet()) n *= 3; const h = S.objects.find(o => o.id === 'haus'); if (h && h.level > 1) n += wuerfle(n * (h.level === 2 ? .05 : .1));
    S.ep += n; if (ort) melde('gewonnen', 'ep', n, ort);
    while (S.ep >= this.bedarf(S.level)) { S.ep -= this.bedarf(S.level); S.level++; const d = this.info(S.level); verdiene(d.taler, d.stars); melde('level', S.level); melde('fortschritt', 'level', '', 1); speichereBald(); }
    melde('geldbeutel');
  }
};
