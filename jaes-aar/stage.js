// Analytical attention width from the JAES protocol: 0.39982 * separation
// through 120 degrees, then the exact wrapped-angle optimum (João Colombari's
// sigma_experiment.py). Kept in one place for the scene drawing and the gain law.
function attentionSigma(separationDeg) {
  const sep = Math.abs(((separationDeg % 360) + 540) % 360 - 180);
  if (sep < .001) return 0;
  if (sep <= 120) return .39982029255546003 * sep;
  const integral = (lo, hi, sigma) => sigma * Math.sqrt(Math.PI / 2) *
    (erf(hi / (Math.SQRT2 * sigma)) - erf(lo / (Math.SQRT2 * sigma)));
  const score = sigma => {
    const target = integral(-sep / 2, sep / 2, sigma);
    const interferer = integral(360 - 1.5 * sep, 180, sigma) + integral(sep / 2, 180, sigma);
    return (target - interferer) / sep;
  };
  let lo = .1, hi = 180, a = lo + .3819660112501051 * (hi - lo), b = lo + .6180339887498949 * (hi - lo);
  let fa = score(a), fb = score(b);
  for (let i = 0; i < 80; i++) {
    if (fa < fb) {lo = a; a = b; fa = fb; b = lo + .6180339887498949 * (hi - lo); fb = score(b);}
    else {hi = b; b = a; fb = fa; a = lo + .3819660112501051 * (hi - lo); fa = score(a);}
  }
  return (lo + hi) / 2;
}
function erf(x) {
  const sign = x < 0 ? -1 : 1;
  x = Math.abs(x);
  const t = 1 / (1 + .3275911 * x);
  const y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t
    - .284496736) * t + .254829592) * t * Math.exp(-x * x);
  return sign * y;
}

// Top-down technical view: x points right, z points forward (up). Azimuth 0 is
// the front, positive azimuth turns right. The attention lobe is the Gaussian
// gain law centred on the head yaw; the source markers stay fixed in the room.
function drawStage(canvas, pose) {
  const ctx = canvas.getContext('2d');
  const {width:w, height:h} = canvas.getBoundingClientRect();
  const scale = Math.min(devicePixelRatio || 1, 2);
  canvas.width = Math.round(w * scale);
  canvas.height = Math.round(h * scale);
  ctx.setTransform(scale, 0, 0, scale, 0, 0);
  ctx.clearRect(0, 0, w, h);
  const cx = w * .5, cy = h * .53, R = Math.min(w * .36, h * .40);
  const rad = a => a * Math.PI / 180;
  const wrap = a => ((a % 360) + 540) % 360 - 180;
  const point = (a, r) => [cx + r * Math.sin(rad(a)), cy - r * Math.cos(rad(a))];

  // Range rings and 30-degree bearings.
  ctx.save();
  ctx.strokeStyle = 'rgba(0,71,225,.14)';
  ctx.lineWidth = 1;
  for (const r of [.35, .70, 1]) {
    ctx.beginPath();
    ctx.arc(cx, cy, R * r, 0, 2 * Math.PI);
    ctx.stroke();
  }
  for (let a = 0; a < 360; a += 30) {
    const [x, y] = point(a, R);
    ctx.beginPath();
    ctx.moveTo(cx, cy);
    ctx.lineTo(x, y);
    ctx.stroke();
  }
  ctx.fillStyle = '#667085';
  ctx.font = '10px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace';
  ctx.textAlign = 'center';
  ctx.fillText('90°', cx + R + 14, cy + 3);
  ctx.fillText('−90°', cx - R - 16, cy + 3);

  const separation = Math.abs(wrap(pose.target - pose.interferer));
  const sigma = attentionSigma(separation);
  if (sigma > 0) {
    const shape = [];
    for (let a = 0; a <= 360; a += 2) {
      const gain = Math.exp(-.5 * (wrap(a - pose.head) / sigma) ** 2);
      shape.push(point(a, R * (.10 + .90 * gain)));
    }
    ctx.beginPath();
    shape.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y));
    ctx.closePath();
    const fill = ctx.createRadialGradient(cx, cy, R * .04, cx, cy, R);
    fill.addColorStop(0, 'rgba(0,71,225,.02)');
    fill.addColorStop(1, 'rgba(0,71,225,.13)');
    ctx.fillStyle = fill;
    ctx.fill();
    ctx.strokeStyle = 'rgba(0,71,225,.42)';
    ctx.lineWidth = 1.2;
    ctx.stroke();
    const [ex, ey] = point(pose.head, R);
    ctx.setLineDash([4, 5]);
    ctx.strokeStyle = 'rgba(0,71,225,.55)';
    ctx.beginPath();
    ctx.moveTo(cx, cy);
    ctx.lineTo(ex, ey);
    ctx.stroke();
    ctx.setLineDash([]);
  }

  if (separation > 4 && separation < 356) {
    const r = R * .47, start = rad(pose.interferer - 90), delta = rad(wrap(pose.target - pose.interferer));
    ctx.beginPath();
    ctx.arc(cx, cy, r, start, start + delta, delta < 0);
    ctx.strokeStyle = 'rgba(180,83,9,.55)';
    ctx.lineWidth = 1;
    ctx.setLineDash([2, 4]);
    ctx.stroke();
    ctx.setLineDash([]);
    const [mx, my] = point(pose.interferer + wrap(pose.target - pose.interferer) / 2, r + 13);
    ctx.fillStyle = '#b45309';
    ctx.font = '10px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace';
    ctx.textAlign = 'center';
    ctx.fillText('Δ ' + separation.toFixed(0) + '°', mx, my + 3);
  }

  function source(a, color, label) {
    const [x, y] = point(a, R * .92);
    ctx.beginPath();
    ctx.arc(x, y, 7, 0, 2 * Math.PI);
    ctx.fillStyle = color;
    ctx.fill();
    ctx.beginPath();
    ctx.arc(x, y, 11, 0, 2 * Math.PI);
    ctx.strokeStyle = color + '88';
    ctx.lineWidth = 1.5;
    ctx.stroke();
    const close = separation < 28;
    const [lx, ly] = point(a, R * .92 + (close ? 24 : 18));
    ctx.fillStyle = color;
    ctx.font = 'bold 10px monospace';
    ctx.textAlign = 'center';
    ctx.fillText(label, lx, ly + (close ? (label.endsWith('A') ? -7 : 7) : 3));
  }
  source(pose.target, '#8aedbb', 'SOURCE A');
  source(pose.interferer, '#ffc686', 'SOURCE B');

  // Listener: a top-down head with a nose/heading arrow.
  const [hx, hy] = point(pose.head, R * .30);
  ctx.beginPath();
  ctx.arc(cx, cy, 10, 0, 2 * Math.PI);
  ctx.fillStyle = '#dce9e4';
  ctx.fill();
  ctx.strokeStyle = 'rgba(220,233,228,.92)';
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.moveTo(cx, cy);
  ctx.lineTo(hx, hy);
  ctx.stroke();
  const heading = Math.atan2(hy - cy, hx - cx);
  ctx.beginPath();
  ctx.moveTo(hx, hy);
  ctx.lineTo(hx - 8 * Math.cos(heading - .5), hy - 8 * Math.sin(heading - .5));
  ctx.lineTo(hx - 8 * Math.cos(heading + .5), hy - 8 * Math.sin(heading + .5));
  ctx.closePath();
  ctx.fillStyle = '#b9f6c8';
  ctx.fill();
  ctx.fillStyle = 'rgba(220,233,228,.85)';
  ctx.font = '10px monospace';
  ctx.textAlign = 'center';
  ctx.fillText('HEAD', cx, cy + 25);
  ctx.restore();
}
