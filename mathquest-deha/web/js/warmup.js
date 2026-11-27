/* Mini-game pemanasan: tampil sebelum soal dimulai (misi, Boss, harian).
   Murni hiburan: tidak memberi poin/XP/koin dan tidak menyentuh server, jadi aturan poin tetap aman.
   Dimainkan SEBELUM start_attempt, sehingga waktu Boss Battle tidak terpakai. */
(function () {
  const MQ = window.MQ, h = MQ.h;
  const rnd = (a, b) => a + Math.random() * (b - a);
  const pick = (a) => a[Math.floor(Math.random() * a.length)];
  const shuffle = (a) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const stars = (n) => '⭐'.repeat(n) + '☆'.repeat(3 - n);
  let last = null;

  /* Tiap permainan: start(arena, ctx) -> mulai; ctx.score(n) memperbarui skor, ctx.end(text, jumlahBintang) mengakhiri. */
  const GAMES = [
    { id: 'bintang', name: 'Tangkap Bintang', emoji: '⭐', secs: 15,
      how: 'Ketuk bintang ⭐ yang jatuh sebanyak-banyaknya. Jangan ketuk awan ☁️!',
      start(arena, c) {
        let n = 0;
        const spawn = () => {
          const star = Math.random() < 0.78;
          const el = h('button', { type: 'button', class: 'wu-item wu-fall', 'aria-label': star ? 'bintang' : 'awan', style: { left: rnd(4, 82) + '%', animationDuration: rnd(2.2, 3.4) + 's' } }, star ? '⭐' : '☁️');
          el.addEventListener('pointerdown', (e) => {
            e.preventDefault(); if (el.dataset.done) return; el.dataset.done = 1;
            if (star) { n++; MQ.sfx.coin(); el.classList.add('wu-pop'); } else { n = Math.max(0, n - 1); MQ.sfx.wrong(); el.classList.add('wu-pop'); arena.classList.add('wu-shake'); setTimeout(() => arena.classList.remove('wu-shake'), 300); }
            c.score(n); setTimeout(() => el.remove(), 180);
          });
          el.addEventListener('animationend', (e) => { if (e.animationName === 'wufall') el.remove(); });
          arena.appendChild(el);
        };
        c.every(650, spawn); spawn();
        c.onEnd = () => ({ text: n ? `Kamu menangkap ${n} bintang!` : 'Coba lagi, kamu pasti bisa!', stars: n >= 10 ? 3 : n >= 6 ? 2 : 1 });
      } },
    { id: 'balon', name: 'Pecahkan Balon', emoji: '🎈', secs: 15,
      how: null,
      start(arena, c) {
        const target = 1 + Math.floor(Math.random() * 10); let n = 0;
        c.setHow(`Pecahkan semua balon bernomor ${target}!`);
        const colors = ['#ff6b6b', '#4fb0ee', '#58c04a', '#ffc83d', '#c58cff', '#ff8a3d'];
        const spawn = () => {
          const v = Math.random() < 0.4 ? target : pick([1, 2, 3, 4, 5, 6, 7, 8, 9, 10].filter((x) => x !== target));
          const el = h('button', { type: 'button', class: 'wu-item wu-balloon wu-rise', 'aria-label': 'balon ' + v, style: { left: rnd(4, 78) + '%', background: pick(colors), animationDuration: rnd(3.2, 4.4) + 's' } }, String(v));
          el.addEventListener('pointerdown', (e) => {
            e.preventDefault(); if (el.dataset.done) return; el.dataset.done = 1;
            if (v === target) { n++; MQ.sfx.coin(); el.classList.add('wu-pop'); } else { n = Math.max(0, n - 1); MQ.sfx.wrong(); el.classList.add('wu-pop'); arena.classList.add('wu-shake'); setTimeout(() => arena.classList.remove('wu-shake'), 300); }
            c.score(n); setTimeout(() => el.remove(), 180);
          });
          el.addEventListener('animationend', (e) => { if (e.animationName === 'wurise') el.remove(); });
          arena.appendChild(el);
        };
        c.every(700, spawn); spawn();
        c.onEnd = () => ({ text: n ? `Kamu memecahkan ${n} balon ${target}!` : 'Coba lagi, kamu pasti bisa!', stars: n >= 7 ? 3 : n >= 4 ? 2 : 1 });
      } },
    { id: 'kartu', name: 'Cocokkan Kartu', emoji: '🃏', secs: 40,
      how: 'Balik dua kartu. Kalau gambarnya sama, pasangan itu tetap terbuka. Temukan semua pasangan!',
      start(arena, c) {
        const faces = shuffle(['🐱', '🐶', '🐰', '🦊', '🐼', '🐯', '🐸', '🦁']).slice(0, 4);
        const cards = shuffle(faces.concat(faces)); let open = [], moves = 0, matched = 0, lock = false;
        const grid = h('div', { class: 'wu-grid' }); arena.appendChild(grid);
        cards.forEach((f) => {
          const b = h('button', { type: 'button', class: 'wu-card', 'aria-label': 'kartu tertutup' }, h('span', { class: 'wu-back' }, '❓'), h('span', { class: 'wu-face' }, f));
          b.addEventListener('click', () => {
            if (lock || b.classList.contains('up') || b.classList.contains('ok')) return;
            b.classList.add('up'); MQ.sfx.click(); open.push(b);
            if (open.length === 2) {
              moves++; c.score(moves); lock = true;
              const [x, y] = open; open = [];
              if (x.textContent === y.textContent) { setTimeout(() => { x.classList.add('ok'); y.classList.add('ok'); MQ.sfx.coin(); lock = false; if (++matched === 4) c.finish(); }, 350); }
              else setTimeout(() => { x.classList.remove('up'); y.classList.remove('up'); lock = false; }, 800);
            }
          });
          grid.appendChild(b);
        });
        c.scoreLabel = (v) => `Langkah: ${v}`; c.score(0);
        c.onEnd = () => matched === 4 ? ({ text: `Semua pasangan ketemu dalam ${moves} langkah!`, stars: moves <= 6 ? 3 : moves <= 9 ? 2 : 1 }) : ({ text: `Kamu menemukan ${matched} dari 4 pasangan.`, stars: matched >= 3 ? 2 : 1 });
      } }
  ];

  MQ.warmupGames = GAMES;
  MQ.warmupSeconds = 0; // 0 = bawaan tiap permainan (dipakai pengujian untuk mempercepat)

  /* Menampilkan pemanasan di dalam `host`; promise selesai saat pemain menekan "Mulai soal" atau "Lewati". */
  MQ.warmup = function (host, o) {
    return new Promise((resolve) => {
      let g = o && o.game ? GAMES.find((x) => x.id === o.game) : pick(GAMES.filter((x) => x.id !== last));
      last = g.id;
      let timers = [];
      const clear = () => { timers.forEach((t) => { clearInterval(t); clearTimeout(t); }); timers = []; };
      const done = () => { clear(); resolve(); };
      const box = h('div', { class: 'card wu-card-wrap' });
      MQ.clear(host); host.appendChild(box);

      const intro = () => {
        clear(); MQ.clear(box);
        const skipAll = h('input', { type: 'checkbox', id: 'wu-skipall' });
        box.appendChild(h('div', null,
          h('div', { class: 'wu-head' }, h('span', { class: 'wu-emoji', 'aria-hidden': 'true' }, g.emoji), h('div', null, h('div', { class: 'muted' }, 'Pemanasan sebelum soal'), h('h2', null, g.name))),
          h('p', { class: 'wu-how', id: 'wu-how' }, g.how || 'Siap?'),
          h('div', { class: 'row' }, h('button', { class: 'btn green', type: 'button', onclick: play }, 'Mulai main! ▶'), h('button', { class: 'btn ghost wu-skip', type: 'button', onclick: done }, 'Lewati')),
          h('label', { class: 'wu-skipall', for: 'wu-skipall' }, skipAll, ' Lewati pemanasan sampai aplikasi ditutup')));
        skipAll.addEventListener('change', () => { MQ.warmSkip = skipAll.checked; });
        if (g.id === 'balon') { /* nomor target dipilih saat mulai */ box.querySelector('#wu-how').textContent = 'Pecahkan balon yang bernomor sama dengan angka target. Salah pecah mengurangi skor!'; }
      };

      const play = () => {
        clear(); MQ.clear(box);
        const secs = MQ.warmupSeconds || g.secs;
        let left = secs, ended = false, value = 0;
        const timerChip = h('span', { class: 'chip orange', id: 'wu-time' }, '⏱ ' + left);
        const scoreChip = h('span', { class: 'chip gold', id: 'wu-score' }, g.id === 'kartu' ? 'Langkah: 0' : '⭐ 0');
        const how = h('p', { class: 'wu-how' }, g.how || '');
        const arena = h('div', { class: 'wu-arena', 'aria-label': 'Area permainan' });
        box.appendChild(h('div', null, h('div', { class: 'row wu-bar' }, h('h3', null, g.emoji + ' ' + g.name), timerChip, scoreChip), how, arena,
          h('div', { class: 'row' }, h('button', { class: 'btn small ghost wu-skip', type: 'button', onclick: done }, 'Lewati'))));
        const ctx = {
          onEnd: null, scoreLabel: null,
          setHow(t) { how.textContent = t; },
          score(v) { value = v; scoreChip.textContent = ctx.scoreLabel ? ctx.scoreLabel(v) : '⭐ ' + v; },
          every(ms, fn) { timers.push(setInterval(() => { if (!ended && document.body.contains(arena)) fn(); }, ms)); },
          finish() { end(); }
        };
        const end = () => {
          if (ended) return; ended = true; clear();
          const r = ctx.onEnd ? ctx.onEnd() : { text: 'Selesai!', stars: 1 };
          MQ.clear(box); MQ.sfx.win();
          box.appendChild(h('div', { class: 'wu-result' }, h('div', { class: 'wu-emoji big', 'aria-hidden': 'true' }, '🎉'), h('h2', null, 'Pemanasan selesai!'), h('p', { class: 'wu-how' }, r.text),
            h('div', { class: 'wu-stars', 'aria-label': r.stars + ' bintang' }, stars(r.stars)),
            h('div', { class: 'row' }, h('button', { class: 'btn green wu-go', type: 'button', onclick: done }, 'Mulai soal ▶'), h('button', { class: 'btn ghost', type: 'button', onclick: play }, 'Main lagi ↻'))));
          if (MQ.confetti) MQ.confetti(24);
        };
        g.start(arena, ctx);
        timers.push(setInterval(() => {
          if (!document.body.contains(arena)) { clear(); return; }
          left--; timerChip.textContent = '⏱ ' + Math.max(0, left); if (left <= 3 && left > 0) MQ.sfx.tick(); if (left <= 0) end();
        }, 1000));
      };
      intro();
    });
  };
})();
