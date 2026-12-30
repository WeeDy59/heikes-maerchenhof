// Laedt die 3D-Modelle und liefert das gemeinsame Material (gemalte Farben, Glanz, Wind, Lichtsaum).
import * as THREE from './three.module.min.js';

export const U = { zeit: { value: 0 }, wind: { value: 1 }, nass: { value: 0 }, nacht: { value: 0 }, held: { value: new THREE.Vector3() } };

/** Ein Material fuer alles: Farbe je Ecke, Art der Flaeche je Ecke (0 matt, 1 Laub, 2 Glanz, 3 Metall, 4 Licht, 5 Wasser, 6 Glas). */
export function stoff(o = {}) {
  const m = new THREE.MeshLambertMaterial({ color: o.farbe ?? 0xffffff, side: THREE.DoubleSide, transparent: !!o.durchsichtig, opacity: o.deckkraft ?? 1 });
  if (o.depthWrite === false) m.depthWrite = false;
  m.userData.u = o.u || {};
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, { zeit: U.zeit, wind: U.wind, nacht: U.nacht }, m.userData.u);
    s.vertexShader = s.vertexShader
      .replace('#include <common>', `#include <common>
        attribute vec4 farbe; attribute float art; varying vec3 vFarbe; varying float vArt; varying vec3 vBlick; varying vec3 vN2;
        uniform float zeit, wind;
        ${o.kopfV || ''}`)
      .replace('#include <begin_vertex>', `#include <begin_vertex>
        vFarbe = farbe.rgb * farbe.rgb; vArt = art;
        ${o.vor || ''}
        #ifdef USE_INSTANCING
          vec3 ort = (modelMatrix * instanceMatrix * vec4(position, 1.)).xyz;
        #else
          vec3 ort = (modelMatrix * vec4(position, 1.)).xyz;
        #endif
        ${o.ruhig ? '' : `if (art > .5 && art < 1.5) { float h = max(0., transformed.y); float w = sin(zeit * 1.7 + ort.x * .9 + ort.z * .7) + .5 * sin(zeit * 3.9 + ort.x * 2.3 + ort.y * 1.7); transformed.xz += vec2(w * .016, w * .011) * min(h, 1.6) * wind; }`}
        ${o.nach || ''}`)
      .replace('#include <defaultnormal_vertex>', `#include <defaultnormal_vertex>
        vN2 = normalize(transformedNormal);`)
      .replace('#include <project_vertex>', `#include <project_vertex>
        vBlick = -mvPosition.xyz;`);
    s.fragmentShader = s.fragmentShader
      .replace('#include <common>', `#include <common>
        varying vec3 vFarbe; varying float vArt; varying vec3 vBlick; varying vec3 vN2; uniform float nacht; uniform float zeit;
        ${o.kopfF || ''}`)
      .replace('#include <color_fragment>', `#include <color_fragment>
        diffuseColor.rgb *= vFarbe; ${o.farbeF || ''}`)
      .replace('#include <normal_fragment_begin>', `vec3 normal = normalize(vNormal); vec3 nonPerturbedNormal = normal;`)
      .replace('#include <opaque_fragment>', `
        vec3 bl = normalize(vBlick), nn = normalize(vNormal); float rand = pow(1. - clamp(dot(bl, nn), 0., 1.), 3.);
        outgoingLight += diffuseColor.rgb * rand * (vArt > .5 && vArt < 1.5 ? .10 : .30) * (1. - nacht * .7);
        #if NUM_DIR_LIGHTS > 0
          vec3 hv = normalize(bl + directionalLights[0].direction); float gl = max(dot(nn, hv), 0.);
          if (vArt > 1.5 && vArt < 2.5) outgoingLight += directionalLights[0].color * (.16 * pow(gl, 46.) + .05 * pow(gl, 9.));
          else if (vArt > 2.5 && vArt < 3.5) outgoingLight = outgoingLight * .92 + directionalLights[0].color * diffuseColor.rgb * (.55 * pow(gl, 22.)) + diffuseColor.rgb * rand * .5;
          else if (vArt > 4.5) outgoingLight += directionalLights[0].color * .3 * pow(gl, 60.) + vec3(.10, .16, .20) * rand;
          else if (vArt > .5 && vArt < 1.5) outgoingLight += diffuseColor.rgb * directionalLights[0].color * .10 * pow(max(dot(-bl, directionalLights[0].direction), 0.), 3.);
        #endif
        if (vArt > 3.5 && vArt < 4.5) outgoingLight = diffuseColor.rgb * (1.05 + nacht * 1.1);
        ${o.endeF || ''}
        #include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => JSON.stringify([o.vor, o.nach, o.kopfV, o.kopfF, o.farbeF, o.endeF, o.ruhig]);
  return m;
}

export function geometrie(pos, nrm, art, farbe, index) {
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  g.setAttribute('normal', new THREE.BufferAttribute(nrm, 3, nrm instanceof Int8Array));
  g.setAttribute('art', new THREE.BufferAttribute(art, 1));
  g.setAttribute('farbe', new THREE.BufferAttribute(farbe, 4, true));
  if (index) g.setIndex(new THREE.BufferAttribute(index, 1));
  g.computeBoundingSphere(); g.computeBoundingBox();
  return g;
}

function entpacke(h, buf, o) {
  const n = h.v, d = new DataView(buf, o, n * 16), p = new Float32Array(n * 3), q = new Int8Array(n * 3), a = new Uint8Array(n), c = new Uint8Array(n * 4);
  for (let i = 0; i < n; i++) {
    const b = i * 16;
    for (let k = 0; k < 3; k++) { p[i * 3 + k] = h.lo[k] + d.getUint16(b + k * 2, true) / 65535 * h.sz[k]; q[i * 3 + k] = d.getInt8(b + 8 + k); c[i * 4 + k] = d.getUint8(b + 12 + k); }
    a[i] = d.getInt8(b + 11); c[i * 4 + 3] = 255;
  }
  const ix = n < 65536 ? new Uint16Array(buf.slice(o + n * 16, o + n * 16 + h.t * 6)) : new Uint32Array(buf.slice(o + n * 16, o + n * 16 + h.t * 12));
  return geometrie(p, q, a, c, ix);
}

const fertig = new Map(), warten = new Map(), paket = new Map(), laden = new Map();
let verzeichnis = null, basis = 'modelle/';

export async function verzeichnisLaden(b = 'modelle/') { basis = b; verzeichnis = await (await fetch(b + 'verzeichnis.json')).json(); for (const p of verzeichnis.pakete) for (const n of p.namen) paket.set(n, p.datei); return verzeichnis; }

export async function paketLaden(datei, melde) {
  if (laden.has(datei)) return laden.get(datei);
  const v = (async () => {
    for (let versuch = 0; ; versuch++) try {
      const r = await fetch(basis + datei); if (!r.ok) throw new Error(r.status);
      let buf;
      if (melde && r.body) { const t = [], l = r.body.getReader(); let n = 0; for (;;) { const { done, value } = await l.read(); if (done) break; t.push(value); n += value.length; melde(n); } const u = new Uint8Array(n); let o = 0; for (const x of t) { u.set(x, o); o += x.length; } buf = u.buffer; }
      else buf = await r.arrayBuffer();
      const zip = new Uint8Array(buf); if (zip[0] === 31 && zip[1] === 139) buf = await new Response(new Blob([buf]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
      const kopf = new DataView(buf).getUint32(0, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, kopf))); let o = 4 + kopf; o += (4 - o % 4) % 4;
      for (const m of h) { fertig.set(m.name, entpacke(m, buf, o)); o += m.v * 16 + m.t * (m.v < 65536 ? 6 : 12); o += (4 - o % 4) % 4; const w = warten.get(m.name); if (w) { warten.delete(m.name); w.forEach(f => f(fertig.get(m.name))); } }
      return;
    } catch (e) { if (versuch > 4) { laden.delete(datei); throw e; } await new Promise(f => setTimeout(f, 600 * (versuch + 1))); }
  })();
  laden.set(datei, v); v.catch(() => {}); return v;
}

export const gibt = n => paket.has(n) || fertig.has(n);
export const modell = n => fertig.get(n);
export function setzeModell(n, g) { fertig.set(n, g); }
/** Ruft f auf, sobald das Modell da ist (sofort, wenn es schon geladen ist). */
export function wenn(n, f) {
  const g = fertig.get(n); if (g) { f(g); return; }
  if (!paket.has(n)) return;
  if (!warten.has(n)) warten.set(n, []); warten.get(n).push(f); paketLaden(paket.get(n)).catch(() => {});
}
