// Shared Odoo JSON-RPC Helper for Netlify Functions

export const DOJOB_FIELD_MAP = {
  1: 'fileIn',
  2: 'progressAW',
  3: 'sendAWkeCust',
  4: 'accAWdariCust',
  5: 'sendKeDigitalPrint',
  6: 'receiveDigital',
  7: 'sendDigitalKeCust',
  8: 'accDigitalDariCust',
  9: 'progressDummy',
  10: 'sendDummy',
  11: 'accDummyDariCust',
  12: 'progressLayout',
  13: 'lemparFileKeCTP',
  14: 'progressLayoutCTP',
  15: 'doneLayoutCTP',
  16: 'review',
  17: 'keluarPlat',
  21: 'progressRevisiAW',
  22: 'progressRevisiDummy',
};

export const FIELD_TO_DOJOB_ID = Object.fromEntries(
  Object.entries(DOJOB_FIELD_MAP).map(([id, field]) => [field, Number(id)])
);

export const TAG_BARU = 26;
export const TAG_REPEAT = 25;

export function getOdooConfig() {
  let url = (process.env.ODOO_URL || '').trim();
  if (url && !url.endsWith('/jsonrpc')) {
    url = url.replace(/\/+$/, '') + '/jsonrpc';
  }
  const db = (process.env.ODOO_DB || '').trim();
  const user = (process.env.ODOO_USER || '').trim();
  const apiKey = (process.env.ODOO_API_KEY || '').trim();
  const projectId = Number(process.env.ODOO_PROJECT_ID || '4');
  const dateFrom = (process.env.ODOO_DATE_FROM || '2026-01-02 00:00:00').trim();

  if (!url || !db || !user || !apiKey) {
    throw new Error('Konfigurasi Odoo belum lengkap di Environment Variables (ODOO_URL, ODOO_DB, ODOO_USER, ODOO_API_KEY)');
  }
  return { url, db, user, apiKey, projectId, dateFrom };
}

export async function jsonRpc(url, service, method, args) {
  const resp = await fetch(url, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Accept': 'application/json',
      'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
    },
    body: JSON.stringify({
      jsonrpc: '2.0',
      method: 'call',
      params: { service, method, args },
      id: 1,
    }),
  });

  if (!resp.ok) {
    const text = await resp.text().catch(() => '');
    throw new Error(`Odoo HTTP ${resp.status}: ${text.slice(0, 200)}`);
  }

  const data = await resp.json();
  if (data.error) {
    throw new Error('Odoo error: ' + JSON.stringify(data.error));
  }
  return data.result;
}

export async function authenticateOdoo(cfg) {
  const uid = await jsonRpc(cfg.url, 'common', 'authenticate', [
    cfg.db,
    cfg.user,
    cfg.apiKey,
    {},
  ]);
  if (!uid) {
    throw new Error('Odoo authentication failed');
  }
  return uid;
}

export async function odooExecute(cfg, uid, model, method, args, kwargs = null) {
  const callArgs = [cfg.db, uid, cfg.apiKey, model, method, args];
  if (kwargs) callArgs.push(kwargs);
  return jsonRpc(cfg.url, 'object', 'execute_kw', callArgs);
}

export function extractName(val) {
  if (Array.isArray(val) && val.length === 2) return val[1] || '';
  return val ? String(val) : '';
}

export function extractId(val) {
  if (Array.isArray(val) && val.length === 2) return val[0];
  return val || null;
}

export function odooDatetimeToIso(val) {
  if (!val) return null;
  if (typeof val === 'string' && /^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$/.test(val)) {
    return val.replace(' ', 'T');
  }
  return val;
}

export function odooDateToIso(val) {
  if (!val) return null;
  if (typeof val === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(val)) {
    return `${val}T00:00:00`;
  }
  return val;
}

export function resolveDojobField(taskDoVal) {
  const doId = Array.isArray(taskDoVal) ? taskDoVal[0] : taskDoVal;
  if (DOJOB_FIELD_MAP[doId]) return DOJOB_FIELD_MAP[doId];
  if (Array.isArray(taskDoVal) && taskDoVal.length === 2 && taskDoVal[1]) {
    const nameNorm = String(taskDoVal[1]).trim().toLowerCase();
    if (nameNorm.includes('desain prima selesai') || nameNorm.includes('design prima selesai')) {
      return 'desainPrimaSelesai';
    }
    if (nameNorm.includes('desain dari prima') || nameNorm.includes('design dari prima')) {
      return 'desainDariPrima';
    }
  }
  return null;
}

export function convertTask(task, dojobMap, tagNameMap = {}) {
  const taskId = task.id;
  const tagIds = Array.isArray(task.tag_ids) ? task.tag_ids : [];
  const tagNamesLower = tagIds.map((tid) => String(tagNameMap[tid] || '').trim().toLowerCase());

  const manufactureBaru = tagIds.includes(TAG_BARU) || tagNamesLower.some((n) => n.includes('baru'));
  const manufactureRepeatPerubahan = tagNamesLower.some((n) => n.includes('perubahan') || n.includes('revisi'));
  const manufactureRepeat =
    (tagIds.includes(TAG_REPEAT) || tagNamesLower.some((n) => n.includes('repeat'))) &&
    !manufactureRepeatPerubahan;

  const tagsList = [];
  if (manufactureBaru) tagsList.push('Baru');
  if (manufactureRepeatPerubahan) tagsList.push('Repeat Perubahan');
  else if (manufactureRepeat) tagsList.push('Repeat');

  const dojobRecords = dojobMap.get(taskId) || [];
  const dojobTimestamps = {};
  const dojobIds = {};

  for (const dj of dojobRecords) {
    const fieldName = resolveDojobField(dj.task_do_id);
    if (fieldName) {
      dojobTimestamps[fieldName] = odooDatetimeToIso(dj.do_date);
      dojobIds[fieldName] = dj.id;
    }
  }

  const sales = extractName(task.user_sales);
  const design = extractName(task.user_design);

  return {
    odooId: taskId,
    odooStageId: extractId(task.stage_id),
    odooDesignId: extractId(task.user_design),
    dojobIds,
    title: task.name || '',
    customer: extractName(task.partner_id),
    productDescription: task.product_description || '',
    orderedQty: Number(task.ordered_qty || 0),
    deliveredQty: Number(task.delivered_qty || 0),
    assignedTo: extractName(task.user_id),
    sales: sales ? sales.toLowerCase() : '',
    design: design ? design.toLowerCase() : '',
    tags: tagsList.join(', '),
    stage: extractName(task.stage_id),
    orderDate: odooDateToIso(task.sale_order_date),
    deadline: odooDateToIso(task.date_deadline),
    fileIn: dojobTimestamps.fileIn || null,
    progressAW: dojobTimestamps.progressAW || null,
    sendAWkeCust: dojobTimestamps.sendAWkeCust || null,
    accAWdariCust: dojobTimestamps.accAWdariCust || null,
    sendKeDigitalPrint: dojobTimestamps.sendKeDigitalPrint || null,
    receiveDigital: dojobTimestamps.receiveDigital || null,
    sendDigitalKeCust: dojobTimestamps.sendDigitalKeCust || null,
    accDigitalDariCust: dojobTimestamps.accDigitalDariCust || null,
    progressDummy: dojobTimestamps.progressDummy || null,
    sendDummy: dojobTimestamps.sendDummy || null,
    accDummyDariCust: dojobTimestamps.accDummyDariCust || null,
    progressLayout: dojobTimestamps.progressLayout || null,
    lemparFileKeCTP: dojobTimestamps.lemparFileKeCTP || null,
    progressLayoutCTP: dojobTimestamps.progressLayoutCTP || null,
    doneLayoutCTP: dojobTimestamps.doneLayoutCTP || null,
    review: dojobTimestamps.review || null,
    keluarPlat: dojobTimestamps.keluarPlat || null,
    progressRevisiAW: dojobTimestamps.progressRevisiAW || null,
    progressRevisiDummy: dojobTimestamps.progressRevisiDummy || null,
    desainDariPrima: dojobTimestamps.desainDariPrima || null,
    desainPrimaSelesai: dojobTimestamps.desainPrimaSelesai || null,
    manufactureBaru,
    manufactureRepeat,
    manufactureRepeatPerubahan,
  };
}

export function jsonResponse(data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: {
      'Content-Type': 'application/json; charset=utf-8',
      'Access-Control-Allow-Origin': '*',
      'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type',
      'Cache-Control': 'no-cache, no-store, must-revalidate',
    },
  });
}
