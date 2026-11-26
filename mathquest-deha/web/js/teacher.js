/* MathQuest Deha — dasbor guru. Semua perubahan poin lewat fungsi server (teacher_adjust) dan tercatat di riwayat. */
(function () {
  const MQ = window.MQ, h = MQ.h;
  const app = () => document.getElementById('app');
  const TABS = [['ringkasan', '📊 Ringkasan'], ['siswa', '🧒 Siswa'], ['peringkat', '🏆 Peringkat'], ['soal', '📝 Soal'], ['misi', '🎯 Misi & Poin'], ['salah', '❗ Sering salah'], ['kelas', '🏫 Kelas'], ['laporan', '📥 Laporan']];
  const KIND = { mission: 'Misi', boss: 'Boss', daily: 'Harian' };
  const regionName = (id) => (MQ.S.regions.find((r) => r.id === id) || {}).name || '';
  const missionLabel = (m) => `W${m.region_id}·M${m.number}: ${m.title}`;
  const missionOf = (id) => MQ.S.missions.find((m) => m.id === id);
  const load = () => h('div', { class: 'loading' }, h('span', { class: 'spin' }, '⭐'), h('br'), 'Memuat data…');
  const errBox = (e) => h('div', { class: 'card' }, h('p', { class: 'err' }, e.message), h('button', { class: 'btn small', onclick: () => MQ.route() }, 'Coba lagi'));
  const field = (label, input) => h('label', { class: 'field' }, h('span', null, label), input);
  const opt = (v, t, sel) => h('option', { value: v, selected: sel }, t);

  function csv(rows, cols) {
    const esc = (v) => { v = v == null ? '' : String(v); return /[",;\n\r]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; };
    return '﻿' + [cols.map((c) => esc(c[0])).join(',')].concat(rows.map((r) => cols.map((c) => esc(typeof c[1] === 'function' ? c[1](r) : r[c[1]])).join(','))).join('\r\n');
  }
  function download(name, text) {
    const a = h('a', { href: URL.createObjectURL(new Blob([text], { type: 'text/csv;charset=utf-8' })), download: name });
    document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 500);
  }
  const today = () => new Date().toLocaleDateString('sv-SE', { timeZone: 'Asia/Jakarta' });
  const lvl = (xp) => MQ.levelInfo(xp).cur;

  async function render(sub) {
    if (!TABS.some((t) => t[0] === sub)) sub = 'ringkasan';
    const body = h('div', null, load());
    MQ.clear(app()).appendChild(h('div', { class: 't-wrap' },
      h('div', { class: 'row space', style: { marginBottom: '10px' } }, h('div', null, h('h1', { style: { margin: 0 } }, 'Dasbor Guru'), h('div', { class: 'muted' }, MQ.me.full_name)),
        h('button', { class: 'btn small ghost', onclick: () => MQ.api.signOut() }, 'Keluar')),
      h('div', { class: 'tabs' }, TABS.map(([id, label]) => h('button', { class: 'tab', 'aria-selected': String(id === sub), onclick: () => { location.hash = '#/guru/' + id; } }, label))),
      body));
    const views = { ringkasan: vSummary, siswa: vStudents, peringkat: vRank, soal: vQuestions, misi: vMissions, salah: vWrong, kelas: vClasses, laporan: vReports };
    try { MQ.clear(body).appendChild(await views[sub]()); } catch (e) { MQ.clear(body).appendChild(errBox(e)); }
  }

  /* ---------- Ringkasan ---------- */
  async function vSummary() {
    const [st, wrong] = await Promise.all([MQ.api.rpc('teacher_student_table'), MQ.api.rpc('teacher_question_stats', { p_limit: 5 })]);
    const act = st.filter((s) => s.active), td = today();
    const stat = (v, l) => h('div', { class: 'stat' }, h('b', null, v), h('span', null, l));
    const top = act.slice().sort((a, b) => b.points - a.points).slice(0, 5);
    return h('div', null,
      h('div', { class: 't-grid' }, stat(act.length, 'Siswa aktif'), stat(act.filter((s) => s.last_play_date === td).length, 'Bermain hari ini'), stat(MQ.fmt(act.reduce((a, s) => a + s.missions_done, 0)), 'Misi selesai (total)'),
        stat(MQ.fmt(act.reduce((a, s) => a + Number(s.points), 0)), 'Poin terkumpul'), stat(act.length ? Math.round(act.reduce((a, s) => a + s.missions_done, 0) / act.length * 10) / 10 : 0, 'Rata-rata misi/siswa')),
      h('div', { class: 'card' }, h('h3', null, '🏆 5 poin tertinggi'), top.length ? h('table', { class: 'tbl' }, h('tbody', null, top.map((s, i) => h('tr', null, h('td', null, i + 1), h('td', null, s.full_name), h('td', null, s.class_name || '-'), h('td', { class: 'num' }, MQ.fmt(s.points) + ' poin'))))) : h('p', { class: 'muted' }, 'Belum ada siswa. Bagikan kode kelas di tab Kelas.')),
      h('div', { class: 'card' }, h('h3', null, '❗ Soal yang paling sering salah'), wrong.length ? h('table', { class: 'tbl' }, h('tbody', null, wrong.map((w) => h('tr', null, h('td', null, h('div', { class: 'prompt' }, w.prompt)), h('td', { class: 'num' }, `${w.wrong}/${w.total} salah (${w.wrong_pct}%)`))))) : h('p', { class: 'muted' }, 'Belum ada jawaban salah tercatat.')));
  }

  /* ---------- Siswa ---------- */
  async function vStudents() {
    const [st, classes] = await Promise.all([MQ.api.rpc('teacher_student_table'), MQ.api.sel('classes', '*', (q) => q.order('name'))]);
    let q = '', cls = '';
    const wrap = h('div'), tbl = h('div', { class: 'table-wrap' });
    const draw = () => {
      const rows = st.filter((s) => (!q || s.full_name.toLowerCase().includes(q) || (s.username || '').includes(q)) && (!cls || s.class_id === cls));
      MQ.clear(tbl).appendChild(rows.length ? h('table', { class: 'tbl' }, h('thead', null, h('tr', null, ['Nama', 'Kelas', 'Level', 'Poin', 'XP', 'Koin', 'Misi', 'Bintang', 'Badge', 'Main terakhir', 'Aksi'].map((t, i) => h('th', { class: i >= 3 && i <= 8 ? 'num' : '' }, t)))),
        h('tbody', null, rows.map((s) => h('tr', null,
          h('td', null, s.full_name, !s.active && h('span', { class: 'pill off', style: { marginLeft: '6px' } }, 'nonaktif'), h('div', { class: 'muted', style: { fontSize: '.8rem' } }, s.username || '')),
          h('td', null, s.class_name || '-'), h('td', null, `${lvl(s.xp).level}`), h('td', { class: 'num' }, MQ.fmt(s.points)), h('td', { class: 'num' }, MQ.fmt(s.xp)), h('td', { class: 'num' }, MQ.fmt(s.coins)),
          h('td', { class: 'num' }, s.missions_done), h('td', { class: 'num' }, s.stars_total), h('td', { class: 'num' }, s.badges), h('td', null, s.last_play_date || '-'),
          h('td', null, h('div', { class: 'row', style: { gap: '6px', flexWrap: 'nowrap' } }, h('button', { class: 'btn small', onclick: () => detail(s) }, 'Detail'), h('button', { class: 'btn small orange', onclick: () => adjust(s) }, 'Koreksi'), h('button', { class: 'btn small ghost', onclick: () => edit(s) }, 'Ubah'))))))) : h('p', { class: 'muted' }, 'Tidak ada siswa yang cocok.'));
    };
    const reload = () => render('siswa');
    function adjust(s) {
      const p = h('input', { type: 'number', value: 0, step: 1 }), x = h('input', { type: 'number', value: 0, step: 1 }), c = h('input', { type: 'number', value: 0, step: 1 }), n = h('input', { type: 'text', placeholder: 'Contoh: koreksi salah input' }), err = h('div', { class: 'err' });
      const m = MQ.modal({ title: 'Koreksi poin: ' + s.full_name, body: h('div', null, h('p', { class: 'muted' }, `Saat ini: ${MQ.fmt(s.points)} poin, ${MQ.fmt(s.xp)} XP, ${MQ.fmt(s.coins)} koin. Isi angka positif untuk menambah, negatif untuk mengurangi.`),
        field('Poin', p), field('XP', x), field('Koin', c), field('Catatan (wajib)', n), err,
        h('div', { class: 'row' }, h('button', { class: 'btn green', onclick: async (e) => { const b = e.currentTarget; b.disabled = true; try { await MQ.api.rpc('teacher_adjust', { p_student: s.id, p_points: +p.value || 0, p_xp: +x.value || 0, p_coins: +c.value || 0, p_note: n.value.trim() }); m.close(); MQ.toast('Koreksi tersimpan di riwayat.', 'good'); reload(); } catch (ex) { err.textContent = ex.message; b.disabled = false; } } }, 'Simpan koreksi'), h('button', { class: 'btn ghost', onclick: () => m.close() }, 'Batal'))) });
    }
    function edit(s) {
      const nm = h('input', { value: s.full_name, maxlength: 60 }), gr = h('select', null, [1, 2, 3, 4, 5, 6].map((g) => opt(g, 'Kelas ' + g, s.grade === g))),
        cl = h('select', null, opt('', '(tanpa kelas)', !s.class_id), classes.map((c) => opt(c.id, `${c.name} (kode ${c.code})`, c.id === s.class_id))), ac = h('input', { type: 'checkbox', checked: s.active, style: { width: 'auto' } }), err = h('div', { class: 'err' });
      const m = MQ.modal({ title: 'Ubah akun: ' + s.full_name, body: h('div', null, field('Nama', nm), field('Tingkat', gr), field('Kelas', cl), h('label', { class: 'row' }, ac, h('span', null, 'Akun aktif (nonaktif = tidak bisa bermain dan tidak masuk peringkat)')), err,
        h('div', { class: 'row', style: { marginTop: '12px' } }, h('button', { class: 'btn green', onclick: async () => { try { await MQ.api.rpc('teacher_update_student', { p_student: s.id, p_name: nm.value, p_grade: +gr.value, p_class: cl.value || null, p_active: ac.checked }); m.close(); MQ.toast('Akun diperbarui.', 'good'); reload(); } catch (ex) { err.textContent = ex.message; } } }, 'Simpan'), h('button', { class: 'btn ghost', onclick: () => m.close() }, 'Batal'))) });
    }
    async function detail(s) {
      const body = h('div', null, load()), m = MQ.modal({ title: 'Perkembangan: ' + s.full_name, wide: true, body });
      try {
        const [mp, at, lg, ub] = await Promise.all([
          MQ.api.sel('mission_progress', '*', (q) => q.eq('student_id', s.id)),
          MQ.api.sel('attempts', '*', (q) => q.eq('student_id', s.id).eq('status', 'finished').order('finished_at', { ascending: false }).limit(25)),
          MQ.api.sel('point_ledger', '*', (q) => q.eq('student_id', s.id).order('created_at', { ascending: false }).limit(30)),
          MQ.api.sel('user_badges', '*', (q) => q.eq('student_id', s.id))]);
        const byM = Object.fromEntries(mp.map((x) => [x.mission_id, x]));
        MQ.clear(body).appendChild(h('div', null,
          h('div', { class: 'row', style: { marginBottom: '10px' } }, h('span', { class: 'chip' }, `Level ${lvl(s.xp).level} ${lvl(s.xp).name}`), h('span', { class: 'chip green' }, `⭐ ${MQ.fmt(s.points)} poin`), h('span', { class: 'chip' }, `${MQ.fmt(s.xp)} XP`), h('span', { class: 'chip gold' }, `🪙 ${MQ.fmt(s.coins)}`), h('span', { class: 'chip orange' }, `🔥 ${s.streak} hari`)),
          MQ.S.regions.map((r) => { const ms = MQ.S.missions.filter((x) => x.region_id === r.id); return h('div', { class: 'card' }, h('h3', null, `${r.emoji} ${r.name} — ${ms.filter((x) => byM[x.id] && byM[x.id].completed).length}/${ms.length} misi`),
            h('div', { class: 'row', style: { gap: '6px' } }, ms.map((x) => { const p = byM[x.id]; return h('span', { class: 'pill' + (p && p.completed ? '' : ' off'), title: `${x.title}${p ? ` — terbaik ${p.best_pct}%, ${p.attempts}x main` : ''}` }, x.number + ' ' + (p && p.completed ? MQ.stars(p.best_stars) : '·')); }))); }),
          h('div', { class: 'card' }, h('h3', null, 'Badge (' + ub.length + ')'), h('div', { class: 'row' }, ub.length ? ub.map((u) => { const b = MQ.S.badges.find((x) => x.code === u.badge_code); return h('span', { class: 'chip gold' }, b ? b.emoji + ' ' + b.name : u.badge_code); }) : h('span', { class: 'muted' }, 'Belum ada.'))),
          h('div', { class: 'card' }, h('h3', null, 'Permainan terakhir'), h('div', { class: 'table-wrap' }, h('table', { class: 'tbl' }, h('thead', null, h('tr', null, ['Waktu', 'Jenis', 'Misi / wilayah', 'Benar', 'Bintang', 'Poin'].map((t) => h('th', null, t)))),
            h('tbody', null, at.map((a) => h('tr', null, h('td', null, MQ.dateTime(a.finished_at)), h('td', null, KIND[a.kind]), h('td', null, a.kind === 'mission' ? (missionOf(a.mission_id) || {}).title : a.kind === 'boss' ? regionName(a.region_id) : a.quest), h('td', null, `${a.correct}/${a.total}`), h('td', null, a.kind === 'mission' ? MQ.stars(a.stars) : (a.passed ? '✅' : '—')), h('td', null, '+' + a.points_earned))))))),
          h('div', { class: 'card' }, h('h3', null, 'Transaksi poin terakhir'), h('div', { class: 'table-wrap' }, h('table', { class: 'tbl' }, h('thead', null, h('tr', null, ['Waktu', 'Keterangan', 'Poin', 'XP', 'Koin'].map((t) => h('th', null, t)))),
            h('tbody', null, lg.map((l) => h('tr', null, h('td', null, MQ.dateTime(l.created_at)), h('td', null, MQ.ledgerName(l)), ...['points', 'xp', 'coins'].map((k) => h('td', { class: l[k] > 0 ? 'pos' : l[k] < 0 ? 'neg' : '' }, l[k] ? (l[k] > 0 ? '+' : '') + l[k] : '·'))))))))));
      } catch (e) { MQ.clear(body).appendChild(errBox(e)); }
    }
    wrap.appendChild(h('div', { class: 'row', style: { marginBottom: '12px' } },
      h('input', { type: 'search', placeholder: 'Cari nama…', style: { maxWidth: '260px' }, oninput: (e) => { q = e.target.value.toLowerCase(); draw(); } }),
      h('select', { style: { maxWidth: '260px' }, onchange: (e) => { cls = e.target.value; draw(); } }, opt('', 'Semua kelas'), classes.map((c) => opt(c.id, c.name))),
      h('span', { class: 'muted' }, `${st.length} siswa`)));
    wrap.appendChild(tbl); draw(); return wrap;
  }

  /* ---------- Peringkat ---------- */
  async function vRank() {
    const classes = await MQ.api.sel('classes', '*', (q) => q.order('name'));
    const s = { period: 'weekly', metric: 'points', cls: '' }, out = h('div'), ctl = h('div', { class: 'row', style: { marginBottom: '12px' } });
    const PER = { daily: 'Harian', weekly: 'Mingguan', monthly: 'Bulanan', all: 'Sepanjang masa' }, MET = { points: 'Poin', xp: 'XP', missions: 'Misi selesai', stars: 'Bintang', badges: 'Badge' };
    const go = async () => {
      MQ.clear(out).appendChild(load());
      try {
        const rows = await MQ.api.rpc('leaderboard', { p_period: s.period, p_metric: s.metric, p_class: s.cls || null, p_grade: null, p_limit: 100 });
        MQ.clear(out).appendChild(rows.length ? h('table', { class: 'tbl' }, h('thead', null, h('tr', null, ['#', 'Nama', 'Kelas', 'Level', MET[s.metric]].map((t) => h('th', null, t)))), h('tbody', null, rows.map((r) => h('tr', null, h('td', null, r.rank), h('td', null, r.full_name), h('td', null, r.class_name || '-'), h('td', null, r.level), h('td', { class: 'num' }, MQ.fmt(r.value)))))) : h('p', { class: 'muted' }, 'Belum ada data.'));
      } catch (e) { MQ.clear(out).appendChild(errBox(e)); }
    };
    ctl.appendChild(h('select', { style: { maxWidth: '200px' }, onchange: (e) => { s.period = e.target.value; go(); } }, Object.entries(PER).map(([k, v]) => opt(k, v, s.period === k))));
    ctl.appendChild(h('select', { style: { maxWidth: '200px' }, onchange: (e) => { s.metric = e.target.value; go(); } }, Object.entries(MET).map(([k, v]) => opt(k, v, s.metric === k))));
    ctl.appendChild(h('select', { style: { maxWidth: '240px' }, onchange: (e) => { s.cls = e.target.value; go(); } }, opt('', 'Semua kelas'), classes.map((c) => opt(c.id, c.name))));
    go(); return h('div', null, ctl, out, h('p', { class: 'muted' }, 'Peringkat harian/mingguan/bulanan dihitung dari aktivitas pada periode itu; total XP dan pencapaian tetap tersimpan.'));
  }

  /* ---------- Soal ---------- */
  async function vQuestions() {
    const all = await MQ.api.sel('questions', '*', (q) => q.order('id'));
    const f = Object.assign({ kind: 'mission', ref: '', text: '', page: 0 }, MQ.teacherPreset || {}), PAGE = 20; MQ.teacherPreset = null;
    const wrap = h('div'), list = h('div');
    const place = (q) => q.kind === 'mission' ? (missionOf(q.mission_id) ? missionLabel(missionOf(q.mission_id)) : '#' + q.mission_id) : q.kind === 'boss' ? 'Boss: ' + regionName(q.region_id) : 'Harian: ' + q.category;
    const draw = () => {
      let rows = all.filter((q) => q.kind === f.kind && (!f.ref || String(q.kind === 'mission' ? q.mission_id : q.kind === 'boss' ? q.region_id : q.category) === f.ref) && (!f.text || (f.text[0] === '#' ? String(q.id) === f.text.slice(1) : (q.prompt + ' ' + q.answer).toLowerCase().includes(f.text))));
      const pages = Math.max(1, Math.ceil(rows.length / PAGE)); f.page = Math.min(f.page, pages - 1);
      const view = rows.slice(f.page * PAGE, f.page * PAGE + PAGE);
      MQ.clear(list).appendChild(h('div', null, h('p', { class: 'muted' }, `${rows.length} soal`),
        h('div', { class: 'table-wrap' }, h('table', { class: 'tbl' }, h('thead', null, h('tr', null, ['ID', 'Tempat', 'Soal', 'Jawaban', 'Status', 'Aksi'].map((t) => h('th', null, t)))),
          h('tbody', null, view.map((q) => h('tr', null, h('td', null, q.id), h('td', null, place(q)), h('td', null, h('div', { class: 'prompt' }, q.prompt)), h('td', null, q.answer), h('td', null, h('span', { class: 'pill' + (q.active ? '' : ' off') }, q.active ? 'aktif' : 'nonaktif')),
            h('td', null, h('div', { class: 'row', style: { gap: '6px', flexWrap: 'nowrap' } }, h('button', { class: 'btn small', onclick: () => editor(q) }, 'Ubah'),
              h('button', { class: 'btn small ghost', onclick: async () => { try { await MQ.api.upd('questions', { active: !q.active }, (x) => x.eq('id', q.id)); q.active = !q.active; draw(); } catch (e) { MQ.toast(e.message, 'bad'); } } }, q.active ? 'Nonaktifkan' : 'Aktifkan'),
              h('button', { class: 'btn small orange', onclick: async () => { if (await MQ.confirm('Hapus soal ini permanen? Riwayat jawaban siswa untuk soal ini ikut terhapus. Disarankan "Nonaktifkan" saja.', 'Hapus')) { try { await MQ.api.del('questions', (x) => x.eq('id', q.id)); all.splice(all.indexOf(q), 1); draw(); } catch (e) { MQ.toast(e.message, 'bad'); } } } }, 'Hapus')))))))),
        h('div', { class: 'row', style: { marginTop: '10px' } }, h('button', { class: 'btn small ghost', disabled: f.page === 0, onclick: () => { f.page--; draw(); } }, '◀'), h('span', null, `Halaman ${f.page + 1}/${pages}`), h('button', { class: 'btn small ghost', disabled: f.page >= pages - 1, onclick: () => { f.page++; draw(); } }, '▶'))));
    };
    const refOptions = () => f.kind === 'mission' ? [opt('', 'Semua misi')].concat(MQ.S.missions.map((m) => opt(m.id, missionLabel(m)))) : f.kind === 'boss' ? [opt('', 'Semua wilayah')].concat(MQ.S.regions.map((r) => opt(r.id, r.name))) : [opt('', 'Semua kategori'), opt('cepat', 'Hitung cepat'), opt('logika', 'Teka-teki logika'), opt('cerita', 'Soal cerita')];
    const refSel = h('select', { style: { maxWidth: '360px' }, onchange: (e) => { f.ref = e.target.value; f.page = 0; draw(); } }, refOptions());
    function editor(q) {
      const isNew = !q; q = q || { kind: f.kind, mission_id: f.kind === 'mission' && f.ref ? +f.ref : (MQ.S.missions[0] || {}).id, region_id: f.kind === 'boss' && f.ref ? +f.ref : (MQ.S.regions[0] || {}).id, category: f.kind === 'daily' && f.ref ? f.ref : 'cepat', qtype: 'choice', prompt: '', options: ['', '', ''], answer: '', hint: '', explanation: '', topic: 'hitung', sort_order: 0, active: true, grade: 1 };
      const kind = h('select', { disabled: !isNew }, Object.entries(KIND).map(([k, v]) => opt(k, v === 'Harian' ? 'Tantangan harian' : v === 'Boss' ? 'Boss Battle' : 'Misi', q.kind === k)));
      const mis = h('select', null, MQ.S.missions.map((m) => opt(m.id, missionLabel(m), m.id === q.mission_id))), reg = h('select', null, MQ.S.regions.map((r) => opt(r.id, r.name, r.id === q.region_id))), cat = h('select', null, [['cepat', 'Hitung cepat'], ['logika', 'Teka-teki logika'], ['cerita', 'Soal cerita']].map(([k, v]) => opt(k, v, q.category === k)));
      const qt = h('select', null, opt('choice', 'Pilihan ganda', q.qtype === 'choice'), opt('input', 'Isian angka', q.qtype === 'input'));
      const prompt = h('textarea', { value: q.prompt, maxlength: 600 }), hint = h('input', { value: q.hint || '' }), expl = h('input', { value: q.explanation || '' });
      const topic = h('select', null, ['hitung', 'logika', 'penalaran', 'cerita'].map((t) => opt(t, t, q.topic === t)));
      const ordr = h('input', { type: 'number', value: q.sort_order || 0 }), act = h('input', { type: 'checkbox', checked: q.active, style: { width: 'auto' } });
      const optInputs = [0, 1, 2, 3].map((i) => h('input', { value: (q.options || [])[i] || '', placeholder: 'Pilihan ' + (i + 1) })), ansSel = h('select');
      const ansInp = h('input', { value: q.qtype === 'input' ? q.answer : '', placeholder: 'Contoh: 12' });
      const optBox = h('div'), inpBox = h('div'), where = h('div'), err = h('div', { class: 'err', role: 'alert' });
      const syncAns = () => { const keep = ansSel.value || q.answer; MQ.clear(ansSel); optInputs.map((i) => i.value.trim()).filter(Boolean).forEach((v) => ansSel.appendChild(opt(v, v, v === keep))); };
      optInputs.forEach((i) => i.addEventListener('input', syncAns));
      const sync = () => {
        MQ.clear(where).appendChild(kind.value === 'mission' ? field('Misi', mis) : kind.value === 'boss' ? field('Wilayah Boss', reg) : field('Kategori harian', cat));
        MQ.clear(optBox); MQ.clear(inpBox);
        if (qt.value === 'choice') { optBox.appendChild(h('div', null, h('span', { class: 'muted' }, 'Isi 2–4 pilihan, lalu pilih jawaban yang benar.'), optInputs.map((i) => h('div', { style: { marginTop: '6px' } }, i)), field('Jawaban benar', ansSel))); syncAns(); }
        else inpBox.appendChild(field('Jawaban (angka)', ansInp));
      };
      kind.onchange = sync; qt.onchange = sync; sync();
      const m = MQ.modal({ title: isNew ? 'Soal baru' : 'Ubah soal #' + q.id, wide: true, body: h('div', null, field('Jenis', kind), where, field('Tipe jawaban', qt), field('Teks soal (boleh pakai emoji; Enter = baris baru)', prompt), optBox, inpBox, field('Petunjuk (opsional)', hint), field('Penjelasan jawaban (opsional)', expl),
        h('div', { class: 'row' }, h('div', { class: 'grow' }, field('Topik (untuk badge)', topic)), h('div', { class: 'grow' }, field('Urutan', ordr))), h('label', { class: 'row' }, act, h('span', null, 'Soal aktif')), err,
        h('div', { class: 'row', style: { marginTop: '12px' } }, h('button', { class: 'btn green', onclick: async (e) => {
          err.textContent = '';
          const row = { kind: kind.value, qtype: qt.value, prompt: prompt.value.trim(), hint: hint.value.trim() || null, explanation: expl.value.trim() || null, topic: topic.value, sort_order: +ordr.value || 0, active: act.checked, grade: 1,
            mission_id: kind.value === 'mission' ? +mis.value : null, region_id: kind.value === 'boss' ? +reg.value : null, category: kind.value === 'daily' ? cat.value : null };
          if (!row.prompt) { err.textContent = 'Teks soal wajib diisi.'; return; }
          if (qt.value === 'choice') {
            row.options = optInputs.map((i) => i.value.trim()).filter(Boolean);
            if (new Set(row.options).size !== row.options.length) { err.textContent = 'Pilihan tidak boleh sama.'; return; }
            if (row.options.length < 2) { err.textContent = 'Isi minimal 2 pilihan.'; return; }
            row.answer = ansSel.value; if (!row.options.includes(row.answer)) { err.textContent = 'Pilih jawaban yang benar.'; return; }
          } else { row.options = null; row.answer = ansInp.value.trim(); if (!row.answer) { err.textContent = 'Jawaban wajib diisi.'; return; } }
          const sb = e.currentTarget; sb.disabled = true;
          try {
            const saved = isNew ? (await MQ.api.ins('questions', row))[0] : (await MQ.api.upd('questions', row, (x) => x.eq('id', q.id)))[0];
            if (isNew) all.push(saved); else Object.assign(q, saved);
            m.close(); MQ.toast('Soal tersimpan.', 'good'); f.kind = saved.kind; draw();
          } catch (ex) { err.textContent = ex.message; sb.disabled = false; }
        } }, 'Simpan soal'), h('button', { class: 'btn ghost', onclick: () => m.close() }, 'Batal'))) });
    }
    wrap.appendChild(h('div', { class: 'row', style: { marginBottom: '12px' } },
      h('select', { style: { maxWidth: '220px' }, onchange: (e) => { f.kind = e.target.value; f.ref = ''; f.page = 0; MQ.clear(refSel); refOptions().forEach((o) => refSel.appendChild(o)); draw(); } }, opt('mission', 'Soal misi', f.kind === 'mission'), opt('boss', 'Soal Boss Battle', f.kind === 'boss'), opt('daily', 'Tantangan harian', f.kind === 'daily')),
      refSel, h('input', { type: 'search', value: f.text, placeholder: 'Cari teks soal / jawaban / #ID…', style: { maxWidth: '260px' }, oninput: (e) => { f.text = e.target.value.toLowerCase(); f.page = 0; draw(); } }),
      h('button', { class: 'btn green', onclick: () => editor(null) }, '＋ Soal / tantangan baru')));
    wrap.appendChild(list); draw(); return wrap;
  }

  /* ---------- Misi & Poin ---------- */
  async function vMissions() {
    const rules = await MQ.api.sel('game_rules', '*', (q) => q.order('key'));
    const ms = await MQ.api.sel('missions', '*', (q) => q.order('region_id').order('number'));
    const row = (m) => {
      const t = h('input', { value: m.title }), p = h('input', { type: 'number', min: 0, value: m.points_completion == null ? '' : m.points_completion, placeholder: 'bawaan ' + MQ.S.rules.mission_points }),
        c = h('input', { type: 'number', min: 0, value: m.coins_completion == null ? '' : m.coins_completion, placeholder: 'bawaan ' + MQ.S.rules.coins_mission }), a = h('input', { type: 'checkbox', checked: m.active, style: { width: 'auto' } });
      return h('tr', null, h('td', null, `${regionName(m.region_id)} #${m.number}`), h('td', null, t), h('td', null, p), h('td', null, c), h('td', null, a),
        h('td', null, h('button', { class: 'btn small green', onclick: async (e) => { const b = e.currentTarget; b.disabled = true; try { await MQ.api.upd('missions', { title: t.value.trim() || m.title, points_completion: p.value === '' ? null : +p.value, coins_completion: c.value === '' ? null : +c.value, active: a.checked }, (x) => x.eq('id', m.id)); MQ.toast('Misi disimpan.', 'good'); } catch (ex) { MQ.toast(ex.message, 'bad'); } b.disabled = false; } }, 'Simpan')));
    };
    return h('div', null,
      h('div', { class: 'card' }, h('h3', null, 'Poin & koin tiap misi'), h('p', { class: 'muted' }, 'Kosongkan kolom untuk memakai nilai bawaan. Perubahan berlaku untuk penyelesaian berikutnya; poin yang sudah diberikan tidak berubah.'),
        h('div', { class: 'table-wrap' }, h('table', { class: 'tbl' }, h('thead', null, h('tr', null, ['Misi', 'Judul', 'Poin selesai', 'Koin selesai', 'Aktif', ''].map((x) => h('th', null, x)))), h('tbody', null, ms.map(row))))),
      h('div', { class: 'card' }, h('h3', null, 'Aturan poin global'), h('div', { class: 'table-wrap' }, h('table', { class: 'tbl' }, h('tbody', null, rules.map((r) => { const v = h('input', { type: 'number', value: r.value, style: { maxWidth: '110px' } }); return h('tr', null, h('td', null, r.label), h('td', null, v), h('td', null, h('button', { class: 'btn small', onclick: async () => { try { await MQ.api.upd('game_rules', { value: +v.value }, (x) => x.eq('key', r.key)); MQ.S.rules[r.key] = +v.value; MQ.toast('Aturan disimpan.', 'good'); } catch (ex) { MQ.toast(ex.message, 'bad'); } } }, 'Simpan'))); }))))));
  }

  /* ---------- Soal sering salah ---------- */
  async function vWrong() {
    const rows = await MQ.api.rpc('teacher_question_stats', { p_limit: 40 });
    return h('div', { class: 'card' }, h('h3', null, 'Soal yang paling sering dijawab salah'), rows.length ? h('div', { class: 'table-wrap' }, h('table', { class: 'tbl' }, h('thead', null, h('tr', null, ['Soal', 'Jenis', 'Tempat', 'Dijawab', 'Salah', '% salah', ''].map((t) => h('th', null, t)))),
      h('tbody', null, rows.map((w) => h('tr', null, h('td', null, h('div', { class: 'prompt' }, w.prompt)), h('td', null, KIND[w.kind]), h('td', null, w.mission_title || w.region_name || '-'), h('td', { class: 'num' }, w.total), h('td', { class: 'num' }, w.wrong), h('td', { class: 'num' }, w.wrong_pct + '%'),
        h('td', null, h('button', { class: 'btn small', onclick: () => { MQ.teacherPreset = { kind: w.kind, text: '#' + w.question_id }; location.hash = '#/guru/soal'; } }, 'Buka di Soal'))))))) : h('p', { class: 'muted' }, 'Belum ada data jawaban.'));
  }

  /* ---------- Kelas & akun ---------- */
  async function vClasses() {
    const [classes, st, code] = await Promise.all([MQ.api.sel('classes', '*', (q) => q.order('name')), MQ.api.rpc('teacher_student_table'), MQ.api.rpc('teacher_get_code')]);
    const n = h('input', { placeholder: 'Contoh: Kelas 1A', maxlength: 40 }), g = h('select', null, [1, 2, 3, 4, 5, 6].map((x) => opt(x, 'Kelas ' + x, x === 1))), err = h('div', { class: 'err' });
    const tc = h('input', { value: code || '', type: 'text' });
    return h('div', null,
      h('div', { class: 'card' }, h('h3', null, 'Kelas'), h('p', { class: 'muted' }, 'Siswa mendaftar sendiri memakai kode kelas. Bagikan kode kelas kepada orang tua / siswa, lalu atur kelas atau nonaktifkan akun di tab Siswa.'),
        classes.length ? h('table', { class: 'tbl' }, h('thead', null, h('tr', null, ['Nama', 'Tingkat', 'Kode kelas', 'Siswa', ''].map((x) => h('th', null, x)))),
          h('tbody', null, classes.map((c) => h('tr', null, h('td', null, c.name), h('td', null, 'Kelas ' + c.grade), h('td', null, h('b', { style: { letterSpacing: '2px' } }, c.code)), h('td', null, st.filter((s) => s.class_id === c.id).length),
            h('td', null, h('div', { class: 'row', style: { gap: '6px', flexWrap: 'nowrap' } }, h('button', { class: 'btn small ghost', onclick: () => { navigator.clipboard && navigator.clipboard.writeText(c.code); MQ.toast('Kode ' + c.code + ' disalin'); } }, 'Salin'),
              h('button', { class: 'btn small', onclick: async () => { const nm = prompt('Nama kelas baru:', c.name); if (nm && nm.trim()) { try { await MQ.api.upd('classes', { name: nm.trim() }, (x) => x.eq('id', c.id)); render('kelas'); } catch (e) { MQ.toast(e.message, 'bad'); } } } }, 'Ubah nama'))))))) : h('p', { class: 'muted' }, 'Belum ada kelas. Buat kelas pertama di bawah.'),
        h('h3', { style: { marginTop: '16px' } }, 'Buat kelas baru'), h('div', { class: 'row' }, h('div', { class: 'grow' }, n), g, h('button', { class: 'btn green', onclick: async () => { err.textContent = ''; if (!n.value.trim()) { err.textContent = 'Nama kelas wajib diisi.'; return; } try { await MQ.api.ins('classes', { name: n.value.trim(), grade: +g.value, teacher_id: MQ.me.id }); MQ.toast('Kelas dibuat.', 'good'); render('kelas'); } catch (e) { err.textContent = e.message; } } }, 'Buat kelas')), err),
      h('div', { class: 'card' }, h('h3', null, 'Kode pendaftaran guru'), h('p', { class: 'muted' }, 'Kode ini dibutuhkan untuk mendaftar sebagai guru. Ganti dari kode bawaan, dan rahasiakan dari siswa.'),
        h('div', { class: 'row' }, h('div', { class: 'grow' }, tc), h('button', { class: 'btn', onclick: async () => { try { await MQ.api.rpc('teacher_set_code', { p_code: tc.value }); MQ.toast('Kode guru diperbarui.', 'good'); } catch (e) { MQ.toast(e.message, 'bad'); } } }, 'Simpan kode'))));
  }

  /* ---------- Laporan ---------- */
  async function vReports() {
    const dl = (name, fn) => async (e) => { const b = e.currentTarget; b.disabled = true; try { download(`${name}-${today()}.csv`, await fn()); MQ.toast('Laporan diunduh.', 'good'); } catch (ex) { MQ.toast(ex.message, 'bad'); } b.disabled = false; };
    const card = (title, desc, name, fn) => h('div', { class: 'card row space' }, h('div', { class: 'grow' }, h('h3', { style: { margin: 0 } }, title), h('div', { class: 'muted' }, desc)), h('button', { class: 'btn green', onclick: dl(name, fn) }, '⬇ Unduh CSV'));
    return h('div', null, h('p', { class: 'muted' }, 'Berkas CSV bisa dibuka di Excel atau Google Sheets.'),
      card('Rekap siswa', 'Poin, XP, level, koin, misi, bintang, badge, dan hari beruntun tiap siswa.', 'rekap-siswa', async () => { const r = await MQ.api.rpc('teacher_student_table'); return csv(r, [['Nama', 'full_name'], ['Nama pengguna', 'username'], ['Kelas', 'class_name'], ['Tingkat', 'grade'], ['Level', (x) => lvl(x.xp).level], ['Nama level', (x) => lvl(x.xp).name], ['Poin', 'points'], ['XP', 'xp'], ['Koin', 'coins'], ['Misi selesai', 'missions_done'], ['Bintang', 'stars_total'], ['Badge', 'badges'], ['Hari beruntun', 'streak'], ['Main terakhir', 'last_play_date'], ['Aktif', (x) => (x.active ? 'ya' : 'tidak')]]); }),
      card('Hasil belajar per misi', 'Bintang, persentase terbaik, dan jumlah percobaan setiap siswa pada tiap misi.', 'hasil-misi', async () => { const r = await MQ.api.rpc('teacher_report_missions'); return csv(r, [['Siswa', 'student_name'], ['Kelas', 'class_name'], ['Wilayah', 'region_name'], ['No misi', 'mission_number'], ['Misi', 'mission_title'], ['Bintang terbaik', 'best_stars'], ['Benar terbaik (%)', 'best_pct'], ['Percobaan', 'attempts'], ['Selesai pada', 'completed_at']]); }),
      card('Riwayat transaksi poin', 'Seluruh pencatatan poin, XP, dan koin (termasuk koreksi guru).', 'riwayat-poin', async () => { const [st, lg] = await Promise.all([MQ.api.rpc('teacher_student_table'), MQ.api.sel('point_ledger', '*', (q) => q.order('created_at', { ascending: false }).limit(5000))]); const nm = Object.fromEntries(st.map((s) => [s.id, s.full_name])); return csv(lg, [['Waktu', 'created_at'], ['Siswa', (x) => nm[x.student_id] || x.student_id], ['Jenis', 'kind'], ['Keterangan', (x) => MQ.ledgerName(x)], ['Poin', 'points'], ['XP', 'xp'], ['Koin', 'coins'], ['Bintang', 'stars']]); }),
      card('Soal yang sering salah', 'Daftar soal dengan persentase salah tertinggi.', 'soal-sering-salah', async () => { const r = await MQ.api.rpc('teacher_question_stats', { p_limit: 200 }); return csv(r, [['Soal', 'prompt'], ['Jenis', 'kind'], ['Wilayah', 'region_name'], ['Misi', 'mission_title'], ['Dijawab', 'total'], ['Salah', 'wrong'], ['% salah', 'wrong_pct']]); }));
  }

  MQ.teacher = { render, csv };
})();
