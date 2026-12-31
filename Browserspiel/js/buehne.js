// Zeigt sehr viele Dinge auf einmal: Gleiche Formen werden gemeinsam gezeichnet, Fernes vereinfacht, Unsichtbares weggelassen. Dazu Funken, Blaetter, Regen und Schnee.
import * as THREE from './three.module.min.js';
import { U, wenn, modell, fernform, gibt } from './modelle.js';
const { sin, cos, PI, random, floor, min, max, hypot } = Math;

export class Buehne {
  constructor(szene, stoff, guete) { this.szene = szene; this.stoff = stoff; this.sorten = new Map(); this.neu = true; this.v = new THREE.Vector3(); this.f = new THREE.Frustum(); this.M = new THREE.Matrix4(); this.letzt = new THREE.Vector3(1e9, 0, 0); this.lr = new THREE.Vector3(); this.weit = [52, 66, 84][guete]; this.nah = [11, 17, 26][guete]; this.zahl = 0; }
  sorte(n) {
    let s = this.sorten.get(n); if (s) return s; this.sorten.set(n, s = { n, d: [], form: null, nah: null, fern: null }); if (!gibt(n) && !modell(n)) { console.warn('Modell fehlt: ' + n); return s; }
    s.wartet = true; return s;
  }
  hole(s) { if (!s.wartet) return; s.wartet = false; wenn(s.n, g => { s.form = g; this.neu = true; }); }
  /** Stellt ein Ding auf und gibt es zurueck; o: {weit, klein, schatten} */
  stelle(n, x, y, z, ry = 0, g = 1, o = {}) { const d = { n, m: new Float32Array(16), x, y, z, ry, g, gy: o.gy || 1, da: true, weit: o.weit || 1, r: 0 }; this.rechne(d); this.sorte(n).d.push(d); this.neu = true; return d; }
  rechne(d) { const s = sin(d.ry) * d.g, c = cos(d.ry) * d.g; d.m.set([c, 0, -s, 0, 0, d.g * d.gy, 0, 0, s, 0, c, 0, d.x, d.y, d.z, 1]); this.neu = true; }
  weg(d) { const s = this.sorten.get(d.n), i = s.d.indexOf(d); if (i >= 0) { s.d[i] = s.d[s.d.length - 1]; s.d.pop(); } this.neu = true; }
  netz(s, art, n) { let k = s[art]; const form = art === 'nah' ? s.form : fernform(s.n); if (!k || k.instanceMatrix.count < n) { if (k) { this.szene.remove(k); k.dispose(); } k = s[art] = new THREE.InstancedMesh(form, this.stoff, max(4, floor(n * 1.6))); k.frustumCulled = false; k.matrixAutoUpdate = false; k.castShadow = art === 'nah'; k.receiveShadow = true; this.szene.add(k); } return k; }
  aktualisiere(cam, held) {
    cam.getWorldDirection(this.v); if (!this.neu && this.letzt.distanceToSquared(cam.position) < .5 && this.lr.distanceToSquared(this.v) < .0025) return; this.neu = false; this.letzt.copy(cam.position); this.lr.copy(this.v);
    this.f.setFromProjectionMatrix(this.M.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse)); const P = this.f.planes, hx = held.x, hz = held.z; let summe = 0;
    for (const s of this.sorten.values()) {
      let a = 0, b = 0; const D = s.d; if (!D.length && !s.nah && !s.fern) continue; if (s.wartet) { for (const d of D) if (hypot(d.x - hx, d.z - hz) < this.weit * d.weit) { this.hole(s); break; } continue; } if (!s.form) continue;
      const r0 = s.form.boundingSphere.radius + s.form.boundingSphere.center.length(), L = s.liste ||= []; L.length = 0;
      for (const d of D) { if (!d.da) continue; const e = hypot(d.x - hx, d.z - hz); if (e > this.weit * d.weit) continue; const r = r0 * d.g + 3; let drin = true; for (let i = 0; i < 4; i++) { const q = P[i]; if (q.normal.x * d.x + q.normal.y * d.y + q.normal.z * d.z + q.constant < -r) { drin = false; break; } } if (!drin) continue; if (e < this.nah + r0 * d.g * 2) { a++; L.push(d.m, null); } else { b++; L.push(null, d.m); } }
      const N = a ? this.netz(s, 'nah', a) : s.nah, F = b ? this.netz(s, 'fern', b) : s.fern; let i = 0, j = 0; for (let k = 0; k < L.length; k += 2) if (L[k]) N.instanceMatrix.array.set(L[k], 16 * i++); else F.instanceMatrix.array.set(L[k + 1], 16 * j++);
      for (const [q, n] of [[N, a], [F, b]]) if (q) { q.count = n; q.visible = n > 0; if (n) { q.instanceMatrix.clearUpdateRanges(); q.instanceMatrix.addUpdateRange(0, n * 16); q.instanceMatrix.needsUpdate = true; } } summe += a + b;
    } this.zahl = summe;
  }
}

// ---------------------------------------------------------------- Funken, Herzen, Blaetter, Konfetti
const FORMEN = ['punkt', 'stern', 'herz', 'blatt', 'tropfen', 'konfetti', 'rauch', 'bluete'];
function funkenbild() {
  const c = document.createElement('canvas'); c.width = 512; c.height = 64; const g = c.getContext('2d'); FORMEN.forEach((f, i) => {
    g.save(); g.translate(i * 64 + 32, 32); g.fillStyle = '#fff'; g.beginPath();
    if (f === 'punkt' || f === 'rauch') { const v = g.createRadialGradient(0, 0, 0, 0, 0, 30); v.addColorStop(0, 'rgba(255,255,255,1)'); v.addColorStop(f === 'punkt' ? .25 : .1, f === 'punkt' ? 'rgba(255,255,255,.9)' : 'rgba(255,255,255,.7)'); v.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = v; g.fillRect(-32, -32, 64, 64); }
    if (f === 'stern') { for (let k = 0; k < 10; k++) { const a = k * PI / 5 - PI / 2, r = k % 2 ? 11 : 28; g.lineTo(cos(a) * r, sin(a) * r); } g.fill(); } if (f === 'herz') { g.moveTo(0, 24); g.bezierCurveTo(-34, 0, -26, -28, 0, -11); g.bezierCurveTo(26, -28, 34, 0, 0, 24); g.fill(); }
    if (f === 'blatt') { g.moveTo(0, 27); g.quadraticCurveTo(-24, 0, 0, -27); g.quadraticCurveTo(24, 0, 0, 27); g.fill(); g.globalCompositeOperation = 'destination-out'; g.lineWidth = 2; g.globalAlpha = .5; g.moveTo(0, 24); g.lineTo(0, -20); g.stroke(); } if (f === 'tropfen') { g.moveTo(0, -26); g.bezierCurveTo(24, 6, 16, 26, 0, 26); g.bezierCurveTo(-16, 26, -24, 6, 0, -26); g.fill(); } if (f === 'konfetti') g.fillRect(-16, -24, 32, 48);
    if (f === 'bluete') for (let k = 0; k < 5; k++) { const a = k * PI * .4; g.beginPath(); g.ellipse(cos(a) * 14, sin(a) * 14, 14, 10, a, 0, 7); g.fill(); } g.restore();
  }); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
export class Funken {
  constructor(szene, n = 700) {
    this.n = n; this.t = []; const g = new THREE.InstancedBufferGeometry(), q = new THREE.PlaneGeometry(1, 1); g.index = q.index; g.setAttribute('position', q.attributes.position); g.setAttribute('uv', q.attributes.uv); this.a = new THREE.InstancedBufferAttribute(new Float32Array(n * 4), 4); this.b = new THREE.InstancedBufferAttribute(new Float32Array(n * 4), 4); this.c = new THREE.InstancedBufferAttribute(new Float32Array(n * 2), 2); g.setAttribute('wo', this.a); g.setAttribute('fa', this.b); g.setAttribute('dr', this.c); g.instanceCount = 0; this.g = g;
    const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { bild: { value: funkenbild() } }, vertexShader: 'attribute vec4 wo, fa; attribute vec2 dr; varying vec2 vu; varying vec4 vf; void main() { vu = vec2((uv.x + dr.y) / 8., uv.y); vf = fa; vec4 p = viewMatrix * vec4(wo.xyz, 1.); float c = cos(dr.x), s = sin(dr.x); p.xy += mat2(c, s, -s, c) * position.xy * wo.w; gl_Position = projectionMatrix * p; }', fragmentShader: 'uniform sampler2D bild; varying vec2 vu; varying vec4 vf; void main() { vec4 t = texture2D(bild, vu); if (t.a * vf.a < .02) discard; gl_FragColor = vec4(vf.rgb, t.a * vf.a);\n#include <colorspace_fragment>\n}' });
    this.netz = new THREE.Mesh(g, m); this.netz.frustumCulled = false; this.netz.renderOrder = 6; szene.add(this.netz); this.k = new THREE.Color();
  }
  eins(x, y, z, o = {}) { if (this.t.length >= this.n) this.t.shift(); this.k.set(o.farbe || '#fff'); this.t.push({ x, y, z, vx: o.vx || 0, vy: o.vy || 0, vz: o.vz || 0, g: o.fall ?? 0, l: o.dauer || 1, l0: o.dauer || 1, s: o.gross || .12, w: o.wachs || 0, form: FORMEN.indexOf(o.form || 'punkt'), d: random() * 6, dd: (o.dreh || 0) * (random() - .5), r: this.k.r, gr: this.k.g, b: this.k.b, a: o.deck || 1, zieh: o.zieh || 0, sch: o.schaukel || 0 }); }
  stoss(p, n, o, weit = 1) { for (let i = 0; i < n; i++) { const a = random() * PI * 2, e = random(); this.eins(p.x + cos(a) * e * .25 * weit, (p.y || 0) + random() * .2, p.z + sin(a) * e * .25 * weit, { ...o, farbe: Array.isArray(o.farbe) ? o.farbe[floor(random() * o.farbe.length)] : o.farbe, vx: cos(a) * (.3 + e) * weit, vz: sin(a) * (.3 + e) * weit, vy: (o.vy || 1) * (.6 + random() * .7), dauer: (o.dauer || 1) * (.7 + random() * .6), gross: (o.gross || .12) * (.7 + random() * .7) }); } }
  glitzer(p, n = 12) { this.stoss(p, n, { form: 'stern', farbe: ['#fff2a8', '#ffd24a', '#ffffff', '#ffc0dc'], vy: 1.5, fall: 1.6, dauer: 1, gross: .13, dreh: 6 }, .8); } herzen(p, n = 6) { this.stoss(p, n, { form: 'herz', farbe: ['#ff5a7a', '#ff8fa8', '#e8405a'], vy: .8, fall: -.1, dauer: 1.4, gross: .16 }, .35); } tropfen(p, n = 14) { this.stoss(p, n, { form: 'tropfen', farbe: ['#8fd8ff', '#c8efff', '#5ab4ea'], vy: 1.4, fall: 6, dauer: .6, gross: .08 }, .8); }
  blaetter(p, n = 8, f = ['#7fbc3a', '#a8d850', '#5a9a30']) { this.stoss(p, n, { form: 'blatt', farbe: f, vy: 1.5, fall: 3, dauer: .9, gross: .12, dreh: 9 }, .9); } staub(p, n = 6) { this.stoss(p, n, { form: 'rauch', farbe: ['#d8c09a', '#e8d8b8'], vy: .4, fall: .1, dauer: .7, gross: .22, wachs: .5, deck: .5 }, .7); }
  feuerwerk(x, y, z) { const f = ['#ff5a5a', '#ffd24a', '#6ad8ff', '#b88aff', '#7aff9a', '#ff8ad0'], c = f[floor(random() * 6)], e = f[floor(random() * 6)], n = 70, art = random(); for (let i = 0; i < n; i++) { const u = random() * 2 - 1, a = random() * PI * 2, r = Math.sqrt(1 - u * u), v = art < .3 ? 5 : 3.5 + random() * 2; this.eins(x, y, z, { form: art > .7 ? 'stern' : 'punkt', farbe: i % 3 ? c : e, vx: r * cos(a) * v, vy: u * v, vz: r * sin(a) * v, fall: 1.5, zieh: 1.3, dauer: 1.5 + random() * .8, gross: .42 }); } }
  bewege(dt) {
    const T = this.t; let i = 0; for (let k = 0; k < T.length; k++) { const p = T[k]; p.l -= dt; if (p.l <= 0) continue; p.vy -= p.g * dt; if (p.zieh) { const f = Math.exp(-p.zieh * dt); p.vx *= f; p.vy *= f; p.vz *= f; } p.x += (p.vx + (p.sch ? sin(p.l * 3 + p.d) * p.sch : 0)) * dt; p.y += p.vy * dt; p.z += p.vz * dt; p.d += p.dd * dt; p.s += p.w * dt; T[i] = p; const e = min(1, p.l / p.l0 * 2.5) * p.a; this.a.setXYZW(i, p.x, p.y, p.z, p.s); this.b.setXYZW(i, p.r, p.gr, p.b, e); this.c.setXY(i, p.d, p.form); i++; } T.length = i; this.g.instanceCount = i; this.netz.visible = i > 0; this.a.needsUpdate = this.b.needsUpdate = this.c.needsUpdate = true;
  }
}
/** Regen und Schnee fallen immer rund um die Kamera */
export class Wetter {
  constructor(szene, n) {
    const b = r => { const g = new THREE.InstancedBufferGeometry(), q = new THREE.PlaneGeometry(1, 1); g.index = q.index; g.setAttribute('position', q.attributes.position); g.setAttribute('uv', q.attributes.uv); const o = new Float32Array(n * 4); for (let i = 0; i < n * 4; i++) o[i] = random(); g.setAttribute('platz', new THREE.InstancedBufferAttribute(o, 4)); g.instanceCount = n; const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { zeit: U.zeit, held: U.held, kraft: { value: 0 } }, vertexShader: `attribute vec4 platz; uniform float zeit, kraft; uniform vec3 held; varying vec2 vu; varying float va; void main() { vu = uv; vec3 L = vec3(22., 11., 22.); vec3 p = platz.xyz * L; ${r ? 'p.y -= zeit * (11. + platz.w * 4.); p.x += zeit * 1.2;' : 'p.y -= zeit * (.7 + platz.w * .7); p.x += sin(zeit * .7 + platz.w * 40.) * .6 + zeit * .3; p.z += cos(zeit * .5 + platz.w * 70.) * .5;'} vec3 h = held + vec3(0., 3.5, 0.); p = h + mod(p - h, L) - L * .5; va = step(platz.w, kraft); vec4 v = viewMatrix * vec4(p, 1.); v.xy += position.xy * ${r ? 'vec2(.018, .55)' : 'vec2(.05 + platz.w * .05)'}; gl_Position = projectionMatrix * v; }`, fragmentShader: `varying vec2 vu; varying float va; uniform float zeit; void main() { if (va < .5) discard; ${r ? 'float a = (1. - abs(vu.x * 2. - 1.)) * smoothstep(0., .5, vu.y) * .42; gl_FragColor = vec4(.80, .90, 1., a);' : 'float a = smoothstep(.5, .15, length(vu - .5)); gl_FragColor = vec4(1., 1., 1., a * .9);'} }` }); const k = new THREE.Mesh(g, m); k.frustumCulled = false; k.renderOrder = 5; k.visible = false; szene.add(k); return k; }; this.regen = b(1); this.schnee = b(0);
  }
  stimme(r, s) { for (const [k, v] of [[this.regen, r], [this.schnee, s]]) { k.visible = v > .02; k.material.uniforms.kraft.value = v; } }
}
