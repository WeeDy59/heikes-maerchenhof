// Startet das Spiel und zeigt ehrlich, wie weit das Laden ist.
const L = document.getElementById('laden'), B = L.querySelector('.ladebalken b'), T = document.getElementById('ladetext');
const zeig = (a, t) => { B.style.width = Math.round(a * 100) + '%'; if (t) T.textContent = t; };
const fehler = t => { L.classList.add('fehler'); T.textContent = t; };
const start = async () => {
  const c = document.createElement('canvas'); if (!c.getContext('webgl2')) return fehler('Dein Browser kann hier leider keine 3D-Bilder zeigen. Probier es bitte mit einem aktuellen Chrome, Firefox, Edge oder Safari.');
  if (typeof DecompressionStream === 'undefined') return fehler('Dein Browser ist leider zu alt für das Tal. Mit einem aktuellen Browser klappt es.');
  try { const { los } = await import('./spiel.js'); await los(zeig); L.classList.add('weg'); setTimeout(() => L.remove(), 900); } catch (e) { console.error(e); fehler('Da ist beim Laden etwas schiefgegangen. Lade die Seite bitte noch einmal neu.'); }
};
const h = window.claude && window.claude.hot; if (h && h.ready) h.ready(start); else start();
