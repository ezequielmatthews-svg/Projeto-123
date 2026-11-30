/* ============================================================
   APARTAMENTO 43 · PARTE 2 — de 3:17:00 a 3:18:00; alguém que você não vê segura a porta com você
   (colado depois de quem.js, celia.js e da versão "parte 2" do apto43.js)
   ============================================================ */
const BREATH = [3.0, 4.6, 27.6, 29.4, 31.2, 47.2, 48.8, 50.4];   // as respirações do seu lado
// 1) o escuro: você de costas olhando a porta; do seu lado, no vazio, o vapor de uma respiração
function drawEscuro(d, f, o, pass) {
  const t = d / FPS, day = !!o.day, sw = Math.sin(t * 2.2) * (day ? 9 : 1.5);
  if (pass === 'base') {
    rect(-140, -160, 820, 730, day ? '#b8b2a6' : '#151317');
    cel(dense([[-140, 360], [680, 360], [680, 570], [-140, 570]], 20), day ? '#8a7058' : '#1e1a18', null, 3400, { lw: 1.6 });
    cel(dense([[380, -20], [540, -20], [540, 362], [380, 362]], 12), day ? '#7a6450' : '#241d18', day ? '#5e4c3c' : '#1a1410', 3401, { sh: 5 });   // a porta
    cel(circ(400, 200, 7, 7, 8), day ? '#c8ad6a' : '#3a3020', null, 3402, { lw: 1.6 });
    if (day) {
      cel(dense([[-140, 40], [40, 40], [40, 250], [-140, 250]], 10), '#e8ecef', null, 3403, { lw: 2.4 });   // janela com sol
      [[60, 290, 110, 74], [190, 300, 90, 62]].forEach(([x, y, w, h], i) => cel(dense([[x, y], [x + w, y], [x + w, y + h], [x, y + h]], 10), '#b8956a', '#957550', 3404 + i, { sh: 4 }));
    } else {
      // você, de costas, no canto da imagem
      cel(dense([[-140, 570], [-140, 330], [-40, 290], [80, 300], [160, 360], [200, 570]], 14), '#0a090b', null, 3410, { lw: 1.4 });
      cel(circ(40, 250, 74, 84, 18), '#0c0b0d', null, 3411, { lw: 1.4 });
    }
  } else if (pass === 'light') {
    if (day) { const rg = c.createRadialGradient(-60, 140, 0, -60, 140, 620); rg.addColorStop(0, 'rgba(255,246,220,.55)'); rg.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = rg; c.fillRect(-140, -160, 820, 730); }
    else { const rg = c.createRadialGradient(460, 370, 0, 460, 370, 260); rg.addColorStop(0, 'rgba(255,225,170,.22)'); rg.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = rg; c.fillRect(-140, -160, 820, 730); }
  } else {
    c.save();
    // a corrente dourada (no dia, balança sozinha)
    for (let i = 0; i < 8; i++) { const k = i / 7, x = lerp(530, 470 + sw, k), y = 150 + Math.sin(k * Math.PI) * (day ? 34 : 4) + k * (day ? 30 : 0); c.fillStyle = 'rgba(230,180,70,.9)'; c.beginPath(); c.ellipse(x, y, 6, 4, k * 3 + i, 0, 7); c.fill(); }
    if (!day) {
      c.globalCompositeOperation = 'lighter';
      c.fillStyle = 'rgba(255,225,170,.6)'; c.fillRect(384, 360, 154, 4);                     // a fresta embaixo da porta
      BREATH.forEach(tb => { const a = t - tb; if (a < 0 || a > 1.6) return; const k = a / 1.6;   // o vapor de alguém respirando do seu lado
        for (let i = 0; i < 6; i++) { const rg = c.createRadialGradient(0, 0, 0, 0, 0, 30 + k * 60); rg.addColorStop(0, `rgba(190,215,255,${.22 * (1 - k)})`); rg.addColorStop(1, 'rgba(190,215,255,0)');
          c.save(); c.translate(250 + k * 50 + i * 6, 210 - k * 30 + Math.sin(i) * 8); c.fillStyle = rg; c.beginPath(); c.arc(0, 0, 30 + k * 60, 0, 7); c.fill(); c.restore(); } });
    }
    c.restore();
  }
}
// 2) a corrente esticada: a porta forçando de fora, um fio de robe vermelho na fresta; ninguém segurando
function drawCorrente(d, f, o, pass) {
  const t = d / FPS, push = .5 + .5 * Math.sin(t * 3.1) * Math.sin(t * 1.3), vib = Math.sin(d * 2.7) * 1.6;
  const gap = 34 + push * 8;
  if (pass === 'base') {
    rect(-140, -160, 820, 730, '#2a2422');
    cel(box(420, -60, 260, 600), '#5e5248', '#4a4038', 3500, { sh: 6 });                    // batente / parede
    cel(box(400 - gap, -60, 20, 600), '#3a3028', null, 3501, { lw: 1.6 });
    rect(400 - gap + 18, -60, gap - 18, 600, '#0a0808');                                      // a fresta escura
    c.save(); c.translate(-gap * .4, 0);
    cel(box(-100, -60, 470, 600), WOOD, WOODSH, 3502, { sh: 8 }); woodGrain(-80, -40, 440, 560, 3510, 18);   // a porta
    c.restore();
    cel(box(300 - gap * .4, 180, 60, 40, 4), BRASS, BRASSSH, 3520, { sh: 2 });               // trilho na porta
    cel(box(440, 186, 40, 26, 4), BRASS, BRASSSH, 3521, { sh: 2 });                          // placa na parede
  } else if (pass === 'light') {
    const rg = c.createRadialGradient(390, 200, 0, 390, 200, 300); rg.addColorStop(0, 'rgba(255,225,170,.3)'); rg.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = rg; c.fillRect(-140, -160, 820, 730);
  } else {
    c.save();
    c.fillStyle = 'rgba(160,26,44,.85)'; c.fillRect(400 - gap + 22, 120 + Math.sin(t * .8) * 6, Math.max(4, gap - 28), 240);   // o robe vermelho na fresta
    const x0 = 330 - gap * .4, x1 = 460;
    for (let i = 0; i <= 10; i++) { const k = i / 10, x = lerp(x0, x1, k), y = 200 + Math.sin(k * Math.PI) * vib; c.fillStyle = 'rgba(232,182,70,.95)'; c.beginPath(); c.ellipse(x, y, 8, 5, (i % 2) * 1.57, 0, 7); c.fill(); }   // a corrente esticada, tremendo
    c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(255,225,170,.5)'; c.fillRect(400 - gap + 18, 520, gap - 18, 6);
    c.restore();
  }
}
ENVS.escuro = drawEscuro; ENVS.corrente = drawCorrente;
