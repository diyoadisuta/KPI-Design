import {
  FIELD_TO_DOJOB_ID,
  getOdooConfig,
  authenticateOdoo,
  odooExecute,
  jsonResponse,
} from './_lib/odoo.mjs';

function formatOdooDatetime(isoStr) {
  if (!isoStr) return null;
  const d = new Date(isoStr);
  if (Number.isNaN(d.getTime())) return isoStr;
  const pad = (n) => String(n).padStart(2, '0');
  return `${d.getUTCFullYear()}-${pad(d.getUTCMonth() + 1)}-${pad(d.getUTCDate())} ${pad(d.getUTCHours())}:${pad(d.getUTCMinutes())}:${pad(d.getUTCSeconds())}`;
}

export default async (req) => {
  if (req.method === 'OPTIONS') return jsonResponse({ ok: true }, 200);
  if (req.method !== 'POST') return jsonResponse({ error: 'Method Not Allowed' }, 405);

  try {
    const body = await req.json();
    const { taskId, fieldName, doDate, dojobId } = body;

    if (!taskId || !fieldName) {
      return jsonResponse({ error: 'taskId and fieldName are required' }, 400);
    }

    const doId = FIELD_TO_DOJOB_ID[fieldName];
    if (!doId) {
      return jsonResponse({ error: `Unknown fieldName: ${fieldName}` }, 400);
    }

    const odooDate = formatOdooDatetime(doDate);
    const cfg = getOdooConfig();
    const uid = await authenticateOdoo(cfg);

    if (dojobId && odooDate) {
      await odooExecute(cfg, uid, 'task.dojob', 'write', [[Number(dojobId)], { do_date: odooDate }]);
      return jsonResponse({ success: true, action: 'updated', dojobId });
    }
    if (dojobId && !odooDate) {
      await odooExecute(cfg, uid, 'task.dojob', 'unlink', [[Number(dojobId)]]);
      return jsonResponse({ success: true, action: 'deleted', dojobId });
    }
    if (odooDate) {
      const newId = await odooExecute(cfg, uid, 'task.dojob', 'create', [
        {
          task_id: Number(taskId),
          task_do_id: doId,
          do_date: odooDate,
        },
      ]);
      return jsonResponse({ success: true, action: 'created', dojobId: newId });
    }

    return jsonResponse({ success: true, action: 'noop' });
  } catch (err) {
    return jsonResponse({ error: err.message, type: err.name || 'Error' }, 500);
  }
};
