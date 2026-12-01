/* ============================================================
   O ÁLBUM DA MINHA AVÓ — fotos de família (1987 → hoje); a mesma mulher no fundo, cada ano mais perto
   (colado depois das ferramentas e personagens do censo1.js; cada "plano" é uma foto parada)
   ============================================================ */
const PAI = { skin: '#c49270', skinSh: '#9c6e52', hair: '#2a201a', hairSh: '#16110d', style: 'short', shirt: '#6a7e96', shirtSh: '#4e5e72', mustache: 1 };
const MAE = { skin: '#d0a080', skinSh: '#a87c60', hair: '#4a2a1a', hairSh: '#2a160c', style: 'bun', shirt: '#b8506a', shirtSh: '#8e3a50' };
const MENINO = { skin: '#c99a78', skinSh: '#a07656', hair: '#3a2416', hairSh: '#1e120a', style: 'kid', kid: 1, shirt: '#e0b040', shirtSh: '#b08a28' };
const TIO = { skin: '#b88660', skinSh: '#906444', hair: '#1a1410', hairSh: '#0c0a08', style: 'cap', shirt: '#4a8a5a', shirtSh: '#346a42', mustache: 1 };
const VO = { skin: '#c09070', skinSh: '#987056', hair: '#e6e2da', hairSh: '#bab4aa', style: 'white', shirt: '#6a5a78', shirtSh: '#4e4060', shawl: '#8a7a6a', shawlSh: '#6a5c4e', old: 1 };
// ela: vestido escuro, cabelo comprido, o rosto sempre borrado (nunca dá pra ver)
function mulher(x, y, s, id, arm) {
  const B = new M().t(x, y).s(s), DRESS = '#1e1b20', DRESS2 = '#141216', HAIR = '#121012', SKIN = '#cfc6b8';
  cel(B.map(dn([[-30, -74], [-8, -84], [14, -82], [30, -68], [34, -20], [30, 24], [18, 34], [-18, 34], [-30, 24], [-34, -20]], 6)), HAIR, null, id, { lw: 1 });   // cabelo comprido (atrás)
  cel(B.map(dn([[-6, -18], [6, -18], [7, 4], [-7, 4]], 4)), SKIN, '#a89e90', id + 1, { lw: 1 });                                                         // pescoço
  const L = arm ? [[28, 8], [64, 40], arm] : [[28, 8], [36, 60], [34, 112]];
  cel(B.map(limb([[-28, 8], [-36, 60], [-34, 112]], [15, 12, 10])), DRESS2, null, id + 2, { lw: 1.2 });                                                 // braço esquerdo, caído
  cel(B.map(dn([[-24, 0], [24, 0], [32, 20], [24, 70], [20, 92], [48, 210], [-48, 210], [-20, 92], [-24, 70], [-32, 20]], 6)), DRESS, DRESS2, id + 3, { sh: 4, lw: 1.4 });   // vestido
  cel(B.map(limb(L, [15, 12, 10])), DRESS2, null, id + 4, { lw: 1.2 });                                                                                  // braço direito
  [[-34, 118], L[2]].forEach(([hx, hy], i) => cel(B.map(circ(hx, hy + (i || arm ? 4 : 6), 8, 10, 8)), SKIN, '#a89e90', id + 5 + i, { lw: 1 }));        // as mãos, pálidas
  [[-26, 0], [24, 0]].forEach(([hx], i) => cel(B.map(dn([[hx - 6, -30], [hx + 6, -30], [hx + 8, 30], [hx - 8, 30]], 4)), HAIR, null, id + 7 + i, { lw: .8 }));   // mechas caindo nos ombros
  const P = B.p(0, -44), r = 20 * s;
  const g = c.createRadialGradient(P[0], P[1], 0, P[0], P[1], r * 1.4); g.addColorStop(0, 'rgba(226,219,206,1)'); g.addColorStop(.62, 'rgba(212,204,192,.85)'); g.addColorStop(1, 'rgba(212,204,192,0)');
  c.fillStyle = g; c.beginPath(); c.ellipse(P[0], P[1], r * 1.05, r * 1.3, 0, 0, 7); c.fill();                                                           // o rosto, sempre borrado
}
function sala(day = 1) {
  rect(-80, -80, 700, 560, '#b8a888'); for (let i = 0; i < 30; i++) { c.fillStyle = 'rgba(120,90,60,.12)'; c.beginPath(); c.arc(h2(i, 4) * 600, h2(i, 5) * 300, 4, 0, 7); c.fill(); }   // papel de parede
  rect(-80, 330, 700, 160, '#7a5a3e');
}
function drawFotoAlbum(d, f, o, pass) {
  if (pass !== 'base') { if (pass === 'light') litW(o.ano === 'hoje' ? 300 : 120, o.ano === 'hoje' ? 0 : -40, 640, o.ano === 'hoje' ? 'rgba(200,215,240,.18)' : 'rgba(255,240,210,.35)'); return; }
  const a = o.ano;
  if (a === 1987) {   // Natal; ela lá fora, pequena, atrás da janela
    sala(); cel(dn([[360, 60], [500, 60], [500, 220], [360, 220]], 8), '#141820', null, 5000, { lw: 3 }); stroke([[430, 62], [430, 218]], 2.4, 5001); stroke([[362, 140], [498, 140]], 2.4, 5002);
    mulher(468, 150, .22, 5010);
    cel(dn([[40, 330], [100, 120], [160, 330]], 8), '#2e5a34', '#1e4024', 5020, { sh: 4 }); for (let i = 0; i < 9; i++) { c.fillStyle = ['#ff5a4a', '#ffd04a', '#5ab0ff'][i % 3]; c.beginPath(); c.arc(70 + h2(i, 1) * 60, 170 + h2(i, 2) * 140, 4, 0, 7); c.fill(); }
    bust(new M().t(200, 300).s(1.0), Object.assign({}, PAI, { d, smile: 1 }), 5100); bust(new M().t(300, 300).s(.95), Object.assign({}, MAE, { d, smile: 1 }), 5150); bust(new M().t(250, 340).s(.7), Object.assign({}, MENINO, { d, smile: 1 }), 5200);
  } else if (a === 1988) {   // aniversário no quintal; ela no portão
    rect(-80, -80, 700, 300, '#a8c0cc'); rect(-80, 200, 700, 300, '#6f8a4c');
    cel(dn([[380, 120], [470, 120], [470, 220], [380, 220]], 6), '#5a4636', null, 5300, { lw: 2 }); for (let i = 0; i < 6; i++) stroke([[386 + i * 15, 122], [386 + i * 15, 218]], 2, 5301 + i, '#3a2c22');   // portão
    mulher(425, 145, .4, 5310);
    cel(dn([[60, 320], [480, 320], [480, 340], [60, 340]], 8), '#e8e2d4', null, 5320, { lw: 1.6 }); cel(dn([[220, 280], [300, 280], [300, 320], [220, 320]], 6), '#f0d8e0', '#d8b8c0', 5321, { sh: 2 });   // mesa e bolo
    bust(new M().t(130, 300).s(.95), Object.assign({}, TIO, { d, smile: 1 }), 5400); bust(new M().t(360, 300).s(.9), Object.assign({}, MAE, { d, smile: 1 }), 5450); bust(new M().t(250, 330).s(.75), Object.assign({}, MENINO, { d, smile: 1 }), 5500);
  } else if (a === 1989) {   // o varal; ela entre os lençóis, no meio do quintal
    rect(-80, -80, 700, 300, '#b8c8d0'); rect(-80, 220, 700, 300, '#7a945a');
    stroke([[-80, 60], [620, 70]], 1.6, 5600);
    [[30, '#e8e4d8'], [170, '#d8a0a0'], [400, '#a8c0d8']].forEach(([x, col], i) => cel(dn([[x, 60], [x + 110, 62], [x + 108, 210 + i * 6], [x + 2, 206]], 8), col, null, 5601 + i, { lw: 1.6 }));
    mulher(330, 110, .62, 5610);
    bust(new M().t(140, 330).s(1.0), Object.assign({}, MAE, { d, smile: 1, look: .6 }), 5700); bust(new M().t(470, 350).s(.75), Object.assign({}, MENINO, { d, smile: 1 }), 5750);
  } else if (a === 1990) {   // a sala; ela na porta do corredor
    sala(); cel(dn([[380, 40], [480, 40], [480, 330], [380, 330]], 8), '#4a4440', null, 5800, { lw: 3 });
    mulher(430, 120, .85, 5810);
    cel(dn([[40, 250], [330, 250], [330, 330], [40, 330]], 8), '#7a3a2c', '#5a2a20', 5820, { sh: 4 });   // sofá
    bust(new M().t(120, 270).s(.95), Object.assign({}, PAI, { d, smile: 1 }), 5900); bust(new M().t(250, 270).s(.95), Object.assign({}, VO, { d, smile: 1 }), 5950);
  } else if (a === 1991) {   // a última foto da avó; a mão no ombro dela
    sala(); cel(dn([[160, 200], [380, 200], [380, 400], [160, 400]], 8), '#5a3a2a', '#3e281c', 6000, { sh: 4 });   // poltrona
    mulher(350, 60, 1.6, 6010, [-26, 118]);
    bust(new M().t(270, 290).s(1.35), Object.assign({}, VO, { d, look: 0 }), 6100);
    cel(circ(300, 244, 18, 12, 10), '#cfc6b8', null, 6190, { lw: 1.4 });   // a mão no ombro
  } else if (a === 'hoje') {   // foto de celular, hoje: a sala, o corredor
    rect(-80, -80, 700, 560, '#8a8a88'); rect(-80, 330, 700, 160, '#6a5a4a');
    cel(dn([[40, 120], [200, 120], [200, 230], [40, 230]], 8), '#101418', null, 6200, { lw: 2 });   // TV
    cel(dn([[200, 260], [360, 260], [360, 340], [200, 340]], 8), '#5a3a2a', '#3e281c', 6201, { sh: 3 });   // a mesma poltrona
    cel(dn([[380, 30], [490, 30], [490, 330], [380, 330]], 8), '#46423e', null, 6202, { lw: 3 });
    mulher(435, 110, 1.05, 6210);
    cel(dn([[60, 360], [180, 360], [170, 420], [70, 420]], 6), '#5a4636', null, 6220, { lw: 1.6 }); txt('1987–1991', 120, 392, 12, '"Permanent Marker", cursive', '#e8e0c8');   // o álbum na mesa
  }
}
const ENVS = { foto: drawFotoAlbum };
const S = (a, b, env, cam, o = {}) => ({ a: sec(a), b: sec(b), env, cam, o });
const SHOTS = [1987, 1988, 1989, 1990, 1991, 'hoje'].map((ano, i) => S(i, i + 1, 'foto', [1.0, 270, 205, 1.0, 270, 205], { ano, day: 1, sat: ano === 'hoje' ? .55 : .3, noosd: 1, nomotes: 1 }));
const shotAt = t => SHOTS.find(s => t >= s.a && t < s.b) || SHOTS[SHOTS.length - 1];
const TAPE_ON = t => false;
