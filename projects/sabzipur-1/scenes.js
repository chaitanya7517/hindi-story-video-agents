// सब्ज़ीपुर भाग 1 — vertical 3D Short: FLUX pictures with punchy camera moves, a quick zoom "punch" on each cut,
// bright colors, big subtitles, a hook title and a "भाग 2" end card.
const CONFIG = { storyScenes: [], endExtra: 2.5 };
const CAST = { Dadi: { hindi: '' }, Chhotu: { hindi: 'छोटू', color: '#ff6b6b' }, Mirchi: { hindi: 'मिर्ची मौसी', color: '#7dff7a' }, Kaddu: { hindi: 'दादा कद्दू', color: '#ffb347' } };
const P = '/projects/sabzipur-1/';
const IMG = {};
const load = src => new Promise(r => { const im = new Image(); im.onload = () => r(im); im.onerror = () => r(null); im.src = src; });
const ready = Promise.all(Array.from({ length: 8 }, (_, i) => 'p' + String(i + 1).padStart(2, '0')).map(async id => { const im = await load(P + 'images/' + id + '.png'); if (im) IMG[id] = im; }));
const _setup = window.setup;
window.setup = async d => { await ready; for (const s of d.storyboard.shots) s.set = s.id; window.SB = Object.fromEntries(d.storyboard.shots.map(s => [s.id, s])); return _setup(d); };
const MOVES = [[1.02, 1.16, 0, -30], [1.15, 1.03, 20, 20], [1.0, 1.14, -25, 0], [1.12, 1.0, 0, 30], [1.03, 1.17, 15, -20], [1.14, 1.02, -20, 10]];
function cover(im, k, move, punch) {
  const [z0, z1, dx, dy] = move, e = ease(k) * .7 + k * .3, z = lerp(z0, z1, e) * punch;
  const base = Math.max(W / im.width, H / im.height), w = im.width * base * z, h = im.height * base * z;
  ctx.drawImage(im, W / 2 - w / 2 + dx * (e - .5) * 2, H / 2 - h / 2 + dy * (e - .5) * 2, w, h);
}
const SCENES = {};
for (let n = 1; n <= 3; n++) SCENES[n] = {
  cam: [W / 2, H / 2, 1], camAt: () => [W / 2, H / 2, 1],
  draw(T, sh) {
    const s = SB[sh.id], k = clamp((T - sh.start + .4) / (sh.end - sh.start + .8)), i = parseInt(sh.id.slice(1));
    const punch = 1 + .06 * Math.exp(-Math.max(0, T - sh.start) * 6);     // quick zoom-out "punch" on every cut
    if (IMG[s.image]) cover(IMG[s.image], k, MOVES[i % MOVES.length], punch); else rect(0, 0, W, H, '#111');
    const g = ctx.createRadialGradient(W / 2, H / 2, H * .35, W / 2, H / 2, H * .75); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,.3)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  },
};
function topText(txt, y, size, fill, a) {
  if (a <= 0) return; ctx.save(); ctx.globalAlpha = a; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = `800 ${size}px Baloo`; ctx.lineJoin = 'round';
  ctx.lineWidth = size * .16; ctx.strokeStyle = '#000'; ctx.strokeText(txt, W / 2, y); ctx.fillStyle = fill; ctx.fillText(txt, W / 2, y); ctx.restore();
}
function overlays(T) {
  const a1 = Math.min(clamp(T / .3), 1 - clamp((T - 4.2) / .5));
  topText('बाढ़ में बहा छोटू!', 260, 120, '#ffe600', a1);
  const e = END - 2.5, a2 = clamp((T - (e - 4)) / .4);
  topText('भाग 2 जल्द आ रहा है…', 260, 92, '#ffffff', a2);
  topText('सब्सक्राइब करें', 380, 80, '#ffe600', a2);
}
