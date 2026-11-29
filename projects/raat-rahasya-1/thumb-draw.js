(() => {
  // v2: one huge scared face + 2 huge words on a solid dark panel (readable at phone size)
  const c = mainCtx; c.setTransform(1, 0, 0, 1, 0, 0);
  c.fillStyle = '#05030f'; c.fillRect(0, 0, W, H);
  const im = IMG.p01, s = 4.2, fx = 448, fy = 345;            // Pari's face in picture p01
  c.save(); c.beginPath(); c.moveTo(0, 0); c.lineTo(1080, 0); c.lineTo(940, H); c.lineTo(0, H); c.clip();
  c.drawImage(im, 500 - fx * s, 470 - fy * s, im.width * s, im.height * s);
  c.restore();
  // bright red slanted edge between face and text panel
  c.fillStyle = '#ff1f1f'; c.beginPath(); c.moveTo(1080, 0); c.lineTo(1120, 0); c.lineTo(980, H); c.lineTo(940, H); c.fill();
  // glow behind words
  const gl = c.createRadialGradient(1450, 540, 0, 1450, 540, 600); gl.addColorStop(0, 'rgba(120,30,200,.45)'); gl.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = gl; c.fillRect(940, 0, 980, H);
  const big = (txt, x, y, size, fill) => {
    c.save(); c.font = `800 ${size}px Baloo`; c.textAlign = 'center'; c.lineJoin = 'round';
    c.lineWidth = size * .14; c.strokeStyle = '#000'; c.strokeText(txt, x, y);
    c.fillStyle = fill; c.fillText(txt, x, y); c.restore();
  };
  big('पायल', 1470, 470, 330, '#ffe600');
  big('किसकी?', 1460, 820, 250, '#ffffff');
})();
