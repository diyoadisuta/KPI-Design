import { SYSTEM_PROMPT, callGemini, extractJsonObject } from './_lib/gemini.mjs';
import { jsonResponse } from './_lib/odoo.mjs';

export default async (req) => {
  if (req.method === 'OPTIONS') return jsonResponse({ ok: true }, 200);
  if (req.method !== 'POST') return jsonResponse({ error: 'Method Not Allowed' }, 405);

  try {
    const body = await req.json();
    const system = body.system || SYSTEM_PROMPT;
    const prompt = (body.prompt || '').trim();

    if (!prompt) {
      return jsonResponse({ error: 'Prompt kosong' }, 400);
    }

    const { text, model } = await callGemini({
      systemInstruction: system,
      contents: [{ role: 'user', parts: [{ text: prompt }] }],
      temperature: 0.4,
      responseMimeType: 'application/json',
    });

    const insights = extractJsonObject(text);
    return jsonResponse({ success: true, model, insights });
  } catch (err) {
    return jsonResponse({ error: err.message }, 500);
  }
};
