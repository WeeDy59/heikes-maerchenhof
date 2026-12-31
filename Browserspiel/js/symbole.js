// Welche im Browser gebauten Dinge ein kleines Bild brauchen (wird nur beim Malen der Bildtafel benutzt)
import { stoffform, werkzeugform, ortform, WERKFORMEN, ROHSTOFFE } from './werkformen.js';
import { falterform, gabenform, pfeilform } from './wildleben.js';
import { FALTER } from './koennen.js';
import { GERICHTE, essenform } from './kueche.js';
import { MOEBEL, moebelform } from './moebel.js';
const PI = Math.PI;
export function symbolliste() {
  const L = []; for (const s of ROHSTOFFE) L.push(['item_' + s, stoffform(s)]); const dr = { axt: [0, -PI / 2, 0, .8], hacke: [0, PI / 2, 0, .8], sichel: [0, 0, 0, .5], kanne: [.25, .9, 0], angel: [0, PI / 2, 0, 0], stiefel: [.3, -.7, 0], kescher: [-.95, .35, -.35], bogen: [0, PI / 2, 0, .8], gleiter: [.75, .25, .12] };
  for (const w of WERKFORMEN) for (let i = 1; i < 5; i++) L.push(['werk_' + w + '_' + i, werkzeugform(w, i), dr[w]]); for (let i = 1; i < 5; i++) L.push(['werk_bank_' + i, ortform('werk_bank', i), [.3, -.35, 0]]); L.push(['werk_zelt', ortform('werk_zelt'), [.2, -.6, 0]], ['werk_feuer', ortform('werk_feuer')]); for (const id of ['feder', 'flocke', 'schimmer']) L.push(['item_' + id, gabenform(id), [0, 0, 0, -.4]]); L.push(['item_pfeil', pfeilform(), [0, PI / 2, 0, .8]]); for (const o of FALTER) L.push(['falter_' + o.id, falterform(o), o.art === 'kaefer' ? [.7, .6, 0] : [1.1, 0, 0, .35]]); for (const m of MOEBEL.values()) L.push(['moebel_' + m.id, moebelform(m.id), m.art === 'wand' ? [0, -.25, 0] : m.art === 'boden' ? [.8, -.3, 0] : [.32, -.6, 0]]); for (const g of GERICHTE) L.push(['item_' + g.id, essenform(g.id), [.55, -.4, 0]]); return L;
}
