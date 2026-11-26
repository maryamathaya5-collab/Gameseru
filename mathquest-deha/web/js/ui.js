/* Pembantu tampilan: elemen DOM aman, toast, modal, suara, konfeti. Tidak memakai innerHTML untuk data pengguna. */
(function () {
  const MQ = window.MQ = window.MQ || {};

  MQ.h = function h(tag, attrs, ...kids) {
    const el = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs || {})) {
      if (v == null || v === false) continue;
      if (k === 'class') el.className = v;
      else if (k === 'style' && typeof v === 'object') { for (const [sk, sv] of Object.entries(v)) { if (sk.startsWith('--')) el.style.setProperty(sk, sv); else el.style[sk] = sv; } }
      else if (k.startsWith('on') && typeof v === 'function') el.addEventListener(k.slice(2), v);
      else if (k === 'value') el.value = v;
      else if (v === true) el.setAttribute(k, '');
      else el.setAttribute(k, v);
    }
    const add = (c) => {
      if (c == null || c === false) return;
      if (Array.isArray(c)) c.forEach(add);
      else if (c instanceof Node) el.appendChild(c);
      else el.appendChild(document.createTextNode(String(c)));
    };
    kids.forEach(add);
    return el;
  };
  const h = MQ.h;
  MQ.clear = (el) => { while (el.firstChild) el.removeChild(el.firstChild); return el; };
  MQ.fmt = (n) => Number(n || 0).toLocaleString('id-ID');
  MQ.store = {
    get(k, d) { try { const v = localStorage.getItem('mq_' + k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem('mq_' + k, JSON.stringify(v)); } catch (e) { /* diabaikan */ } }
  };
  MQ.stars = (n, of = 3) => '⭐'.repeat(n) + '☆'.repeat(Math.max(0, of - n));
  MQ.sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  MQ.dateTime = (s) => { try { return new Date(s).toLocaleString('id-ID', { dateStyle: 'medium', timeStyle: 'short' }); } catch (e) { return s; } };

  /* ---------- toast & modal ---------- */
  let toastEl;
  MQ.toast = function (msg, kind) {
    if (toastEl) toastEl.remove();
    toastEl = h('div', { class: 'toast ' + (kind || ''), role: 'status' }, msg);
    document.body.appendChild(toastEl);
    const mine = toastEl;
    setTimeout(() => mine.remove(), 3200);
  };
  MQ.modal = function ({ title, body, wide, onClose }) {
    const overlay = h('div', { class: 'overlay', role: 'dialog', 'aria-modal': 'true' });
    const box = h('div', { class: 'modal' + (wide ? ' wide' : '') });
    const close = () => { overlay.remove(); document.removeEventListener('keydown', onKey); if (onClose) onClose(); };
    const onKey = (e) => { if (e.key === 'Escape') close(); };
    document.addEventListener('keydown', onKey);
    if (title) box.appendChild(h('h2', null, title));
    box.appendChild(body);
    overlay.appendChild(box);
    overlay.addEventListener('mousedown', (e) => { if (e.target === overlay) close(); });
    document.body.appendChild(overlay);
    return { close, box };
  };
  MQ.confirm = function (msg, okLabel) {
    return new Promise((res) => {
      let done = false;
      const finish = (v) => { if (!done) { done = true; res(v); } };
      const m = MQ.modal({
        title: 'Yakin?', onClose: () => finish(false),
        body: h('div', null, h('p', null, msg), h('div', { class: 'row' },
          h('button', { class: 'btn orange', onclick: () => { finish(true); m.close(); } }, okLabel || 'Ya'),
          h('button', { class: 'btn ghost', onclick: () => m.close() }, 'Batal')))
      });
    });
  };

  /* ---------- suara (WebAudio, tanpa berkas) ---------- */
  let ctx = null;
  MQ.muted = MQ.store.get('muted', false);
  function ac() {
    if (MQ.muted) return null;
    try { ctx = ctx || new (window.AudioContext || window.webkitAudioContext)(); if (ctx.state === 'suspended') ctx.resume(); return ctx; } catch (e) { return null; }
  }
  function tone(f, dur, type, vol, delay, slideTo) {
    const c = ac(); if (!c) return;
    const t0 = c.currentTime + (delay || 0), o = c.createOscillator(), g = c.createGain();
    o.type = type || 'sine'; o.frequency.setValueAtTime(f, t0);
    if (slideTo) o.frequency.exponentialRampToValueAtTime(slideTo, t0 + dur);
    g.gain.setValueAtTime(0.0001, t0); g.gain.exponentialRampToValueAtTime(vol || 0.2, t0 + 0.02); g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur);
    o.connect(g); g.connect(c.destination); o.start(t0); o.stop(t0 + dur + 0.05);
  }
  MQ.sfx = {
    click() { tone(660, .06, 'square', .06); },
    correct() { [523, 659, 784].forEach((f, i) => tone(f, .22, 'triangle', .22, i * .09)); },
    wrong() { tone(220, .28, 'triangle', .2, 0, 120); },
    coin() { tone(988, .09, 'square', .1); tone(1319, .22, 'square', .1, .08); },
    star(i) { tone(660 + (i || 0) * 160, .3, 'triangle', .22); },
    level() { [523, 659, 784, 1047, 784, 1047, 1319].forEach((f, i) => tone(f, .24, 'triangle', .22, i * .11)); },
    win() { [392, 523, 659, 784, 1047].forEach((f, i) => tone(f, .26, 'triangle', .22, i * .1)); },
    tick() { tone(880, .05, 'square', .05); }
  };
  MQ.toggleMute = () => { MQ.muted = !MQ.muted; MQ.store.set('muted', MQ.muted); return MQ.muted; };

  /* ---------- efek ---------- */
  MQ.confetti = function (n) {
    if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const colors = ['#ffc83d', '#ff8a3d', '#58c04a', '#4fb0ee', '#ff6f91', '#9b7bff'];
    for (let i = 0; i < (n || 48); i++) {
      const c = h('i', { class: 'confetti' });
      c.style.left = Math.random() * 100 + 'vw';
      c.style.background = colors[i % colors.length];
      c.style.setProperty('--dx', (Math.random() * 160 - 80) + 'px');
      c.style.setProperty('--r', (Math.random() * 900 - 450) + 'deg');
      c.style.setProperty('--t', (1.8 + Math.random() * 1.6) + 's');
      c.style.animationDelay = Math.random() * .5 + 's';
      document.body.appendChild(c);
      setTimeout(() => c.remove(), 4200);
    }
  };
  MQ.coinBurst = function (anchor, n) {
    const r = anchor.getBoundingClientRect();
    for (let i = 0; i < (n || 8); i++) {
      const c = h('span', { class: 'coinfly' }, '🪙');
      c.style.left = (r.left + r.width / 2) + 'px'; c.style.top = (r.top + r.height / 2) + 'px';
      c.style.setProperty('--dx', (Math.random() * 200 - 100) + 'px');
      c.style.animationDelay = (i * 0.07) + 's';
      document.body.appendChild(c);
      setTimeout(() => c.remove(), 1700);
    }
  };
  MQ.countUp = function (el, to, ms) {
    const start = performance.now(), dur = ms || 900;
    (function step(t) {
      const p = Math.min(1, (t - start) / dur);
      el.textContent = MQ.fmt(Math.round(to * (1 - Math.pow(1 - p, 3))));
      if (p < 1) requestAnimationFrame(step);
    })(start);
  };
})();
