/* Klien ringan untuk server MathQuest Deha (pengganti supabase-js).
   Menyediakan bentuk API yang sama: auth, rpc, dan from(table) dengan select/insert/update/delete/eq/order/limit/single. */
(function () {
  const KEY = 'mq_session';
  const getS = () => {
    try { const s = JSON.parse(localStorage.getItem(KEY)); if (!s || !s.access_token) return null;
      const p = JSON.parse(atob(s.access_token.split('.')[0].replace(/-/g, '+').replace(/_/g, '/')));
      if (p.exp * 1000 < Date.now()) { localStorage.removeItem(KEY); return null; } return s; } catch (e) { return null; }
  };
  const setS = (s) => { try { if (s) localStorage.setItem(KEY, JSON.stringify(s)); else localStorage.removeItem(KEY); } catch (e) { /* abaikan */ } };

  window.MQClient = { create(base) {
    base = (base || '').replace(/\/$/, '');
    const listeners = [];
    const emit = (ev, s) => listeners.forEach((f) => { try { f(ev, s); } catch (e) { /* abaikan */ } });
    const call = async (path, body) => {
      const s = getS(); const headers = { 'content-type': 'application/json' }; if (s) headers.authorization = 'Bearer ' + s.access_token;
      let r;
      try { r = await fetch(base + path, { method: 'POST', headers, body: JSON.stringify(body || {}) }); } catch (e) { return { data: null, error: { message: 'Failed to fetch' } }; }
      let j; try { j = await r.json(); } catch (e) { return { data: null, error: { message: 'Server tidak merespons dengan benar.' } }; }
      return { data: j.data === undefined ? null : j.data, error: j.error || null };
    };
    function builder(t) {
      const b = { table: t, op: 'select', filters: [], order: [], limit: null, single: false };
      const api = {
        select() { return api; }, insert(r) { b.op = 'insert'; b.row = r; return api; }, update(r) { b.op = 'update'; b.row = r; return api; }, delete() { b.op = 'delete'; return api; },
        eq(c, v) { b.filters.push([c, 'eq', v]); return api; }, order(c, o) { b.order.push([c, !(o && o.ascending === false)]); return api; },
        limit(n) { b.limit = n; return api; }, single() { b.single = true; return api; },
        then(res, rej) { return call('/api/table', b).then(res, rej); }
      };
      return api;
    }
    return {
      auth: {
        async signInWithPassword({ email, password }) {
          const r = await call('/api/auth/login', { email, password }); if (r.error) return { data: null, error: r.error };
          setS(r.data.session); emit('SIGNED_IN', r.data.session); return { data: { session: r.data.session }, error: null };
        },
        async signUp({ email, password, options }) {
          const r = await call('/api/auth/signup', { email, password, data: options && options.data }); if (r.error) return { data: null, error: r.error };
          setS(r.data.session); return { data: { user: r.data.user, session: r.data.session }, error: null };
        },
        async signOut() { setS(null); emit('SIGNED_OUT', null); return { error: null }; },
        async getSession() { return { data: { session: getS() } }; },
        onAuthStateChange(cb) { listeners.push(cb); return { data: { subscription: {} } }; }
      },
      rpc: (fn, args) => call('/api/rpc', { fn, args }),
      from: (t) => builder(t)
    };
  } };
})();
