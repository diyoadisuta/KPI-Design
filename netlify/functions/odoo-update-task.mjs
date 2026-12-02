import {
  getOdooConfig,
  authenticateOdoo,
  odooExecute,
  jsonResponse,
} from './_lib/odoo.mjs';

export default async (req) => {
  if (req.method === 'OPTIONS') return jsonResponse({ ok: true }, 200);
  if (req.method !== 'POST') return jsonResponse({ error: 'Method Not Allowed' }, 405);

  try {
    const body = await req.json();
    const taskId = body.taskId;
    if (!taskId) {
      return jsonResponse({ error: 'taskId is required' }, 400);
    }

    const vals = {};
    if (body.stageId !== undefined && body.stageId !== null) {
      vals.stage_id = Number(body.stageId);
    }
    if (body.designId !== undefined && body.designId !== null) {
      vals.user_design = body.designId ? Number(body.designId) : false;
    }

    if (Object.keys(vals).length === 0) {
      return jsonResponse({ error: 'No fields to update' }, 400);
    }

    const cfg = getOdooConfig();
    const uid = await authenticateOdoo(cfg);
    await odooExecute(cfg, uid, 'project.task', 'write', [[Number(taskId)], vals]);

    return jsonResponse({ success: true, taskId, updated: vals });
  } catch (err) {
    return jsonResponse({ error: err.message, type: err.name || 'Error' }, 500);
  }
};
