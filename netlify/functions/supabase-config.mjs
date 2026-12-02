// Dynamically injects Supabase configuration from Netlify Environment Variables

export default async () => {
  const supabaseUrl = (process.env.SUPABASE_URL || '').trim();
  const supabaseAnonKey = (process.env.SUPABASE_ANON_KEY || '').trim();

  const jsContent = `/* ========================================
   Supabase Configuration (Runtime Injected by Netlify)
   KPI Dashboard — Divisi Design
   ======================================== */

const SUPABASE_URL = ${JSON.stringify(supabaseUrl)};
const SUPABASE_ANON_KEY = ${JSON.stringify(supabaseAnonKey)};

let supabaseClient = null;
try {
  if (SUPABASE_URL && SUPABASE_ANON_KEY && typeof supabase !== 'undefined' && supabase.createClient) {
    supabaseClient = supabase.createClient(SUPABASE_URL, SUPABASE_ANON_KEY);
    console.log('[OK] Supabase client initialized');
  } else {
    console.warn('[WARN] Supabase configuration empty or SDK not loaded, using fallback mode');
  }
} catch (e) {
  console.error('[ERR] Supabase initialization error:', e);
  supabaseClient = null;
}
`;

  return new Response(jsContent, {
    status: 200,
    headers: {
      'Content-Type': 'application/javascript; charset=utf-8',
      'Cache-Control': 'no-cache, no-store, must-revalidate',
    },
  });
};
