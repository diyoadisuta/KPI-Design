/* ========================================
   Supabase Configuration
   KPI Dashboard — Divisi Design
   ----------------------------------------
   CATATAN KEAMANAN:
   Saat dijalankan melalui `python server.py`, endpoint `/supabase-config.js`
   akan di-intercept secara dinamis oleh backend untuk menyuntikkan nilai
   `SUPABASE_URL` dan `SUPABASE_ANON_KEY` dari file `.env` lokal.
   Jangan menuliskan kredensial rahasia secara hardcoded di file ini.
   ======================================== */

const SUPABASE_URL = (typeof window !== 'undefined' && window.__KPI_ENV__ && window.__KPI_ENV__.SUPABASE_URL) || '';
const SUPABASE_ANON_KEY = (typeof window !== 'undefined' && window.__KPI_ENV__ && window.__KPI_ENV__.SUPABASE_ANON_KEY) || '';

// Initialize Supabase client
let supabaseClient = null;
try {
  if (SUPABASE_URL && SUPABASE_ANON_KEY && typeof supabase !== 'undefined' && supabase.createClient) {
    supabaseClient = supabase.createClient(SUPABASE_URL, SUPABASE_ANON_KEY);
    console.log('[OK] Supabase client initialized');
  } else {
    console.warn('[WARN] Supabase configuration not injected or SDK not loaded, using fallback mode');
  }
} catch (e) {
  console.error('[ERR] Supabase initialization error:', e);
  supabaseClient = null;
}
