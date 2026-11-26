/* Lapisan data: SEMUA komunikasi dengan server MathQuest lewat sini.
   Siswa tidak pernah menulis poin/XP/koin: hanya memanggil fungsi server (rpc). */
(function () {
  const MQ = window.MQ;
  const cfg = window.MQ_CONFIG || {};
  const EMAIL_DOMAIN = 'siswa.mathquest-deha.app';
  MQ.configured = typeof cfg.API_URL === 'string';

  const friendly = (m) => {
    m = String(m || '');
    if (/Invalid login credentials/i.test(m)) return 'Nama pengguna atau kata sandi salah.';
    if (/already registered|already been registered/i.test(m)) return 'Nama pengguna atau email ini sudah dipakai.';
    if (/Password should be|at least 6/i.test(m)) return 'Kata sandi minimal 6 karakter.';
    if (/Database error saving new user/i.test(m)) return 'Pendaftaran gagal. Periksa kode kelas atau kode guru.';
    if (/rate limit|too many/i.test(m)) return 'Terlalu banyak percobaan. Tunggu sebentar lalu coba lagi.';
    if (/Failed to fetch|NetworkError|network/i.test(m)) return 'Tidak ada koneksi internet. Coba lagi ya.';
    if (/JWT expired/i.test(m)) return 'Sesi habis. Silakan masuk lagi.';
    return m;
  };
  MQ.friendly = friendly;

  MQ.sb = MQ.configured ? window.MQClient.create(cfg.API_URL) : null;
  const sb = () => { if (!MQ.sb) throw new Error('Aplikasi belum dihubungkan ke server. Periksa web/config.js.'); return MQ.sb; };
  const unwrap = async (p) => { const { data, error } = await p; if (error) throw new Error(friendly(error.message)); return data; };

  MQ.api = {
    usernameOk: (u) => /^[a-z0-9_]{3,20}$/.test(u),
    async signIn(id, pw) {
      id = String(id || '').trim().toLowerCase();
      const email = id.includes('@') ? id : `${id}@${EMAIL_DOMAIN}`;
      return unwrap(sb().auth.signInWithPassword({ email, password: pw }));
    },
    async signUpStudent({ username, password, fullName, classCode }) {
      username = username.trim().toLowerCase();
      if (!MQ.api.usernameOk(username)) throw new Error('Nama pengguna: 3–20 huruf kecil, angka, atau _ (tanpa spasi).');
      const cls = (window.MQ_CONFIG || {}).MODE === 'local' ? {} : await unwrap(sb().rpc('check_class_code', { p_code: classCode }));
      if (!cls) throw new Error('Kode kelas tidak ditemukan. Tanyakan kode ke gurumu.');
      const data = await unwrap(sb().auth.signUp({ email: `${username}@${EMAIL_DOMAIN}`, password,
        options: { data: { full_name: fullName.trim(), class_code: classCode.trim().toUpperCase(), username } } }));
      return { data, cls };
    },
    async signUpTeacher({ email, password, fullName, teacherCode }) {
      return unwrap(sb().auth.signUp({ email: email.trim().toLowerCase(), password,
        options: { data: { full_name: fullName.trim(), want_role: 'teacher', teacher_code: teacherCode.trim() } } }));
    },
    signOut: () => sb().auth.signOut(),
    async session() { const { data } = await sb().auth.getSession(); return data.session; },
    onAuth: (cb) => sb().auth.onAuthStateChange(cb),

    rpc: (fn, args) => unwrap(sb().rpc(fn, args || {})),
    sel: (table, cols, mod) => { let q = sb().from(table).select(cols || '*'); if (mod) q = mod(q); return unwrap(q); },
    ins: (table, row) => unwrap(sb().from(table).insert(row).select()),
    upd: (table, patch, mod) => unwrap(mod(sb().from(table).update(patch)).select()),
    del: (table, mod) => unwrap(mod(sb().from(table).delete()).select()),

    async me(uid) {
      const p = await MQ.api.sel('profiles', '*', (q) => q.eq('id', uid).single());
      p.cls = null;
      if (p.class_id) { try { p.cls = await MQ.api.sel('classes', '*', (q) => q.eq('id', p.class_id).single()); } catch (e) { /* kelas tak terbaca */ } }
      return p;
    },
    async loadStatic() {
      const [regions, missions, badges, levels, rules, shop] = await Promise.all([
        MQ.api.sel('regions', '*', (q) => q.order('sort_order')),
        MQ.api.sel('missions', '*', (q) => q.eq('active', true).order('region_id').order('number')),
        MQ.api.sel('badges', '*', (q) => q.eq('active', true).order('sort_order')),
        MQ.api.sel('levels', '*', (q) => q.order('level')),
        MQ.api.sel('game_rules', '*'),
        MQ.api.sel('shop_items', '*', (q) => q.eq('active', true).order('sort_order'))
      ]);
      const R = {}; rules.forEach((r) => { R[r.key] = r.value; });
      return { regions, missions, badges, levels, rules: R, shop };
    },
    async loadProgress(uid) {
      const [mp, rp, bp, ub, inv] = await Promise.all([
        MQ.api.sel('mission_progress', '*', (q) => q.eq('student_id', uid)),
        MQ.api.sel('region_progress', '*', (q) => q.eq('student_id', uid)),
        MQ.api.sel('boss_progress', '*', (q) => q.eq('student_id', uid)),
        MQ.api.sel('user_badges', '*', (q) => q.eq('student_id', uid)),
        MQ.api.sel('inventory', '*', (q) => q.eq('student_id', uid))
      ]);
      const by = (a, k) => Object.fromEntries(a.map((x) => [x[k], x]));
      return { mission: by(mp, 'mission_id'), region: by(rp, 'region_id'), boss: by(bp, 'region_id'), badges: by(ub, 'badge_code'), inv: by(inv, 'item_id') };
    }
  };
})();
