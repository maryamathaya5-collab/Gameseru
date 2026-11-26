// Penghubung Postgres (memakai paket "pg"). Setiap permintaan = satu transaksi.
// ctx = { uid, role }  role: 'owner' (pemilik DB, untuk akun) | 'user' (peran authenticated/anon + RLS)
const { Pool } = require('pg');
if (!process.env.DATABASE_URL) { console.error('DATABASE_URL belum diisi.'); process.exit(1); }
const pool = new Pool({ connectionString: process.env.DATABASE_URL, max: 6, idleTimeoutMillis: 20000 });
pool.on('error', (e) => console.error('pool error', e.message));

async function query(ctx, sql) {
  const c = await pool.connect();
  try {
    await c.query('begin');
    await c.query("set local statement_timeout = '8s'");
    if (ctx.role === 'user') {
      await c.query("select set_config('request.jwt.claim.sub', $1, true)", [ctx.uid || '']);
      await c.query(ctx.uid ? 'set local role authenticated' : 'set local role anon');
    }
    const r = await c.query(sql);
    await c.query('commit');
    if (!r.rows.length) return null;
    return Object.values(r.rows[0])[0];
  } catch (e) {
    try { await c.query('rollback'); } catch (x) { /* abaikan */ }
    throw e;
  } finally { c.release(); }
}
module.exports = { query };
