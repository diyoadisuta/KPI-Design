import { SYSTEM_PROMPT, callGemini, searchOutlineKb } from './_lib/gemini.mjs';
import { jsonResponse } from './_lib/odoo.mjs';

export default async (req) => {
  if (req.method === 'OPTIONS') return jsonResponse({ ok: true }, 200);
  if (req.method !== 'POST') return jsonResponse({ error: 'Method Not Allowed' }, 405);

  try {
    const body = await req.json();
    const userMessage = (body.message || '').trim();
    const context = body.context || {};
    const history = Array.isArray(body.history) ? body.history : [];

    if (!userMessage) {
      return jsonResponse({ error: 'Message kosong' }, 400);
    }

    const ctxParts = [];
    if (context.totalTasks !== undefined && context.totalTasks !== null) {
      ctxParts.push(`Total task aktif: ${context.totalTasks}`);
    }
    if (context.kpiMode) {
      ctxParts.push(`Mode KPI: ${String(context.kpiMode).toUpperCase()} (Target: <= ${context.targetSpeedDays || 8} hari kerja)`);
    }
    if (context.avgSpeed !== undefined && context.avgSpeed !== null) {
      const medTxt = context.medianSpeed !== undefined && context.medianSpeed !== null ? ` | Median: ${context.medianSpeed} hr` : '';
      const waitTxt = context.avgClientWait !== undefined && context.avgClientWait !== null ? ` | Avg Tunggu Klien: ${context.avgClientWait} hr` : '';
      ctxParts.push(`Rata-rata kecepatan: ${context.avgSpeed} hari kerja${medTxt}${waitTxt}`);
    }
    if (context.primaDesignCount !== undefined && context.primaDesignCount !== null) {
      ctxParts.push(`Order Desain dari Prima (2027, non-bobot Prepress): ${context.primaDesignCount} project`);
    }
    if (Array.isArray(context.designers) && context.designers.length) {
      const lines = context.designers.map((d) => {
        let info = `  - ${d.name}: ${d.count} task`;
        if (d.points !== undefined && d.points !== null) {
          info += `, ${d.points} pt`;
        }
        if (d.avgSpeed !== undefined && d.avgSpeed !== null) {
          info += `, avg ${d.avgSpeed} hr`;
        }
        return info;
      });
      ctxParts.push('Beban & Poin Kontribusi designer:\n' + lines.join('\n'));
    }
    if (Array.isArray(context.stageDistribution) && context.stageDistribution.length) {
      const lines = context.stageDistribution.map((s) => `  - ${s.name}: ${s.count} task`);
      ctxParts.push('Distribusi stage:\n' + lines.join('\n'));
    }
    if (Array.isArray(context.workflowAvg) && context.workflowAvg.length) {
      const lines = context.workflowAvg
        .filter((w) => w.avg !== undefined && w.avg !== null)
        .map((w) => `  - ${w.label}: ${w.avg} hari avg (${w.count} data)`);
      if (lines.length) {
        ctxParts.push('Rata-rata durasi tahapan workflow:\n' + lines.join('\n'));
      }
    }

    const contextStr = ctxParts.length ? ctxParts.join('\n\n') : 'Tidak ada data tersedia saat ini.';
    const { contextText: kbContext, sources: kbSources } = await searchOutlineKb(userMessage, 3);
    const kbSection = kbContext ? `\n\n=== REFERENSI KNOWLEDGE BASE (kb.primaprint.co.id) ===\n${kbContext}` : '';
    const userPrompt = `=== DATA KPI SAAT INI ===\n${contextStr}${kbSection}\n\n=== PERTANYAAN USER ===\n${userMessage}`;

    const contents = [];
    for (const h of history.slice(-4)) {
      const text = h.text || h.content || '';
      if (text) {
        contents.push({
          role: h.role === 'assistant' ? 'model' : 'user',
          parts: [{ text }],
        });
      }
    }
    contents.push({
      role: 'user',
      parts: [{ text: userPrompt }],
    });

    const { text, model } = await callGemini({
      systemInstruction: SYSTEM_PROMPT,
      contents,
      temperature: 0.7,
    });

    return jsonResponse({ reply: text, success: true, model, kbSources });
  } catch (err) {
    return jsonResponse({ error: err.message }, 500);
  }
};
