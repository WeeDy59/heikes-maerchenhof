// Bausteine der Oberflaeche: Elemente, Bilder, Knoepfe, Balken und Fenster.
import { S, daten, jetzt, dauer, zahl, melde } from './kern.js';
import { Art } from './hof.js';
import { Klang } from './klang.js';
const { min, max, floor } = Math; let B = null; const wo = {}, offen = [];
export async function bilderLaden() { B = await fetch('daten/bilder.json').then(r => r.json()); B.tafeln.forEach((t, i) => { for (const k in t.orte) wo[k] = [t, ...t.orte[k]]; }); await Promise.all([...B.tafeln.map(t => t.datei), 'p_puenktchen.webp'].map(d => new Promise(f => { const i = new Image(); i.onload = i.onerror = f; i.src = 'bilder/' + d; }))); for (const [e, n] of offen) { const q = bild(n); e.style.backgroundImage = q.style.backgroundImage; e.style.backgroundSize = q.style.backgroundSize; e.style.backgroundPosition = q.style.backgroundPosition; } offen.length = 0; }

/** el('div.klasse', {onclick, title, stil}, ...Kinder) */
export function el(art, o, ...k) {
  const [t, ...kl] = art.split('.'), e = document.createElement(t || 'div'); if (kl.length) e.className = kl.join(' ');
  if (o && (typeof o !== 'object' || o.nodeType || Array.isArray(o))) { k.unshift(o); o = null; } for (const n in o || {}) { const v = o[n]; if (v === undefined || v === null || v === false) continue; if (n === 'stil') e.style.cssText = v; else if (n.startsWith('on')) e.addEventListener(n.slice(2), v); else if (n === 'klasse') e.className += ' ' + v; else if (n in e && n !== 'list') e[n] = v; else e.setAttribute(n, v === true ? '' : v); }
  for (const c of k.flat(3)) if (c !== null && c !== undefined && c !== false) e.append(c.nodeType ? c : document.createTextNode(c)); return e;
}
/** Kleines Bild aus den Bildtafeln */
export function bild(n, gr = 48, klasse = '') {
  n = n || ''; const e = el('i.bild' + (klasse ? '.' + klasse : '')); e.style.width = e.style.height = typeof gr === 'number' ? gr + 'px' : gr; e.setAttribute('aria-hidden', 'true');
  if (!B && !n.startsWith('portrait_held')) { offen.push([e, n]); return e; } if (n.startsWith('portrait_')) { const [, wer, laune] = n.split('_'); e.classList.add('portrait'); portraet(e, wer, laune); return e; } if (n === 'deco_denkmal') { e.style.backgroundImage = 'var(--denkmal)'; e.style.backgroundSize = 'contain'; return e; }
  const p = wo[n] || wo[{ item_taler: 'icon_taler', item_stars: 'icon_stern', item_ep: 'icon_ep' }[n]] || wo['item_' + n]; if (!p) { if (n) console.warn('Bild fehlt: ' + n); return e; } const [t, x, y] = p; e.style.backgroundImage = `url(bilder/${t.datei})`; e.style.backgroundSize = `${t.spalten * 100}% ${t.zeilen * 100}%`; e.style.backgroundPosition = `${x / (t.spalten - 1) * 100}% ${y / (t.zeilen - 1) * 100}%`; return e;
}
export function portraet(e, wer, laune = 'froehlich') { if (wer === 'held') { e.style.backgroundImage = `var(--held-${laune}, var(--held-froehlich))`; e.style.backgroundSize = 'cover'; e.style.backgroundPosition = 'center'; return e; } const l = B.portraets[wer]; if (!l) { const p = wo['npc_' + wer + '_0']; if (p) { const b = bild('npc_' + wer + '_0'); e.style.background = b.style.background; } return e; } const i = max(0, l.indexOf(laune)); e.style.backgroundImage = `url(bilder/p_${wer}.webp)`; e.style.backgroundSize = `${l.length * 100}% 100%`; e.style.backgroundPosition = (l.length > 1 ? i / (l.length - 1) * 100 : 0) + '% 0'; return e; }
export const warenbild = id => id === 'taler' ? 'icon_taler' : id === 'stars' ? 'icon_stern' : id === 'ep' ? 'icon_ep' : 'item_' + id;
/** Bild zu einem Ding aus dem Katalog */
export const dingbild = (d, o) => d.art === Art.Baum ? 'tree_' + d.key + '_1' : d.art === Art.Stall ? 'st_' + d.key : d.art === Art.Stube ? d.id === 'muehle' ? 'bld_windmill' : d.id : d.art === Art.Deko ? 'deco_' + d.key : d.art === Art.Bau ? d.id === 'haus' ? ['bld_haus_1', 'bld_farmhouse', 'bld_haus_3'][(o ? o.level : 1) - 1] : d.id === 'brunnen' ? S.repairs.includes('brunnen') ? 'bld_well' : 'bld_well_alt' : { scheune: 'bld_barn', stand: 'bld_stand', markt: 'bld_market', kompost: 'bld_compost' }[d.id] || 'bld_silo' : d.id;

export const knopf = (text, tun, art = '', b = '') => { const e = el('button.knopf' + (art ? '.' + art.split(' ').join('.') : ''), { type: 'button', onclick: x => { if (e.classList.contains('zu')) return; tun(x); } }, b && bild(b, 30), text && el('span', text)); return e; };
export const preis = (t, s = 0) => el('span.preis', t > 0 || !s ? [bild('icon_taler', 22), zahl(t)] : null, s > 0 ? [bild('icon_stern', 22), zahl(s)] : null);
export const balken = (a, text = '', art = '') => el('div.balken' + (art ? '.' + art : ''), el('b', { stil: `width:${max(0, min(1, a)) * 100}%` }), text && el('span', text));
/** Balken, der von allein weiterlaeuft */
export const uhrbalken = (von, bis) => el('div.balken.zeit', { 'data-von': von, 'data-bis': bis }, el('b', { stil: `width:${max(0, min(1, (jetzt() - von) / max(1, bis - von))) * 100}%` }), el('span', { 'data-ende': bis }, dauer(bis - jetzt())));
export const uhr = bis => el('span', { 'data-ende': bis }, dauer(bis - jetzt()));
export const mengeBild = (id, n, gr = 40, da) => el('span.menge' + (da === undefined ? '' : da >= n ? '.gut' : '.fehlt'), { title: '' }, bild(warenbild(id), gr), el('b', da === undefined ? zahl(n) : zahl(min(da, 9999)) + '/' + n));
export const karte = (art, ...k) => el('div.karte' + (art ? '.' + art : ''), ...k);
export const leer = (b, t) => el('div.leer', bild(b, 84), el('p', t));
export const reiter = (liste, wahl, setz) => el('nav.reiter', { role: 'tablist' }, liste.map(([id, name, b, punkt]) => el('button' + (id === wahl ? '.an' : ''), { type: 'button', role: 'tab', 'aria-selected': id === wahl, onclick: () => setz(id) }, b && bild(b, 28), el('span', name), punkt && el('em.punkt'))));

// ---------------------------------------------------------------- Fenster
const stapel = []; let schicht = null; export const fensterschicht = e => { schicht = e; };
export const offeneFenster = () => stapel.length > 0, oberstes = () => stapel[stapel.length - 1];
/** o: {titel, bild, bau(koerper, f), breit, klasse, zu(), fest = laesst sich nur ueber die Knoepfe schliessen} */
export function fenster(o) {
  const f = { o, name: o.name || '' }; f.koerper = el('div.koerper'); f.fuss = el('div.fuss'); const kopf = el('header', o.bild && bild(o.bild, 44), el('h2', o.titel), !o.fest && el('button.zu2', { type: 'button', 'aria-label': 'Schließen', onclick: () => f.schliesse() }, bild('icon_schliessen', 34))); f.kopf = kopf;
  f.el = el('section.fenster' + (o.klasse ? '.' + o.klasse.split(' ').join('.') : '') + (o.breit ? '.breit' : ''), { role: 'dialog', 'aria-label': o.titel }, kopf, f.koerper, f.fuss); f.huelle = el('div.huelle', { onpointerdown: e => { if (e.target === f.huelle && !o.fest) f.weg = true; }, onclick: e => { if (e.target === f.huelle && f.weg) f.schliesse(); f.weg = false; } }, f.el);
  f.neu = () => { const h = f.koerper.scrollTop, q = f.koerper.querySelector('.rollt'), l = q ? q.scrollLeft : 0; f.koerper.replaceChildren(); f.fuss.replaceChildren(); o.bau(f.koerper, f); f.fuss.style.display = f.fuss.childNodes.length ? '' : 'none'; f.koerper.scrollTop = h; const q2 = f.koerper.querySelector('.rollt'); if (q2) q2.scrollLeft = l; f.alt = false; };
  f.schliesse = () => { const i = stapel.indexOf(f); if (i < 0) return; stapel.splice(i, 1); f.huelle.classList.add('geht'); setTimeout(() => f.huelle.remove(), 180); if (o.zu) o.zu(); melde('fensterzu'); }; f.titel = t => { kopf.querySelector('h2').textContent = t; };
  stapel.push(f); schicht.append(f.huelle); f.neu(); return f;
}
export const alleZu = () => { for (const f of [...stapel].reverse()) if (!f.o.fest) f.schliesse(); };
let finger = false; addEventListener('pointerdown', () => { finger = true; }, true); for (const n of ['pointerup', 'pointercancel']) addEventListener(n, () => { setTimeout(() => { finger = false; }, 60); }, true);
export const veraltet = () => { for (const f of stapel) if (!f.o.still) f.alt = true; };
/** Jeden halben Moment: Uhren stellen, veraltete Fenster auffrischen */
export function fenstertakt() {
  const n = jetzt(); for (const e of document.querySelectorAll('#ui [data-ende]')) { const r = +e.dataset.ende - n; if (r > 0) { const t = dauer(r); if (e.textContent !== t) e.textContent = t; } else if (!e.dataset.durch) { e.dataset.durch = 1; e.textContent = 'Fertig!'; veraltet(); } } for (const e of document.querySelectorAll('#ui [data-von]')) e.firstChild.style.width = max(0, min(1, (n - e.dataset.von) / max(1, e.dataset.bis - e.dataset.von))) * 100 + '%';
  if (finger || document.activeElement && /INPUT|TEXTAREA/.test(document.activeElement.tagName)) return; for (const f of stapel) if (f.alt) f.neu();
}
/** Rueckfrage mit zwei Knoepfen */
export function frage(titel, b, text, ja, tun, o = {}) { const f = fenster({ titel, bild: '', klasse: 'klein frage', still: true, bau(k, f) { k.append(el('div.mitte', bild(b, 110), ...[].concat(text).map(t => typeof t === 'string' ? el('p', t) : t))); f.fuss.append(knopf(o.nein || 'Lieber nicht', () => f.schliesse(), 'hell')); const j = knopf(ja, () => { f.schliesse(); tun(); }, 'gruen'); if (o.zu) { j.classList.add('zu'); j.querySelector('span').textContent = o.zu; } f.fuss.append(j); } }); return f; }
document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('#ui button'); if (b && !b.classList.contains('zu')) { Klang.an(); Klang.spiele('tipp'); } }, true);
