// Kamera hinter der Figur und alles, was Finger, Maus und Tasten tun.
import * as THREE from './three.module.min.js';
import { U } from './modelle.js';
const { sin, cos, PI, min, max, hypot, abs, atan2 } = Math; const klemme = (x, a, b) => min(b, max(a, x));
const nahW = (a, b, t) => { let d = (b - a) % (2 * PI); if (d > PI) d -= 2 * PI; if (d < -PI) d += 2 * PI; return a + d * t; };

export class Kamera {
  constructor(welt) { this.c = new THREE.PerspectiveCamera(48, 1, .12, 1200); this.welt = welt; this.dreh = 0; this.neig = .42; this.weit = 6.4; this.ziel = new THREE.Vector3(); this.ruhe = 0; this.film = null; this.p = new THREE.Vector3(); this.blick = new THREE.Vector3(); this.start = true; this.v = new THREE.Vector3(); this.w = new THREE.Vector3(); this.bau = null; }
  form(b, h) { this.c.aspect = b / h; this.c.fov = b < h ? 60 : 48; this.c.updateProjectionMatrix(); this.hoch = b < h; }
  ziehe(dx, dy) { this.dreh -= dx * .0062; this.neig = klemme(this.neig + dy * .0045, .05, 1.35); this.ruhe = 2.2; } zoom(f) { this.weit = klemme(this.weit * f, 2.4, 17); }
  /** held: {p, dreh, v}; dt in Sekunden */
  bewege(dt, held) {
    const W = this.w, V = this.v; this.ruhe -= dt; let t = min(1, dt * 9);
    if (this.film) { const f = this.film; V.copy(f.von); W.copy(f.auf); t = f.hart ? 1 : min(1, dt * (f.tempo || 3.2)); }
    else { const b = this.bau; if (b) { this.ziel.lerp(W.set(b.x, .2, b.z), min(1, dt * 7)); } else { this.ziel.lerp(W.set(held.p.x, held.p.y + .62, held.p.z), min(1, dt * 12)); if (this.ruhe < 0 && held.v > 1 && !this.fest) this.dreh = nahW(this.dreh, held.dreh + PI, min(1, dt * .55)); } const n = b ? max(this.neig, .72) : this.neig, d = b ? max(this.weit, b.weit ? 4 : 10) : this.weit; V.set(this.ziel.x + sin(this.dreh) * cos(n) * d, this.ziel.y + sin(n) * d, this.ziel.z + cos(this.dreh) * cos(n) * d); W.copy(this.ziel); if (!b) { W.y += .12 + d * .02; } t = min(1, dt * 14); }
    if (this.start) { t = 1; this.start = false; } this.p.lerp(V, t); this.blick.lerp(W, t); const boden = this.welt.gelaende.h(this.p.x, this.p.z) + .28; if (this.p.y < boden) this.p.y = boden; this.c.position.copy(this.p); this.c.lookAt(this.blick); this.c.updateMatrixWorld();
    const h = this.film && this.film.frei ? this.blick : W.set(held.p.x, held.p.y + .4, held.p.z); U.heldV.value.copy(h).applyMatrix4(this.c.matrixWorldInverse); U.loch.value = this.bau ? 0 : 1;
  }
  strahl(x, y) { const e = this.rc ||= new THREE.Raycaster(); e.setFromCamera({ x: x / innerWidth * 2 - 1, y: 1 - y / innerHeight * 2 }, this.c); return e.ray; }
  /** Punkt auf dem Boden unter dem Finger */
  boden(x, y) { const r = this.strahl(x, y), o = r.origin, d = r.direction; let t = 0; for (let i = 0; i < 90; i++) { const px = o.x + d.x * t, py = o.y + d.y * t, pz = o.z + d.z * t, h = max(-.24, this.welt.gelaende.h(px, pz)), u = py - h; if (u < .03) return { x: px, y: h, z: pz, t }; t += max(.05, u * (d.y < -.25 ? .9 : .55)); if (t > 160) break; } return null; }
  schirm(x, y, z) { const v = this.v.set(x, y, z).project(this.c); return { x: (v.x + 1) / 2 * innerWidth, y: (1 - v.y) / 2 * innerHeight, da: v.z < 1 && v.z > -1 }; }
}

export class Eingabe {
  /** f: {tipp(x,y,doppelt), runter(x,y), ziehen(x,y,dx,dy) -> true wenn verbraucht, hoch(), zoom(f), taste(k)} */
  constructor(flaeche, kamera, f) {
    this.tasten = new Set(); this.stick = { x: 0, y: 0 }; this.kamera = kamera; const Z = new Map(); let bewegt = 0, abst = 0, eigen = false, zuletzt = 0;
    flaeche.addEventListener('pointerdown', e => { if (e.button > 0 && e.pointerType === 'mouse') { eigen = false; } flaeche.setPointerCapture?.(e.pointerId); Z.set(e.pointerId, { x: e.clientX, y: e.clientY, sx: e.clientX, sy: e.clientY, rechts: e.button > 0 }); if (Z.size === 1) { bewegt = 0; eigen = !e.button && !!f.runter(e.clientX, e.clientY); } else { eigen = false; f.hoch(true); bewegt = 99; const [a, b] = [...Z.values()]; abst = hypot(a.x - b.x, a.y - b.y); } });
    flaeche.addEventListener('pointermove', e => { const p = Z.get(e.pointerId); if (!p) return; const dx = e.clientX - p.x, dy = e.clientY - p.y; p.x = e.clientX; p.y = e.clientY; if (Z.size >= 2) { const [a, b] = [...Z.values()], n = hypot(a.x - b.x, a.y - b.y); if (abst > 10 && n > 10) f.zoom(abst / n); abst = n; kamera.ziehe(dx * .5, dy * .5); return; } bewegt = max(bewegt, hypot(p.x - p.sx, p.y - p.sy)); if (eigen) { f.ziehen(p.x, p.y, dx, dy); return; } if (bewegt > 9) { if (!p.rechts && f.schieben && f.schieben(dx, dy)) return; kamera.ziehe(dx, dy); } });
    const ende = e => { const p = Z.get(e.pointerId); if (!p) return; Z.delete(e.pointerId); if (Z.size) return; const war = eigen; eigen = false; f.hoch(false, war && bewegt > 9); if (e.type === 'pointerup' && bewegt <= 9 && !p.rechts) { const j = performance.now(), d = j - zuletzt < 320; zuletzt = j; f.tipp(p.x, p.y, d); } }; flaeche.addEventListener('pointerup', ende); flaeche.addEventListener('pointercancel', ende);
    flaeche.addEventListener('wheel', e => { e.preventDefault(); f.zoom(e.deltaY > 0 ? 1.1 : .91); }, { passive: false }); flaeche.addEventListener('contextmenu', e => e.preventDefault());
    addEventListener('keydown', e => { if (/INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) return; const k = e.key.toLowerCase(); if ([' ', 'arrowup', 'arrowdown', 'arrowleft', 'arrowright', 'tab'].includes(k)) e.preventDefault(); if (!e.repeat) { this.tasten.add(k); f.taste(k); } }); addEventListener('keyup', e => this.tasten.delete(e.key.toLowerCase())); addEventListener('blur', () => { this.tasten.clear(); this.stick.x = this.stick.y = 0; });
  }
  knueppel(el, knopf) { let id = null; const setz = e => { const r = el.getBoundingClientRect(), m = r.width / 2; let x = (e.clientX - r.left - m) / (m * .72), y = (e.clientY - r.top - m) / (m * .72); const l = hypot(x, y); if (l > 1) { x /= l; y /= l; } this.stick.x = x; this.stick.y = y; knopf.style.transform = `translate(${x * m * .55}px,${y * m * .55}px)`; }, los = e => { if (e.pointerId !== id) return; id = null; this.stick.x = this.stick.y = 0; knopf.style.transform = ''; el.classList.remove('an'); }; el.addEventListener('pointerdown', e => { id = e.pointerId; el.setPointerCapture?.(id); el.classList.add('an'); setz(e); e.preventDefault(); }); el.addEventListener('pointermove', e => e.pointerId === id && setz(e)); el.addEventListener('pointerup', los); el.addEventListener('pointercancel', los); }
  /** Gewuenschte Laufrichtung in der Welt */
  richtung(dt) { const t = this.tasten, h = (...k) => k.some(x => t.has(x)); let x = this.stick.x + (h('d', 'arrowright') ? 1 : 0) - (h('a', 'arrowleft') ? 1 : 0), y = this.stick.y + (h('s', 'arrowdown') ? 1 : 0) - (h('w', 'arrowup') ? 1 : 0); if (h('q')) this.kamera.ziehe(-260 * dt, 0); if (h('c') && !this.kamera.bau) this.kamera.ziehe(260 * dt, 0); const l = hypot(x, y); if (l < .12) return null; if (l > 1) { x /= l; y /= l; } const a = this.kamera.dreh, s = sin(a), c = cos(a); return { x: x * c + y * s, z: -x * s + y * c }; }
}
