// Handwerk: Rohstoffe sammeln, Baeume faellen, Steine brechen, an der Werkbank bauen. Nur Regeln, ganz ohne Bild.
import { S, D, T, daten, ware, warenname, menge, lege, nimm, melde, sag, verdiene, zaehle, zaehler, jetzt, zahl, Erfahrung, speichereBald, zusatzwaren } from './kern.js';
import { Raster, Wildnis } from './hof.js';
import { Koennen } from './koennen.js';
const { floor, max, min, random, round, ceil } = Math;
const W = (id, name, plural, price, text) => ({ id, name, plural, price, text, category: 'material', level: 1 });
export const STOFFE = [
  W('holz', 'Holz', 'Holz', 4, 'Frisch aus dem Wald und duftet herrlich. Ohne Holz geht an der Werkbank gar nichts.'), W('stein', 'Stein', 'Steine', 4, 'Schwer, grau und ausgesprochen zuverlässig.'), W('faser', 'Pflanzenfaser', 'Pflanzenfasern', 2, 'Zähe Halme von Büschen und Gräsern. Zusammengedreht halten sie fast alles.'),
  W('harz', 'Harz', 'Harz', 9, 'Goldgelb und klebrig wie Honig. Bitte nicht aufs Brot!'), W('kohle', 'Kohle', 'Kohle', 7, 'Futter für den Schmiedeofen.'), W('erz', 'Eisenerz', 'Eisenerz', 10, 'Rostrote Brocken aus den Felsen. Im Ofen wird daraus glänzendes Eisen.'),
  W('kristall', 'Bergkristall', 'Bergkristalle', 28, 'Wer ganz still ist, hört ihn leise klingen.'), W('feenholz', 'Feenholz', 'Feenholz', 30, 'Es schimmert bläulich und ist federleicht. Nur die alten Zauberbäume haben es.'), W('sternerz', 'Sternenerz', 'Sternenerz', 60, 'Ein Stück Sternschnuppe, das im Berg eingeschlafen ist.'),
  W('brett', 'Brett', 'Bretter', 10, 'Glatt gehobelt und bereit für große Pläne.'), W('seil', 'Seil', 'Seile', 12, 'Aus Pflanzenfasern gedreht. Hält Boote, Schaukeln und manchmal die Hose.'), W('barren', 'Eisenbarren', 'Eisenbarren', 34, 'Warm glänzend, frisch aus dem Ofen.')
];
zusatzwaren(STOFFE);

// ---------------------------------------------------------------- Werkzeuge
const ART = ['', 'Stein', 'Eisen', 'Kristall', 'Sternen'];
const z = (n, was, k) => ({ name: n, was, kosten: k });
export const WERKZEUGE = {
  axt: { name: 'Axt', stufen: [z('Steinaxt', 'Fällt Bäume mit 5 Schlägen', { holz: 4, stein: 4, faser: 3 }), z('Eisenaxt', 'Nur noch 4 Schläge, mehr Holz, schafft auch Zauberbäume', { brett: 4, barren: 2, seil: 1 }), z('Kristallaxt', 'Nur noch 3 Schläge und noch mehr Holz', { brett: 8, barren: 4, kristall: 5, harz: 3 }), z('Sternenaxt', 'Zwei Schläge, und die Nachbarbäume fallen gleich mit', { feenholz: 10, sternerz: 6, barren: 6, seil: 4 })] },
  hacke: { name: 'Spitzhacke', stufen: [z('Steinspitzhacke', 'Bricht Steine, Kohle und Eisenerz', { holz: 5, stein: 5, faser: 4 }), z('Eisenspitzhacke', 'Schneller, und schafft auch Bergkristalle', { brett: 4, barren: 3, seil: 1 }), z('Kristallspitzhacke', 'Noch schneller, und schafft sogar Sternenerz', { brett: 8, barren: 5, kristall: 6, harz: 3 }), z('Sternenspitzhacke', 'Ein Schlag genügt fast immer, und es gibt doppelt so viel', { feenholz: 8, sternerz: 8, barren: 6, seil: 4 })] },
  sichel: { name: 'Sichel', stufen: [z('Steinsichel', 'Erntet zügig und schneidet Fasern', { holz: 3, stein: 5, faser: 5 }), z('Eisensichel', 'Ein Schwung erntet auch die Beete direkt daneben', { brett: 3, barren: 2, seil: 1 }), z('Kristallsense', 'Ein weiter Schwung erntet ein ganzes Feldstück', { brett: 7, barren: 4, kristall: 5, seil: 2 }), z('Sternensense', 'Ein Riesenschwung, und manches wächst doppelt in den Korb', { feenholz: 8, sternerz: 6, barren: 5, seil: 3 })] },
  kanne: { name: 'Gießkanne', stufen: [z('Große Holzkanne', 'Fasst 20 Portionen mehr Wasser', { holz: 8, harz: 2, faser: 4 }), z('Eisenkanne', 'Fasst 50 mehr und gießt auch die Beete direkt daneben', { barren: 4, brett: 2 }), z('Kristallkanne', 'Fasst 90 mehr und gießt ein ganzes Feldstück', { barren: 5, kristall: 6, seil: 1 }), z('Sternenkanne', 'Fasst 150 mehr und gießt wie ein kleiner Sommerregen', { sternerz: 6, barren: 5, feenholz: 4 })] },
  angel: { name: 'Angel', stufen: [z('Weidenangel', 'Du kurbelst einmal weniger', { holz: 6, seil: 1, harz: 1 }), z('Eisenangel', 'Fische beißen schneller an', { brett: 4, barren: 2, seil: 2 }), z('Kristallangel', 'Du kurbelst zweimal weniger', { feenholz: 4, kristall: 5, seil: 3 }), z('Sternenangel', 'Die Fische schwimmen beinahe von selbst zu dir', { feenholz: 8, sternerz: 5, seil: 4 })] },
  stiefel: { name: 'Stiefel', stufen: [z('Wanderstiefel', 'Du läufst etwas schneller', { faser: 12, harz: 2, seil: 1 }), z('Eisenbeschlagene Stiefel', 'Du läufst deutlich schneller', { seil: 3, barren: 2, harz: 4 }), z('Kristallstiefel', 'Du läufst viel schneller', { seil: 4, kristall: 6, harz: 6 }), z('Siebenmeilenstiefel', 'Du saust nur so durchs Tal', { seil: 6, sternerz: 6, feenholz: 4 })] },
  kescher: { name: 'Kescher', stufen: [z('Kescher', 'Damit fängst du Falter und Käfer', { holz: 4, faser: 8 }), z('Eisenkescher', 'Größeres Netz, größere Reichweite', { brett: 3, barren: 1, seil: 2 }), z('Kristallkescher', 'Falter bemerken dich viel später', { brett: 5, kristall: 4, seil: 3 }), z('Sternenkescher', 'Selbst die seltensten Falter werden neugierig', { feenholz: 6, sternerz: 5, seil: 4 })] },
  bogen: { name: 'Blütenbogen', stufen: [z('Blütenbogen', 'Verschießt duftende Blüten, über die sich Waldtiere freuen', { holz: 6, faser: 6, harz: 1 }), z('Eisenbogen', 'Schießt weiter und schneller', { brett: 4, barren: 2, seil: 2 }), z('Kristallbogen', 'Schießt sehr weit, die Tiere freuen sich doppelt so schnell', { brett: 6, kristall: 5, seil: 3 }), z('Sternenbogen', 'Die Blüten finden ihren Weg beinahe allein', { feenholz: 8, sternerz: 5, seil: 4 })] },
  gleiter: { name: 'Gleiter', stufen: [z('Stoffgleiter', 'Spring von einem Hügel und segle los!', { holz: 8, seil: 3, faser: 12 }), z('Eisengleiter', 'Trägt dich weiter und schneller', { brett: 6, barren: 3, seil: 4, flocke: 3 }), z('Kristallgleiter', 'Trägt dich viel weiter', { brett: 8, kristall: 6, seil: 5, feder: 8 }), z('Sternengleiter', 'Beinahe wie Fliegen', { feenholz: 8, sternerz: 6, seil: 6, schimmer: 2 })] }
};
export const WERKSTATT = [z('Werkbank', 'Hier baust du Werkzeuge aus Holz und Stein', { holz: 6, stein: 3 }), z('Schmiedeofen', 'Damit schmilzt du Erz und baust Werkzeuge aus Eisen', { holz: 12, stein: 16, faser: 6 }), z('Kristallschleiferei', 'Damit schleifst du Werkzeuge aus Bergkristall', { brett: 14, stein: 20, barren: 5, seil: 3 }), z('Sternenamboss', 'Hier entstehen Werkzeuge, von denen man noch lange erzählt', { brett: 20, feenholz: 6, barren: 8, kristall: 8 })];
const r = (id, n, kosten, stufe, text) => ({ id, n, kosten, stufe, text });
export const REZEPTE = [r('brett', 2, { holz: 2 }, 1), r('seil', 1, { faser: 4 }, 1), r('kohle', 2, { holz: 3 }, 2, 'Holzkohle geht auch!'), r('barren', 1, { erz: 2, kohle: 1 }, 2), r('hofmist', 2, { faser: 6 }, 1), r('pfeil', 5, { holz: 1, faser: 2 }, 1), r('fischbrot', 3, { weizen: 2, faser: 2 }, 1), r('feenduenger', 1, { feenholz: 1, kristall: 1 }, 3), r('zaubergiesskanne', 1, { sternerz: 1, kristall: 2 }, 4)];
export const ZELT = { name: 'Zelt', was: 'Schlag dein Lager auf, wo du willst. Über die Karte kommst du jederzeit zurück.', kosten: { brett: 6, seil: 4, faser: 15 } };

// Schmuck fuer den Hof laesst sich ebenfalls selbst bauen
const STEIN = 'steinweg|gartenzwerg|vogelbad|sonnenuhr|kleiner_teich|eulenstatue|erdbeer_statue|kraeuterspirale', EISEN = 'laterne|windrad|giesskanne_deko|briefkasten|gewaechshaus|teleskop|wetterhahn|anker|postfahrrad|karussell|riesenrad|spieluhr', ZAUBER = 'maerchenpilz|feenbrunnen|sternenlaterne|wunschbaum|glockenbaum|feenhaus|regenbogen|muschelbrunnen|leuchtturm|riesenbuch', GRUEN = 'blumenbeet|heuballen|rosenzaun|blumenkarren|rosenbogen|schmetterlingsbusch|buchsbaum_herz|buchsbaum_hase|sandweg|haengematte|picknick|katzenkorb|waescheleine|osternest|kuerbislaterne|glueckskleetopf|erdbeerfahne';
const ist = (l, id) => ('|' + l + '|').includes('|' + id + '|');
export function schmuckkosten(d) {
  const w = max(6, d.cost), q = min(60, ceil(w ** .62 / 2.2)), k = {}; if (ist(STEIN, d.key)) { k.stein = q; if (w > 100) k.brett = ceil(q / 4); } else if (ist(EISEN, d.key)) { k.brett = ceil(q / 2); k.barren = max(1, ceil(q / 7)); } else if (ist(ZAUBER, d.key)) { k.brett = ceil(q / 2); k.kristall = ceil(q / 8); k.feenholz = ceil(q / 8); } else if (ist(GRUEN, d.key)) { k.faser = q; k.holz = ceil(q / 3); } else { k[w < 30 ? 'holz' : 'brett'] = w < 30 ? 3 : ceil(q / 1.6); if (w > 200) k.seil = ceil(q / 9); } return k;
}

// ---------------------------------------------------------------- Regeln
export const Handwerk = {
  stand() { S.werk ||= {}; const w = S.werk; for (const k in WERKZEUGE) w[k] ||= 0; w.bank ||= 0; w.schritt ||= 0; w.natur ||= {}; w.zelt ||= false; return w; },
  hat(id) { return S && S.werk ? S.werk[id] || 0 : 0; },
  kann(k, n = 1) { for (const id in k) if (menge(id) < k[id] * n) return false; return true; },
  bezahle(k, n = 1) { if (!this.kann(k, n)) return false; for (const id in k) nimm(id, k[id] * n); return true; },
  fehlt(k) { return Object.entries(k).filter(([id, n]) => menge(id) < n).map(([id, n]) => zahl(n - menge(id)) + ' ' + warenname(id, n - menge(id))).join(', '); },
  naechste(id) { return WERKZEUGE[id].stufen[this.hat(id)] || null; },
  warumNicht(id) { const st = this.hat(id), n = this.naechste(id); if (!n) return 'Besser geht es nicht!'; if (this.hat('bank') < st + 1) return 'Dafür brauchst du: ' + WERKSTATT[st].name; return this.kann(n.kosten) ? '' : 'Es fehlt noch: ' + this.fehlt(n.kosten); },
  baue(id) { const n = this.naechste(id); if (this.warumNicht(id) || !this.bezahle(n.kosten)) return false; const w = this.stand(); w[id]++; zaehle('werkzeug'); Erfahrung.dazu(15 * w[id] ** 2 + S.level); if (id === 'kanne') S.water = this.kanne(); melde('werk', id, w[id]); this.pruefe(); melde('geldbeutel'); speichereBald(); return true; },
  bauBank() { const w = this.stand(), n = WERKSTATT[w.bank]; if (!n || !this.bezahle(n.kosten)) return false; w.bank++; Erfahrung.dazu(20 * w.bank ** 2); melde('werk', 'bank', w.bank); this.pruefe(); speichereBald(); return true; },
  bauZelt() { const w = this.stand(); if (w.zelt || !this.bezahle(ZELT.kosten)) return false; w.zelt = true; Erfahrung.dazu(40); melde('werk', 'zelt', 1); this.pruefe(); speichereBald(); return true; },
  stelle(rz, n) { if (this.hat('bank') < rz.stufe || !this.bezahle(rz.kosten, n)) return false; if (Koennen.glueck('bauen')) for (const k in rz.kosten) lege(k, rz.kosten[k]); lege(rz.id, rz.n * n); Koennen.dazu('bauen', 2 * rz.stufe * n); zaehle('gebaut:' + rz.id, rz.n * n); Erfahrung.dazu(rz.stufe * 2 * n); this.pruefe(); speichereBald(); return true; },
  schmuck(d) { if (!this.hat('bank') || !this.bezahle(schmuckkosten(d))) return false; let l = S.storage.find(x => x.id === d.id); if (!l) S.storage.push(l = { id: d.id, count: 0 }); l.count++; Koennen.dazu('bauen', 5 + round(Math.sqrt(d.cost) / 4)); zaehle('gebaut:schmuck'); Erfahrung.dazu(4 + floor(S.level / 3)); melde('hof'); this.pruefe(); speichereBald(); return true; },
  kanne() { return (S.repairs.includes('brunnen') ? 60 : 30) + [0, 20, 50, 90, 150][this.hat('kanne')]; },
  weite(id) { return [0, 0, 1.6, 2.9, 4.6][this.hat(id)]; },
  tempo() { return 1 + [0, .1, .2, .32, .48][this.hat('stiefel')]; },

  // ------------------------------------------------------------ Natur: Baeume, Felsen, Buesche. Schluessel -> Zeit, zu der es nachgewachsen ist
  weg(k) { const n = S.werk && S.werk.natur[k]; return !!n && n > jetzt(); },
  leer(k) { return this.weg('h' + k); },
  merk(k, s) { this.stand().natur[k] = jetzt() + round(s * (this.segen && this.segen() ? .5 : 1)); },
  raeumeAuf() { const n = this.stand().natur, j = jetzt(); for (const k in n) if (n[k] <= j) delete n[k]; },
  schlaege(o) { const a = this.hat('axt'), h = this.hat('hacke'); return o.art === 'baum' ? [0, 5, 4, 3, 2][a] + (o.zauber ? 1 : 0) : [0, 4, 3, 2, 1][h] + (o.sorte === 'stein' ? 0 : 1); },
  /** Was laesst sich hier tun? {tat, text} oder {grund} */
  moeglich(o) {
    if (o.art === 'busch') return { tat: 'rupfen', text: this.hat('sichel') ? 'Schneiden' : 'Rupfen' };
    if (o.art === 'baum') return !this.hat('axt') ? this.leer(o.id) ? null : { tat: 'ruetteln', text: 'Äste sammeln' } : o.zauber && this.hat('axt') < 2 ? { grund: 'Dieser Zauberbaum ist zu hart. Dafür brauchst du eine Eisenaxt.', text: 'Fällen' } : { tat: 'faellen', text: 'Fällen' };
    const br = { stein: 1, kohle: 1, erz: 1, kristall: 2, sternerz: 3 }[o.sorte]; if (this.hat('hacke') >= br) return { tat: 'brechen', text: 'Abbauen' }; if (o.sorte === 'stein') return this.leer(o.id) ? null : { tat: 'aufheben', text: 'Steine sammeln' }; return { grund: 'Dafür brauchst du eine ' + ['', 'Spitzhacke', 'Eisenspitzhacke', 'Kristallspitzhacke'][br] + '.', text: 'Abbauen' };
  },
  beute(o, tat) {
    const L = [], a = this.hat('axt'), h = this.hat('hacke'), s = this.hat('sichel'), w = n => floor(random() * n);
    if (tat === 'ruetteln') { L.push(['holz', 2]); if (random() < .3) L.push(['harz', 1]); this.merk('h' + o.id, 420); } if (tat === 'aufheben') { L.push(['stein', 2]); this.merk('h' + o.id, 420); }
    if (tat === 'rupfen') { L.push(['faser', 1 + w(2) + s]); if (random() < .12) L.push(['walderdbeere', 1]); this.merk(o.id, 1500); }
    if (tat === 'faellen') { L.push(['holz', round((3 + a) * min(1.6, o.g / 1.7)) + w(2)]); if (o.zauber) L.push(['feenholz', 1 + w(2) + (a > 3 ? 1 : 0)]); if (random() < .3 + a * .05) L.push(['harz', 1 + w(2)]); this.merk(o.id, 2700); zaehle('baum'); }
    if (tat === 'brechen') { const m = h > 3 ? 2 : 1; if (o.sorte === 'stein') { L.push(['stein', (3 + h + w(2)) * m]); if (random() < .25) L.push(['kohle', 1]); } else { L.push([o.sorte, (o.sorte === 'sternerz' ? 1 + w(2) : 2 + w(2)) * m], ['stein', 1 + w(2)]); } this.merk(o.id, o.sorte === 'stein' ? 2700 : 3600); zaehle('fels'); }
    const kn = { ruetteln: 'sammeln', aufheben: 'sammeln', rupfen: 'sammeln', faellen: 'holz', brechen: 'berg' }[tat]; if (Koennen.glueck(kn)) { for (const q of L) q[1] *= 2; } Koennen.dazu(kn, { ruetteln: 1, aufheben: 1, rupfen: 2, faellen: o.zauber ? 14 : 6, brechen: { stein: 6, kohle: 8, erz: 9, kristall: 14, sternerz: 22 }[o.sorte] }[tat]);
    for (const [id, n] of L) { lege(id, n); zaehle('fund:' + id, n); } Erfahrung.dazu({ ruetteln: 1, aufheben: 1, rupfen: 1, faellen: 4 + floor(S.level / 4), brechen: 5 + floor(S.level / 4) }[tat]); this.pruefe(); speichereBald(); return L;
  },
  vonHindernis(id) { const L = id === 'obst_stumpf' ? [['holz', 4]] : id === 'obst_stein' ? [['stein', 4]] : id === 'obst_unkraut' ? [['faser', 3]] : []; for (const [w, n] of L) { lege(w, n); zaehle('fund:' + w, n); } this.pruefe(); return L; },
  gratis(id) { return id === 'obst_stumpf' ? this.hat('axt') > 0 : id === 'obst_stein' ? this.hat('hacke') > 0 : id === 'obst_unkraut' ? this.hat('sichel') > 0 : false; },

  // ------------------------------------------------------------ Das Werkbuch: Schritt fuer Schritt vom Ast zum Sternenwerkzeug
  schritt() { return WERKBUCH[S.werk ? S.werk.schritt : 0] || null; },
  stand2(q) { return q.ziele.map(([f, n]) => min(n, f())); },
  pruefe() { const w = this.stand(); for (let i = 0; i < 20; i++) { const q = WERKBUCH[w.schritt]; if (!q || !q.ziele.every(([f, n]) => f() >= n)) break; const nr = w.schritt + 1; w.schritt++; const t = 40 + nr * nr * 12, st = nr % 3 === 0 ? 2 : 1; verdiene(t, st); Erfahrung.dazu(10 + nr * 6); melde('werkbuch', q, t, st, WERKBUCH[w.schritt] || null); } melde('auftraege'); }
};
Wildnis.gratis = id => Handwerk.gratis(id);
const Z = id => () => zaehler(id), H = id => () => Handwerk.hat(id);
export const WERKBUCH = [
  { titel: 'Mit bloßen Händen', text: 'Rüttle an ein paar Bäumen und sammle lose Steine auf. Damit fängt alles an.', ziele: [[Z('fund:holz'), 6, 'Holz sammeln', 'item_holz'], [Z('fund:stein'), 3, 'Steine sammeln', 'item_stein']] },
  { titel: 'Eine eigene Werkbank', text: 'Vor deinem Hoftor liegt ein guter Platz für eine Werkbank. Bau sie auf!', ziele: [[H('bank'), 1, 'Werkbank bauen', 'werk_bank_1']] },
  { titel: 'Die erste Axt', text: 'Zupf Fasern aus den Büschen und bau an der Werkbank eine Steinaxt.', ziele: [[H('axt'), 1, 'Steinaxt bauen', 'werk_axt_1']] },
  { titel: 'Baum fällt!', text: 'Jetzt kannst du richtig Holz machen. Keine Sorge, der Wald wächst wieder nach.', ziele: [[Z('baum'), 3, 'Bäume fällen', 'item_holz']] },
  { titel: 'Auf Stein gebaut', text: 'Mit einer Spitzhacke brichst du Felsen auf. Such auch nach dunklen und rötlichen Adern!', ziele: [[H('hacke'), 1, 'Steinspitzhacke bauen', 'werk_hacke_1'], [Z('fels'), 3, 'Felsen aufbrechen', 'item_stein']] },
  { titel: 'Scharf geschnitten', text: 'Mit einer Sichel geht die Ernte viel flotter von der Hand.', ziele: [[H('sichel'), 1, 'Steinsichel bauen', 'werk_sichel_1'], [Z('sichelernte'), 8, 'Damit ernten', 'icon_ernte']] },
  { titel: 'Selbst gebaut', text: 'Zäune, Bänke, Wegweiser: Schmuck für deinen Hof kannst du jetzt selbst bauen.', ziele: [[Z('gebaut:brett'), 6, 'Bretter sägen', 'item_brett'], [Z('gebaut:schmuck'), 3, 'Schmuck bauen', 'deco_holzzaun']] },
  { titel: 'Der Ofen glüht', text: 'Erweitere deine Werkstatt um einen Schmiedeofen.', ziele: [[H('bank'), 2, 'Schmiedeofen bauen', 'werk_bank_2']] },
  { titel: 'Heißes Eisen', text: 'Eisenerz steckt in den rötlichen Felsen, Kohle in den schwarzen. Beides zusammen kommt in den Ofen.', ziele: [[Z('gebaut:barren'), 4, 'Eisenbarren schmelzen', 'item_barren']] },
  { titel: 'Eisenzeit', text: 'Zeit für ordentliches Werkzeug!', ziele: [[H('axt'), 2, 'Eisenaxt bauen', 'werk_axt_2'], [H('hacke'), 2, 'Eisenspitzhacke bauen', 'werk_hacke_2']] },
  { titel: 'Gut zu Fuß', text: 'Das Tal ist groß. Mit guten Stiefeln bist du viel schneller überall.', ziele: [[H('stiefel'), 1, 'Wanderstiefel bauen', 'werk_stiefel_1']] },
  { titel: 'Flatterhafte Freunde', text: 'Mit einem Kescher kannst du Falter und Käfer fangen. Schleich dich langsam an, dann bleiben sie sitzen!', ziele: [[H('kescher'), 1, 'Kescher bauen', 'werk_kescher_1'], [Z('falter'), 3, 'Falter fangen', 'falter_zitronenfalter']] },
  { titel: 'Unter freiem Himmel', text: 'Bau dir ein Zelt und schlag es irgendwo draußen im Tal auf. Das geht über „Mein Tal“.', ziele: [[() => S.werk.zelt ? 1 : 0, 1, 'Zelt bauen', 'werk_zelt'], [Z('lager'), 1, 'Lager aufschlagen', 'icon_karte']] },
  { titel: 'Blumen für den Wald', text: 'Bau einen Blütenbogen und beschenke ein paar Waldtiere mit duftenden Blüten. Sie bedanken sich mit Federn und Fellflocken.', ziele: [[H('bogen'), 1, 'Blütenbogen bauen', 'werk_bogen_1'], [Z('pirsch'), 3, 'Waldtiere beglücken', 'item_flocke']] },
  { titel: 'Einmal fliegen', text: 'Bau einen Gleiter, steig auf einen Hügel, spring und segle über das Tal!', ziele: [[H('gleiter'), 1, 'Stoffgleiter bauen', 'werk_gleiter_1'], [Z('gleitflug'), 1, 'Vom Hügel segeln', 'icon_karte']] },
  { titel: 'Das Funkeln im Berg', text: 'Hoch oben in den Hügeln und tief im Wald glitzern Bergkristalle. Deine Eisenspitzhacke schafft sie.', ziele: [[Z('fund:kristall'), 8, 'Bergkristalle abbauen', 'item_kristall']] },
  { titel: 'Feiner Schliff', text: 'Erweitere die Werkstatt um eine Kristallschleiferei und bau dein erstes Kristallwerkzeug.', ziele: [[H('bank'), 3, 'Kristallschleiferei bauen', 'werk_bank_3'], [() => max(...Object.keys(WERKZEUGE).map(k => Handwerk.hat(k))) >= 3 ? 1 : 0, 1, 'Kristallwerkzeug bauen', 'werk_axt_3']] },
  { titel: 'Das Holz der Feen', text: 'Die blauen und rosa Zauberbäume haben ganz besonderes Holz. Sie wachsen dort, wo es ein bisschen verwunschen ist.', ziele: [[Z('fund:feenholz'), 8, 'Feenholz schlagen', 'item_feenholz']] },
  { titel: 'Der Sternenamboss', text: 'Nur ganz wenige haben je an einem Sternenamboss gestanden. Du bald auch!', ziele: [[H('bank'), 4, 'Sternenamboss bauen', 'werk_bank_4'], [Z('fund:sternerz'), 6, 'Sternenerz abbauen', 'item_sternerz']] },
  { titel: 'Ein Meisterstück', text: 'Bau dein erstes Sternenwerkzeug. Welches es wird, darfst du dir aussuchen.', ziele: [[() => max(...Object.keys(WERKZEUGE).map(k => Handwerk.hat(k))) >= 4 ? 1 : 0, 1, 'Sternenwerkzeug bauen', 'werk_hacke_4']] },
  { titel: 'Die große Meisterschaft', text: 'Neun Sternenwerkzeuge, eine Werkstatt, und das ganze Tal staunt.', ziele: [[() => Object.keys(WERKZEUGE).filter(k => Handwerk.hat(k) >= 4).length, 9, 'Alle Sternenwerkzeuge bauen', 'werk_axt_4']] }
];
