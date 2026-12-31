// Fenster fuer Wunschbaum, Ansehen, Reittiere und alles, was mit den Nachbarn zu tun hat.
import { S, T, daten, ware, warenname, menge, sag, zahl, zahle, verdiene } from './kern.js';
import { AESTE, Wunschbaum, Ansehen, RAENGE, Naehe, REITTIERE, Reiten } from './tal.js';
import { Helfer, Tagesgeschenk } from './leben.js';
import { Freundschaft } from './geschichte.js';
import { HERZ } from './plausch.js';
import { Handwerk, WERKSTATT } from './handwerk.js';
import { kosten } from './werkfenster.js';
import { MOEBEL } from './moebel.js';
import { el, bild, knopf, karte, reiter, fenster, balken, alleZu } from './teile.js';
import { Klang } from './klang.js';
const { min, max } = Math; const kl = n => Klang.spiele(n); let ui = null; export const talUi = u => { ui = u; }; const Sp = () => ui.spiel;

// ---------------------------------------------------------------- Der Wunschbaum
export function wunschbaum(arg) {
  let a = +arg || 0; fenster({ name: 'wunschbaum', titel: 'Der Wunschbaum', bild: 'deco_wunschbaum', breit: true, bau(k, f) {
    k.append(reiter(AESTE.map((A, i) => [i, A.name, A.bild]), a, i => { a = +i; f.neu(); })); const A = AESTE[a], m = MOEBEL.get(A.lohn.moebel), fertig = Wunschbaum.ast(a); k.append(karte('hell' + (fertig ? '.gruen' : ''), bild('moebel_' + A.lohn.moebel, 72), el('div.text', el('h3', fertig ? A.name + ' leuchtet!' : A.text), el('p', (fertig ? '' : 'Sind alle vier Bündel voll, bekommst du ' + A.lohn.sterne + ' Sternentaler und „' + m.name + '“ für dein Zuhause. ') + A.lohn.text))));
    const g = el('div.gitter.buendel'); A.buendel.forEach((Q, b) => { const voll = Wunschbaum.fertig(a, b); g.append(el('div.kachel' + (voll ? '.voll' : ''), el('h3', Q.name), el('div.reihe.kosten', Q.was.map(([id, n]) => { const h = Wunschbaum.hat(a, b, id), da = Wunschbaum.da(id), kann = h < n && da > 0; return el('button.ware' + (h >= n ? '.fertig' : kann ? '.kann' : '.zu'), { type: 'button', title: Wunschbaum.name(id), onclick: () => { if (h >= n) return; if (!kann) { kl('nein'); return sag(id.startsWith('f:') ? Wunschbaum.name(id) + ' fehlt noch in deinem Naturbuch.' : 'Davon hast du gerade nichts da: ' + Wunschbaum.name(id), Wunschbaum.bild(id)); } const v = Wunschbaum.fertig(a, b); if (Wunschbaum.gib(a, b, id)) { kl(!v && Wunschbaum.fertig(a, b) ? 'level' : 'plopp'); f.neu(); } } }, bild(Wunschbaum.bild(id), 50), el('b', h >= n ? 'Voll' : h + '/' + n)); })), el('p.nutzen', voll ? 'Geschafft! Danke, flüstert der Baum.' : el('span.reihe.mittig', bild(Wunschbaum.gabeBild(Q.gabe), 26), Wunschbaum.gabeText(Q.gabe))))); }); k.append(g, el('p.klein.mitte', 'Tippe auf ein Bild, um etwas an den Ast zu hängen. Grün umrandet heißt: Das hast du dabei.'));
  } });
}

// ---------------------------------------------------------------- Ansehen
export function ansehen() {
  fenster({ name: 'ansehen', titel: 'Dein Ansehen im Tal', bild: 'icon_stern', breit: true, bau(k, f) {
    const p = Ansehen.wert(), r = Ansehen.rang(), n = RAENGE[r + 1]; k.append(karte('hell', bild('portrait_held_stolz', 92), el('div.text', el('h3', Ansehen.titel()), el('p', RAENGE[Ansehen.gewaehlt()].text), n ? balken((p - RAENGE[r].ab) / (n.ab - RAENGE[r].ab), zahl(p) + ' von ' + zahl(n.ab), 'gold') : balken(1, zahl(p) + ' Punkte', 'gold')), Ansehen.abholbar() && knopf('Neuer Titel!', () => { const q = Ansehen.hole(); kl('level'); sag('Ab heute bist du: ' + T(q.titel) + '!', 'icon_stern'); f.neu(); }, 'gruen')));
    k.append(el('h3.trenner', 'Was alles zählt')); k.append(el('div.gitter.klein', Ansehen.quellen().map(([t, v, b]) => el('div.kachel.flach', bild(b, 44), el('b', t), el('p.nutzen', zahl(v)))))); k.append(el('h3.trenner', 'Deine Titel')); RAENGE.forEach((q, i) => { const da = i <= Ansehen.geholt(), an = i === Ansehen.gewaehlt(); k.append(karte('zeile' + (da ? '' : '.matt'), bild(da ? 'icon_stern' : 'icon_schloss', 38), el('div.text', el('h3', da || i === Ansehen.geholt() + 1 ? T(q.titel) : 'Noch ein Geheimnis'), el('p', da ? q.text : 'Ab ' + zahl(q.ab) + ' Punkten')), el('div.rechts', an ? el('p.nutzen', 'Trägst du') : da ? knopf('Tragen', () => { Handwerk.stand().titel = i; f.neu(); ui.neu && ui.neu(); }, 'hell schmal') : null))); });
  } });
}

// ---------------------------------------------------------------- Reittiere
export function reittiere() {
  fenster({ name: 'reittiere', titel: 'Reittiere', bild: 'ani_pony_1', breit: true, bau(k, f) {
    k.append(el('p.klein.mitte', 'Im Sattel bist du viel schneller unterwegs. Zum Auf- und Absteigen tippst du auf den Hufeisen-Knopf oder drückst R.')); const g = el('div.gitter'); for (const r of REITTIERE) { const hat = Reiten.hat(r.id), an = hat && Handwerk.stand().rittW === r.id, frueh = !hat && Handwerk.hat('bank') < r.stufe; g.append(el('div.kachel' + (frueh ? '.zu' : ''), bild('ani_' + r.art + '_1', 96), el('h3', r.name), el('p', r.was + ', ' + Math.round((r.tempo - 1) * 100) + ' % schneller'), el('p.klein', r.text), !hat && (frueh ? el('p.klein', 'Dafür brauchst du: ' + WERKSTATT[r.stufe - 1].name) : kosten(r.kosten)), an ? el('p.nutzen', 'Wartet auf dich') : frueh ? null : knopf(hat ? 'Auswählen' : 'Sattel bauen', () => { if (hat) { Handwerk.stand().rittW = r.id; kl('tipp'); Sp().held.steigAb(); return f.neu(); } if (!Reiten.baue(r.id)) { kl('nein'); return sag('Dafür fehlt dir noch: ' + Handwerk.fehlt(r.kosten), 'ani_' + r.art + '_1'); } kl('level'); sag(r.name + ' freut sich auf den ersten Ausritt mit dir!', 'ani_' + r.art + '_1'); f.neu(); }, 'schmal ' + (hat || Handwerk.kann(r.kosten) ? 'gruen' : 'zu')))); } k.append(g);
  } });
}

// ---------------------------------------------------------------- Zusatz im Freundefenster
export function naehekarten(id, f) {
  const x = daten('freund', id), L = [], s = Freundschaft.stand(id), kann = Naehe.kannPlaudern(id), q = Naehe.wunsch(id), er = Naehe.erfuellt(id), mit = Sp().leute.begleiter && Sp().leute.begleiter.id === id;
  L.push(karte('zeile', bild('icon_herz', 40), el('div.text', el('h3', kann ? 'Ein bisschen plaudern?' : 'Für heute ist alles erzählt'), el('p', kann ? 'Einmal am Tag habt ihr euch etwas zu erzählen.' : 'Morgen gibt es bestimmt wieder Neuigkeiten.')), kann && el('div.rechts', knopf('Plaudern', () => { alleZu(); Naehe.plaudere(id); }, 'gruen schmal'))));
  L.push(karte('zeile', bild('item_' + q.id, 46), el('div.text', el('h3', er ? 'Der Wunsch der Woche ist erfüllt' : 'Wunsch der Woche: ' + q.n + 'x ' + warenname(q.id, q.n)), el('p', er ? x.name + ' strahlt noch immer.' : 'Drei Herzen, ein paar Taler und ein Sternentaler sind dir sicher. Du hast ' + zahl(menge(q.id)) + '.')), !er && el('div.rechts', knopf('Schenken', () => { if (Naehe.erfuelle(id)) { kl('level'); f.neu(); } else { kl('nein'); sag('Es fehlt noch: ' + warenname(q.id, 2), 'item_' + q.id); } }, 'schmal ' + (menge(q.id) >= q.n ? 'gruen' : 'zu')))));
  if (s.hearts >= 9) L.push(karte('zeile', bild('werk_stiefel_1', 40), el('div.text', el('h3', mit ? 'Ihr seid zusammen unterwegs' : 'Zusammen durchs Tal spazieren?'), el('p', mit ? 'Zu zweit ist jeder Weg nur halb so lang.' : x.name + ' kommt gern ein Stück mit dir mit.')), el('div.rechts', knopf(mit ? 'Verabschieden' : 'Komm mit!', () => { alleZu(); Sp().leute.nimmMit(mit ? null : id); }, 'hell schmal'))));
  if (HERZ[id]) { const h = Naehe.herz() === id; if (h) L.push(karte('hell', bild('icon_herz', 52), el('div.text', el('h3', 'Dein Herzensmensch'), el('p', x.name + ' bringt dir jeden Tag eine Kleinigkeit vorbei und denkt an dich, auch wenn ihr euch nicht seht.')))); else if (s.hearts >= 20) L.push(karte('hell', bild('icon_herz', 52), el('div.text', el('h3', 'Ein Herzband flechten'), el('p', 'Du hast ' + x.name + ' sehr lieb gewonnen? Mit einem Herzband kannst du es zeigen.' + (Naehe.herz() ? ' ' + daten('freund', Naehe.herz()).name + ' bleibt dir trotzdem eine liebe Freundschaft.' : '')), kosten(Naehe.bandKosten)), knopf('Schenken', () => { if (!Handwerk.kann(Naehe.bandKosten)) { kl('nein'); return sag('Dafür fehlt dir noch: ' + Handwerk.fehlt(Naehe.bandKosten), 'item_seil'); } alleZu(); Naehe.frage(id); }, Handwerk.kann(Naehe.bandKosten) ? 'gruen' : 'zu'))); else L.push(el('p.klein.mitte', 'Ab 20 Herzen kannst du ' + x.name + ' ein Herzband schenken.')); }
  return L;
}

// ---------------------------------------------------------------- Mein Tal: der Weg zu allem, was nicht jeden Moment gebraucht wird
export const talNeu = () => Ansehen.abholbar() || Wunschbaum.gebbar();
export function mehr() {
  fenster({ name: 'mehr', titel: 'Mein Tal', bild: 'icon_haus', breit: true, bau(k, f) {
    const R = Ansehen.rang(), nr = Handwerk.stand(), l = nr.lager, offen = Sp().markt.offen(); const hin = (x, z, name, b) => { alleZu(); ui.wegzeigen(x, z, name, b); };
    const K = [
      ['icon_stern', 'Ansehen', Ansehen.titel(), () => ui.oeffne('ansehen'), Ansehen.abholbar()],
      ['deco_wunschbaum', 'Wunschbaum', 'Bündel voller Geschenke', () => ui.oeffne('wunschbaum'), Wunschbaum.gebbar()],
      ['ani_pony_1', 'Reittiere', Reiten.wahl() ? 'Unterwegs mit ' + Reiten.wahl().name : 'Schneller durchs Tal', () => ui.oeffne('reittiere')],
      ['item_mondperle', 'Mondmarkt', offen ? 'Hat gerade geöffnet!' : 'Öffnet am Abend', () => hin(-56, -50, 'Mondmarkt', 'item_mondperle')],
      ['icon_haus', 'Zuhause', 'Einrichten und kochen', () => { alleZu(); if (!Sp().drin) Sp().zuhause.rein(); }],
      ['werk_zelt', 'Zelt', !nr.zelt ? 'An der Werkbank bauen' : l ? 'Hier aufschlagen' : 'Hier aufschlagen', () => { if (!nr.zelt) return ui.oeffne('werkbuch'); alleZu(); Sp().taten.lagerHier(); }],
      ['item_helfer', 'Helfer', 'Fleißige Hände für den Hof', () => ui.oeffne('helfer'), Helfer.jemandFertig()],
      ['icon_geschenk', 'Tagesgeschenk', Tagesgeschenk.da() ? 'Wartet auf dich!' : 'Morgen wieder', () => ui.oeffne('geschenk'), Tagesgeschenk.da()],
      ['portrait_held_froehlich', 'Mein Aussehen', 'Haare, Kleidung, Farben', () => { alleZu(); ui.figurAendern(); }],
      ['icon_fest', 'Mitspieler', ui.mitspielertext ? ui.mitspielertext() : 'Zusammen durchs Tal', () => ui.oeffne('mitspieler')],
      ['icon_einstellungen', 'Einstellungen', 'Musik, Grafik, Sichern', () => ui.oeffne('einstellungen')]
    ].filter(e => e[1] !== 'Mitspieler' || ui.mitspielertext);
    k.append(el('div.gitter.tal', K.map(([b, n, t, tun, neu]) => el('button.kachel.talkarte', { type: 'button', onclick: tun }, bild(b, 76), el('h3', n), el('p.klein', t), neu && el('em.punkt.an')))));
  } });
}
