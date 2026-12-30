import { jsonResponse } from './_lib/odoo.mjs';

export default async (req) => {
  if (req.method === 'OPTIONS') return jsonResponse({ ok: true }, 200);
  if (req.method !== 'POST') return jsonResponse({ error: 'Method Not Allowed' }, 405);

  try {
    const expectedPin = (process.env.CMS_ADMIN_PIN || '').trim();
    if (!expectedPin) {
      return jsonResponse(
        { success: false, error: 'CMS_ADMIN_PIN belum diatur di Environment Variables Netlify' },
        500
      );
    }

    const body = await req.json().catch(() => ({}));
    const pin = String(body.pin || '').trim();

    if (!pin || pin !== expectedPin) {
      return jsonResponse({ success: false, error: 'PIN Admin salah' }, 401);
    }

    return jsonResponse({ success: true }, 200);
  } catch (err) {
    return jsonResponse({ success: false, error: err.message }, 500);
  }
};
