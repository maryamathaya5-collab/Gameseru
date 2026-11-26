// Server MathQuest Deha: akun + penghubung aman ke Postgres + penyaji aplikasi web.
// Poin/XP/koin hanya berubah lewat fungsi SQL di database; server tidak pernah menerima angka poin dari klien.
const http = require('http'), fs = require('fs'), path = require('path'), crypto = require('crypto');
const db = process.env.MQ_DB_DRIVER ? require(process.env.MQ_DB_DRIVER) : require('./db');

const PORT = +process.env.PORT || 8787;
const WEB = path.resolve(process.env.WEB_DIR || path.join(__dirname, '..', 'web'));
const SECRET = process.env.JWT_SECRET || '';
const TOKEN_DAYS = 7;
const CORS = process.env.CORS_ORIGIN || '';
if (SECRET.length < 24) { console.error('JWT_SECRET wajib diisi (minimal 24 karakter acak).'); process.exit(1); }

// ---------- token bertanda tangan ----------
const b64 = (b) => Buffer.from(b).toString('base64url');
const sign = (s) => crypto.createHmac('sha256', SECRET).update(s).digest('base64url');
function makeToken(uid) { const p = b64(JSON.stringify({ sub: uid, exp: Math.floor(Date.now() / 1000) + TOKEN_DAYS * 86400 })); return p + '.' + sign(p); }
function readToken(h) {
  const m = /^Bearer (.+)$/.exec(h || ''); if (!m) return null;
  const [p, s] = m[1].split('.'); if (!p || !s) return null;
  const a = Buffer.from(s), b = Buffer.from(sign(p)); if (a.length !== b.length || !crypto.timingSafeEqual(a, b)) return null;
  let d; try { d = JSON.parse(Buffer.from(p, 'base64url').toString()); } catch (e) { return null; }
  if (!d.sub || d.exp < Date.now() / 1000) return { expired: true };
  return { uid: d.sub };
}

// ---------- kata sandi ----------
const scrypt = (pw, salt) => new Promise((res, rej) => crypto.scrypt(pw, salt, 32, (e, k) => (e ? rej(e) : res(k))));
async function hashPw(pw) { const salt = crypto.randomBytes(16); return salt.toString('hex') + ':' + (await scrypt(pw, salt)).toString('hex'); }
async function checkPw(pw, stored) {
  const [s, h] = String(stored || '0:0').split(':'); const k = await scrypt(pw, Buffer.from(s, 'hex')); const e = Buffer.from(h, 'hex');
  return e.length === k.length && crypto.timingSafeEqual(k, e);
}

// ---------- pembatas percobaan masuk ----------
const tries = new Map();
function limited(key) {
  const now = Date.now(), r = (tries.get(key) || []).filter((t) => now - t < 10 * 60e3);
  tries.set(key, r); return r.length >= 10;
}
const hit = (key) => { const r = tries.get(key) || []; r.push(Date.now()); tries.set(key, r); };
setInterval(() => { const now = Date.now(); for (const [k, v] of tries) if (!v.some((t) => now - t < 10 * 60e3)) tries.delete(k); }, 60e3).unref();

// ---------- SQL aman ----------
const lit = (v) => {
  if (v === null || v === undefined) return 'null';
  if (typeof v === 'number') { if (!Number.isFinite(v)) throw new Error('angka tidak valid'); return String(v); }
  if (typeof v === 'boolean') return String(v);
  const s = typeof v === 'object' ? JSON.stringify(v) : String(v);
  if (s.includes('\0')) throw new Error('teks tidak valid');
  return "'" + s.replace(/'/g, "''") + "'";
};
const ident = (s) => { if (typeof s !== 'string' || !/^[a-z_][a-z0-9_]*$/.test(s)) throw new Error('nama tidak valid'); return s; };
const SETOF = new Set(['leaderboard', 'teacher_student_table', 'teacher_question_stats', 'teacher_report_missions']);
const AGG = (inner) => `select coalesce(jsonb_agg(to_jsonb(x)),'[]'::jsonb) from (${inner}) x`;
const where = (f) => (f || []).length ? ' where ' + f.map((a) => { if (!Array.isArray(a) || a[1] !== 'eq') throw new Error('filter tidak didukung'); return `${ident(a[0])} = ${lit(a[2])}`; }).join(' and ') : '';

function rpcSql(fn, a) {
  const args = Object.entries(a || {}).map(([k, v]) => `${ident(k)} => ${lit(v)}`).join(', ');
  return SETOF.has(fn) ? `select coalesce(jsonb_agg(to_jsonb(t)),'[]'::jsonb) from ${ident(fn)}(${args}) t` : `select to_jsonb(${ident(fn)}(${args}))`;
}
function tableSql(b) {
  const t = ident(b.table);
  if (b.op === 'select') {
    const ord = (b.order || []).map(([c, asc]) => `${ident(c)} ${asc ? 'asc' : 'desc'}`).join(', ');
    const lim = b.limit ? ' limit ' + Math.min(Math.max(+b.limit | 0, 1), 5000) : '';
    return AGG(`select * from ${t}${where(b.filters)}${ord ? ' order by ' + ord : ''}${lim}`);
  }
  if (!b.row || typeof b.row !== 'object') { if (b.op !== 'delete') throw new Error('data kosong'); }
  if (b.op === 'insert') { const cols = Object.keys(b.row).map(ident).join(', '); return `with x as (insert into ${t} (${cols}) select ${cols} from jsonb_populate_record(null::${t}, ${lit(b.row)}::jsonb) returning *) select coalesce(jsonb_agg(to_jsonb(x)),'[]'::jsonb) from x`; }
  if (b.op === 'update') { if (!(b.filters || []).length) throw new Error('update wajib memakai filter'); const cols = Object.keys(b.row).map(ident).join(', '); return `with x as (update ${t} set (${cols}) = (select ${cols} from jsonb_populate_record(null::${t}, ${lit(b.row)}::jsonb))${where(b.filters)} returning *) select coalesce(jsonb_agg(to_jsonb(x)),'[]'::jsonb) from x`; }
  if (b.op === 'delete') { if (!(b.filters || []).length) throw new Error('hapus wajib memakai filter'); return `with x as (delete from ${t}${where(b.filters)} returning *) select coalesce(jsonb_agg(to_jsonb(x)),'[]'::jsonb) from x`; }
  throw new Error('operasi tidak dikenal');
}
const pgMsg = (e) => String((e && (e.message || e.pgmessage)) || e || 'Galat').replace(/^ERROR:\s*/, '').split('\n')[0].slice(0, 300);

// ---------- penangan ----------
async function handle(path_, b, tok, ip) {
  if (path_ === '/api/auth/signup') {
    const email = String(b.email || '').trim().toLowerCase(), pw = String(b.password || '');
    if (!/^[^\s@]{1,64}@[^\s@]{1,120}$/.test(email)) return { error: { message: 'Email tidak valid.' } };
    if (pw.length < 6) return { error: { message: 'Password should be at least 6 characters' } };
    if (pw.length > 200) return { error: { message: 'Kata sandi terlalu panjang.' } };
    if (limited('su|' + ip)) return { error: { message: 'Too many requests' } }; hit('su|' + ip);
    const meta = b.data && typeof b.data === 'object' ? b.data : {};
    const h = await hashPw(pw);
    try {
      const id = await db.query({ role: 'owner' }, `with u as (insert into auth.users(email, raw_user_meta_data) values (${lit(email)}, ${lit(meta)}::jsonb) returning id), c as (insert into auth.credentials(user_id, hash) select id, ${lit(h)} from u) select to_jsonb(id) from u`);
      return { data: { user: { id }, token: makeToken(id), session: { user: { id }, access_token: makeToken(id) } } };
    } catch (e) {
      const m = pgMsg(e);
      if (/duplicate key|already exists/i.test(m)) return { error: { message: 'User already registered' } };
      return { error: { message: 'Database error saving new user' } };
    }
  }
  if (path_ === '/api/auth/login') {
    const email = String(b.email || '').trim().toLowerCase(), pw = String(b.password || '');
    const key = 'li|' + ip + '|' + email;
    if (limited(key)) return { error: { message: 'Too many requests' } };
    const row = await db.query({ role: 'owner' }, `select to_jsonb(x) from (select u.id, c.hash from auth.users u join auth.credentials c on c.user_id = u.id where u.email = ${lit(email)}) x`);
    const good = await checkPw(pw.slice(0, 200), row && row.hash);
    if (!row || !good) { hit(key); return { error: { message: 'Invalid login credentials' } }; }
    return { data: { session: { user: { id: row.id }, access_token: makeToken(row.id) } } };
  }
  if (path_ === '/api/rpc' || path_ === '/api/table') {
    if (tok && tok.expired) return { error: { message: 'JWT expired' } };
    const ctx = { role: 'user', uid: tok ? tok.uid : null };
    const sql = path_ === '/api/rpc' ? rpcSql(b.fn, b.args) : tableSql(b);
    let data = await db.query(ctx, sql);
    if (path_ === '/api/table' && b.single) { if (!Array.isArray(data) || data.length !== 1) return { error: { message: 'JSON object requested, multiple (or no) rows returned' } }; data = data[0]; }
    return { data };
  }
  return null;
}

// ---------- HTTP ----------
const MIME = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.ico': 'image/x-icon', '.webmanifest': 'application/manifest+json' };
const SEC = {
  'x-content-type-options': 'nosniff', 'x-frame-options': 'DENY', 'referrer-policy': 'same-origin',
  'content-security-policy': "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data:; connect-src 'self' " + CORS + "; frame-ancestors 'none'"
};
http.createServer((req, res) => {
  const send = (code, body, type, extra) => { res.writeHead(code, Object.assign({ 'content-type': type || 'application/json' }, SEC, CORS ? { 'access-control-allow-origin': CORS, 'access-control-allow-headers': 'authorization, content-type', 'vary': 'origin' } : {}, extra || {})); res.end(Buffer.isBuffer(body) || typeof body === 'string' ? body : JSON.stringify(body)); };
  const ip = String(req.headers['x-forwarded-for'] || req.socket.remoteAddress || '').split(',')[0].trim();
  if (req.method === 'OPTIONS') return send(204, '');
  if (req.method === 'POST' && req.url.startsWith('/api/')) {
    let buf = '', big = false;
    req.on('data', (c) => { buf += c; if (buf.length > 200000) { big = true; req.destroy(); } });
    req.on('end', async () => {
      if (big) return;
      try {
        const b = JSON.parse(buf || '{}');
        const r = await handle(req.url.split('?')[0], b, readToken(req.headers.authorization), ip);
        if (!r) return send(404, { error: { message: 'Tidak ditemukan' } });
        send(200, r);
      } catch (e) { send(200, { error: { message: pgMsg(e) } }); }
    });
    return;
  }
  if (req.method !== 'GET' && req.method !== 'HEAD') return send(405, 'Metode tidak diizinkan', 'text/plain');
  let p = decodeURIComponent(req.url.split('?')[0]); if (p === '/') p = '/index.html';
  const f = path.resolve(WEB, '.' + p);
  if (!f.startsWith(WEB + path.sep) || !fs.existsSync(f) || !fs.statSync(f).isFile()) return send(404, 'Tidak ditemukan', 'text/plain');
  send(200, fs.readFileSync(f), MIME[path.extname(f)] || 'application/octet-stream', { 'cache-control': 'no-cache' });
}).listen(PORT, () => console.log('MathQuest Deha berjalan di port ' + PORT));
