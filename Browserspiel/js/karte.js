// Der Grundriss der offenen Welt: wo Felder, Baeche, See, Meer, Bruecken, Haeuser und die versteckten Orte liegen. Laeuft auch ohne Bild (die Landschaft wird daraus vorab berechnet).
const { min, max, abs, floor, sin, cos, PI, hypot, sqrt, atan2 } = Math;
export const sanft = (a, b, x) => { const t = min(1, max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
export const RX = 288, RZ = 232, RANDX = 266, RANDZ = 210, PX = 2, WASSER = -.24;
const hz = (x, y) => { let h = x * 374761393 + y * 668265263 | 0; h = Math.imul(h ^ h >>> 13, 1274126177); return ((h ^ h >>> 16) >>> 0) / 4294967296; };
export function rauschen(x, y) { const a = floor(x), b = floor(y); let u = x - a, v = y - b; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); return (hz(a, b) * (1 - u) + hz(a + 1, b) * u) * (1 - v) + (hz(a, b + 1) * (1 - u) + hz(a + 1, b + 1) * u) * v; }
export const wuerfel = s => () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };

// ---------------------------------------------------------------- Die zwoelf Gegenden: Mitte des Feldes und Seite, auf der das Tor steht (0 Sued, 1 Ost, 2 Nord, 3 West)
export const GEGEND = {
  1: { x: -48, z: 6, tor: 0 }, 2: { x: 62, z: -22, tor: 0 }, 3: { x: 58, z: -132, tor: 0 }, 4: { x: -36, z: 112, tor: 1 }, 5: { x: 80, z: 102, tor: 3 }, 6: { x: -66, z: -150, tor: 0 },
  7: { x: -190, z: -8, tor: 1 }, 8: { x: 198, z: -20, tor: 3 }, 9: { x: -198, z: -142, tor: 0 }, 10: { x: -162, z: 126, tor: 1 }, 11: { x: 202, z: 104, tor: 3 }, 12: { x: 192, z: -148, tor: 0 }
};
export const mitte = z => GEGEND[z];
export function gebietBei(x, z) { let b = 1e9, r = 1; const u = x + (rauschen(x * .045 + 3, z * .045) - .5) * 34, v = z + (rauschen(x * .045 + 60, z * .045 + 9) - .5) * 34; for (const k in GEGEND) { const g = GEGEND[k]; if (abs(x - g.x) < 19 && abs(z - g.z) < 24) return +k; const d = (u - g.x) ** 2 + (v - g.z) ** 2; if (d < b) { b = d; r = +k; } } return r; }
/** Lichtung fuer den Mondmarkt */
export const MONDMARKT = { x: -56, z: -60, r: 11 };
export const RING = 14.9;
/** Ein Tor je Feld: Ort und Richtung (quer = der Bogen steht von Ost nach West) */
export const TORE = Object.entries(GEGEND).map(([k, g]) => ({ zone: +k, x: g.x + [0, 1, 0, -1][g.tor] * 14.2, z: g.z + [1, 0, -1, 0][g.tor] * 14.2, quer: g.tor % 2 ? 0 : 1, nx: [0, 1, 0, -1][g.tor], nz: [1, 0, -1, 0][g.tor] }));

// ---------------------------------------------------------------- Wasser
export function kurve(p, teile = 8) { const r = []; for (let i = 0; i < p.length - 1; i++) { const a = p[max(0, i - 1)], b = p[i], c = p[i + 1], d = p[min(p.length - 1, i + 2)]; for (let k = 0; k < teile; k++) { const t = k / teile, q = n => .5 * (2 * b[n] + (c[n] - a[n]) * t + (2 * a[n] - 5 * b[n] + 4 * c[n] - d[n]) * t * t + (3 * b[n] - a[n] - 3 * c[n] + d[n]) * t * t * t); r.push([q(0), q(1)]); } } r.push(p[p.length - 1]); return r; }
export const BAECHE = [
  { art: 'bach', b: 2.7, p: kurve([[-14, -200], [-2, -180], [-3, -158], [-16, -138], [-12, -116], [4, -100], [12, -78], [6, -56], [10, -34], [9, -10], [6, 8], [-6, 26], [-3, 46], [12, 62], [14, 80], [7, 96], [9, 114], [24, 128], [34, 146], [48, 162], [58, 172]]) },
  { art: 'bach', b: 2.7, p: kurve([[136, -206], [128, -184], [130, -160], [116, -136], [120, -112], [134, -98], [136, -76], [126, -54], [132, -30], [150, -12], [152, 12], [138, 30], [136, 56], [148, 74], [150, 98], [142, 118], [150, 138], [164, 156], [180, 182]]) },
  { art: 'bach', b: 2.6, p: kurve([[-128, -204], [-136, -184], [-132, -164], [-144, -142], [-140, -120], [-124, -102], [-122, -80], [-134, -58], [-132, -36], [-116, -18], [-114, 4], [-124, 24], [-120, 44], [-104, 58], [-98, 78], [-106, 98], [-104, 122], [-116, 142], [-118, 164], [-104, 186], [-106, 212], [-112, 238]]) },
  { art: 'quellbach', b: 1.9, p: kurve([[-40, 88], [-29, 85], [-18, 90], [-6, 86], [3, 88], [11, 87]]) }
];
export function anKurve(p, x, z) { let d = 1e9, r = null; for (let i = 0; i < p.length - 1; i++) { const [a, b] = p[i], [c, e] = p[i + 1]; if (min(a, c) - d > x || max(a, c) + d < x || min(b, e) - d > z || max(b, e) + d < z) continue; const u = c - a, v = e - b, t = min(1, max(0, ((x - a) * u + (z - b) * v) / (u * u + v * v || 1))), q = hypot(x - a - u * t, z - b - v * t); if (q < d) { d = q; r = [a + u * t, b + v * t, u, v, i + t]; } } return { d, r }; }
/** Abstand zum Seeufer (negativ = im See) */
export const seerand = (x, z) => { const a = atan2(z - 172, x - 62); return (hypot((x - 62) / 37, (z - 172) / 25) - 1 - .10 * sin(a * 3 + 1) - .07 * sin(a * 5) - .05 * sin(a * 8 + 2)) * 28; };
/** Abstand zur Kueste (negativ = im Meer) */
export const kueste = (x, z) => { const l = max(min((178 - x) * .8 + 162 - z, 400), 150 + 14 * sanft(200, 288, x) * -1 - z + 8 * sin(x * .045)); const s = (rauschen(x * .05, z * .05) - .5) * 14 + (rauschen(x * .16 + 9, z * .16) - .5) * 5; return min(l, 400) + s; };
export const INSEL = { x: 236, z: 190, r: 13 };
/** Sandbank, ueber die man trockenen Fusses zur Insel kommt */
export const SANDBANK = kurve([[214, 140], [221, 154], [218, 168], [228, 182]]);
/** Was fuer ein Gewaesser ist hier? */
export function gewaesser(x, z) { if (kueste(x, z) < 6) return 'meer'; if (seerand(x, z) < 6) return 'see'; let b = 1e9, a = 'bach'; for (const f of BAECHE) { const d = anKurve(f.p, x, z).d; if (d < b) { b = d; a = f.art; } } return b < 7 ? a : ''; }

// ---------------------------------------------------------------- Bruecken: Bach und ungefaehre Hoehe auf der Karte; Richtung quer zum Wasser
export const BRUECKEN = [[0, -6, 'bruecke'], [0, -110], [0, 98], [0, 128], [0, -62], [1, -132], [1, -46], [1, 40], [1, 112], [2, -134], [2, -44], [2, 16], [2, 106], [2, 190], [3, 86]].map(([b, z, id = '']) => { const p = BAECHE[b].p; let k; if (b === 3) k = floor(p.length * .5); else { k = 0; for (let i = 1; i < p.length - 1; i++) if (abs(p[i][1] - z) < abs(p[k][1] - z)) k = i; } const a = p[max(0, k - 2)], c = p[min(p.length - 1, k + 2)], l = hypot(c[0] - a[0], c[1] - a[1]), tx = (c[0] - a[0]) / l, tz = (c[1] - a[1]) / l; const ry = id ? 0 : atan2(tx, tz); return { x: p[k][0], z: p[k][1], id, bach: b, ry, ux: cos(ry), uz: -sin(ry), s: b === 3 ? 1.4 : 1.75 }; });
/** Wie weit laengs (u) und quer (v) man auf einer Bruecke steht */
export const aufBruecke = (b, x, z) => { const dx = x - b.x, dz = z - b.z; return [(dx * b.ux + dz * b.uz) * 1.75 / b.s, (-dx * b.uz + dz * b.ux) * 1.75 / b.s]; };

// ---------------------------------------------------------------- Besondere Haeuser
const br = BRUECKEN[0], M = (zone, dx, dz, s, gut, alt, bau) => ({ zone, x: GEGEND[zone].x + dx, z: GEGEND[zone].z + dz, s, gut, alt, bau });
export const MARKEN = {
  bruecke: { zone: 1, x: br.x, z: br.z, s: 1.75, gut: 'bld_bridge', alt: 'bld_bridge_broken', bau: 'bruecke' }, obsthuette: M(2, 9, -19.6, 1.8, 'bld_obsthuette'), pilzhaus: M(3, 8, -20.4, 1.8, 'bld_pilzhaus'), quelle: { zone: 4, x: -40, z: 86.6, s: 1.7, gut: 'bld_quelle', alt: 'bld_quelle_alt', bau: 'quelle' }, bootshaus: { zone: 5, x: 66, z: 143.2, s: 1.6, gut: 'bld_boathouse', alt: 'bld_boathouse_alt', bau: 'bootshaus', ry: 0 }, sternwarte: M(6, 8, -20.6, 2.1, 'bld_observatory', 'bld_observatory_alt', 'sternwarte'),
  sonnenhaus: M(7, -7, -19.8, 1.8, 'bld_sonnenhaus'), riesenbaum: M(8, 7, -20.6, 2.2, 'bld_riesenbaum'), schneehuette: M(9, -8, -20, 1.8, 'bld_schneehuette'), apfelhaus: M(10, -7, -20, 1.75, 'bld_apfelhaus'), fischerhaus: M(11, 8, -19.8, 1.75, 'bld_fischerhaus', 'bld_fischerhaus_alt', 'fischerhaus'), feenbaum: M(12, 6, -21, 2.1, 'bld_feenbaum', 'bld_feenbaum_alt', 'feenbaum')
};

// ---------------------------------------------------------------- Orte zum Entdecken, weit ueber das Tal verstreut
const kreis = (n, r, m, g, drehung = 0) => Array.from({ length: n }, (_, i) => { const a = i / n * 2 * PI + drehung; return [m, sin(a) * r, cos(a) * r, a + PI, g]; });
const O = (id, name, x, z, text, teile, o = {}) => ({ id, name, x, z, text, teile, r: o.r || 5, berg: o.berg || 0 });
export const ORTE = [
  O('steinkreis', 'Der Steinkreis', -92, -44, 'Neun Steine sitzen im Kreis, als hätten sie etwas zu besprechen. Sie verstummen immer, wenn jemand kommt.', kreis(9, 3.6, 'obst_stein', 3), { r: 7 }),
  O('kuckucksberg', 'Der Kuckucksberg', -86, -92, 'Von hier oben sieht man das halbe Tal. Den Kuckuck sieht man nie, aber er sieht dich.', [['deco_gartenbank', 0, 0, .4, 1.1], ['deco_wegweiser', 2.4, .6, 0, 1.2], ['deco_teleskop', -2.2, .6, .2, 1.2]], { r: 7, berg: 17 }),
  O('leuchtturm', 'Der alte Leuchtturm', 250, 126, 'Er blinkt noch jede Nacht. Niemand weiß, wer die Lampe anzündet.', [['deco_leuchtturm', 0, 0, 0, 2.6], ['deco_anker', 3, 1.6, .5, 1.2]], { r: 6 }),
  O('pilzring', 'Der Pilzring', 92, -186, 'Wer sich in die Mitte stellt und ganz still ist, hört die Pilze wachsen. Es klingt wie Popcorn, nur leiser.', kreis(10, 3.2, 'deco_maerchenpilz', 1.5), { r: 6 }),
  O('regenbogen', 'Das Regenbogenende', 100, -72, 'Hier fängt er also an! Einen Topf mit Gold gibt es nicht, aber es riecht ein bisschen nach Zuckerwatte.', [['deco_regenbogen', 0, 0, .3, 3.2]], { r: 7 }),
  O('wunschbaum', 'Der Wunschbaum', -20, 52, 'An jedem Zweig hängt ein Wunsch. Der kleinste lautet: „Bitte nochmal Pfannkuchen.“', [['deco_wunschbaum', 0, 0, 0, 2.2], ['deco_gartenbank', 2.6, 1.8, -.6, 1]], { r: 5 }),
  O('hirtenfeuer', 'Das Hirtenfeuer', -156, 56, 'Die Glut ist noch warm. Auf einem Stumpf liegt ein halber Keks, und der Keks ist noch gut.', [['deco_lagerfeuer', 0, 0, 0, 1.4], ...kreis(5, 2, 'obst_stumpf', 1.2, .5)], { r: 5 }),
  O('wunschbrunnen', 'Der vergessene Brunnen', 246, -96, 'Ganz unten glitzert etwas. Vielleicht Münzen. Vielleicht Sterne, die beim Baden sind.', [['deco_feenbrunnen', 0, 0, 0, 1.8]], { r: 5 }),
  O('steinbuch', 'Das große Buch im Gras', 28, -178, 'Jemand hat ein Lesezeichen hineingelegt: ein Kleeblatt mit vier Blättern.', [['deco_riesenbuch', 0, 0, .3, 2]], { r: 5 }),
  O('karussell', 'Das verlassene Karussell', 104, 26, 'Es dreht sich nur, wenn niemand hinschaut. Aber die Pferdchen sehen auffallend fröhlich aus.', [['deco_karussell', 0, 0, 0, 1.9]], { r: 7 }),
  O('picknick', 'Die Picknickwiese', 34, 44, 'Die Decke liegt immer da, frisch ausgeschüttelt. Das Tal findet, dass hier jemand sitzen sollte.', [['deco_picknick', 0, 0, .4, 1.5], ['deco_schmetterlingsbusch', 3, -1.4, 0, 1.4], ['deco_schmetterlingsbusch', -3, -1, 0, 1.2]], { r: 5 }),
  O('baumhaus', 'Das Baumhaus im Wald', 252, 32, 'An der Leiter hängt ein Schild: „Nur mit Kennwort!“ Darunter steht klein das Kennwort.', [['deco_baumhaus', 0, 0, .2, 2.4]], { r: 5 }),
  O('glockenbaum', 'Der Glockenhügel', -30, -98, 'Bei Wind spielt der Baum ein Lied. Bei viel Wind spielt er zwei Lieder gleichzeitig.', [['deco_glockenbaum', 0, 0, 0, 2.2]], { r: 6, berg: 9 }),
  O('schneefamilie', 'Die Schneefamilie', -246, -104, 'Vater, Mutter und drei kleine. Einer davon trägt einen Topf und ist sehr stolz darauf.', [['deco_schneemann', -1, 0, .3, 1.9], ['deco_schneemann', 1.2, .2, -.2, 1.7], ['deco_schneemann', -2.4, 1.1, .4, 1.1], ['deco_schneemann', .2, 1.5, 0, 1], ['deco_schneemann', 2.6, 1.3, -.4, .9]], { r: 5 }),
  O('ballon', 'Der gelandete Ballon', -238, 62, 'Im Korb liegt eine Landkarte. Darauf ist nur ein einziger Ort eingezeichnet: hier.', [['deco_erdbeer_ballon', 0, 0, 0, 2.2]], { r: 6 }),
  O('schaukel', 'Die Schaukel unter der Linde', -78, 58, 'Sie schwingt noch ein wenig. Als wäre gerade eben jemand abgesprungen.', [['deco_schaukel', 0, 0, .2, 1.7], ['wald_baum_1', -3.4, -1.6, 0, 2.6]], { r: 5 }),
  O('riesenrad', 'Das Riesenrad im Weizen', -222, -62, 'Ganz oben kann man den Wolken Guten Tag sagen. Sie antworten langsam.', [['deco_riesenrad', 0, 0, .5, 2.2]], { r: 7 }),
  O('sonnenuhr', 'Die große Sonnenuhr', -240, 8, 'Sie geht auf die Minute genau, außer nachts. Da hat sie frei.', [['deco_sonnenuhr', 0, 0, 0, 2.2], ...kreis(6, 3.4, 'deco_blumenbeet', 1.1)], { r: 6 }),
  O('scheuchenrat', 'Der Rat der Vogelscheuchen', -158, -58, 'Sechs Vogelscheuchen stehen im Kreis. Auf jeder sitzt ein Vogel und berät sie.', kreis(6, 2.6, 'deco_vogelscheuche', 1.4), { r: 6 }),
  O('froschteich', 'Der Froschteich', -58, 186, 'Hier übt jeden Abend ein Chor. Ein Frosch singt immer zu früh, und alle lieben ihn dafür.', [['deco_kleiner_teich', 0, 0, 0, 2.6], ['deco_gartenbank', 0, 3.6, PI, 1]], { r: 6 }),
  O('waldpavillon', 'Der Pavillon im Wald', 236, 62, 'Wer hier tanzt, tanzt nicht allein. Die Eichhörnchen klatschen mit.', [['deco_musikpavillon', 0, 0, 0, 1.8]], { r: 6 }),
  O('spieluhr', 'Die Spieluhr im Moos', 158, -92, 'Sie ist so alt wie der Wald und kennt nur ein einziges Lied. Der Wald kann es auswendig.', [['deco_spieluhr', 0, 0, .3, 2]], { r: 5 }),
  O('laternen', 'Die Laternenlichtung', -122, -186, 'Zwölf Laternen warten auf die Nacht. Eine kann es kaum erwarten und brennt schon.', kreis(12, 4.4, 'deco_sternenlaterne', 1.3), { r: 7 }),
  O('haengematte', 'Die Hängematte am See', 118, 146, 'Die Aussicht ist wunderschön. Man schläft nur leider immer ein, bevor man sie ganz gesehen hat.', [['deco_haengematte', 0, 0, .3, 1.5]], { r: 5 }),
  O('drei_eulen', 'Die drei Eulen', 256, -44, 'Die erste weiß alles, die zweite glaubt alles, und die dritte schläft.', [['deco_eulenstatue', -1.4, 0, .3, 1.8], ['deco_eulenstatue', 0, -.4, 0, 2.2], ['deco_eulenstatue', 1.4, 0, -.3, 1.6]], { r: 5 }),
  O('gewaechshaus', 'Rosalies altes Gewächshaus', -92, 154, 'Zwischen den Scheiben wächst noch immer eine Tomate. Auf ihrem Schildchen steht „Hildegard“.', [['deco_gewaechshaus', 0, 0, .2, 1.8], ['deco_giesskanne_deko', 2.6, 1.6, 0, 1.2]], { r: 5 }),
  O('zauberbuecher', 'Die Bücherkiste am Hang', 14, -128, 'Alle Bücher enden gut. Rosalie hat das vorher nachgeprüft.', [['deco_buecherkiste', 0, 0, .4, 1.7], ['obst_stumpf', 1.7, .8, 0, 1.3]], { r: 4, berg: 6 }),
  O('kaffeetafel', 'Die gedeckte Kaffeetafel', 172, 40, 'Sieben Tassen, und eine davon ist winzig. Der Kuchen ist nie alle.', [['deco_kaffeetafel', 0, 0, .2, 1.7]], { r: 5 }),
  O('meerblick', 'Der Meerblick', 128, 188, 'Zwei Strandkörbe mit Blick bis zum Horizont. Der linke knarrt gemütlicher.', [['deco_strandkorb', -1.2, 0, .1, 1.5], ['deco_strandkorb', 1.3, .1, -.1, 1.5], ['deco_sandburg', .2, 2.2, 0, 1.2]], { r: 5 }),
  O('insel', 'Die Schatzinsel', 237, 189, 'Der Schatz ist längst gefunden: Es ist die Aussicht. Eine Kiste gibt es trotzdem.', [['deco_muschelbrunnen', 0, -1, 0, 1.8], ['deco_strandkorb', 3.4, .6, -.6, 1.4], ['deco_anker', -3, 1.4, .5, 1.4]], { r: 5 }),
  O('pavillon', 'Der Erdbeerpavillon', 26, -52, 'Rosalie hat hier im Sommer Erdbeeren gegessen. Eine nach der anderen, und jede hat sie gelobt.', [['deco_erdbeer_pavillon', 0, 0, 0, 1.8]], { r: 6 })
];
/** Welche Gegenden und Orte ein Weg verbindet */
export const STRASSEN = [[1, 2], [1, 7], [1, 6], [1, 4], [2, 3], [2, 8], [2, 5], [3, 6], [3, 12], [6, 9], [7, 9], [7, 10], [10, 4], [4, 5], [5, 11], [11, 8], [8, 12]];
export const BERGE = [[-150, -108, 15, 30], [-24, -40, 6, 22], [100, -110, 13, 28], [164, -62, 10, 24], [170, 2, 6, 22], [-86, 24, 6, 20], [-70, 82, 7, 22], [-140, 90, 8, 24], [-200, 60, 10, 30], [40, 14, 5, 18], [96, 62, 7, 22], [-20, -178, 14, 26], [160, -190, 12, 26], [-240, -20, 9, 26], [-60, 150, 6, 20], [-150, 180, 11, 30], [-30, 206, 9, 26], [236, -6, 9, 24], [-104, -140, 12, 24], [40, -84, 9, 24]];
