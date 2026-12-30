import {
  getOdooConfig,
  authenticateOdoo,
  odooExecute,
  extractId,
  convertTask,
  jsonResponse,
} from './_lib/odoo.mjs';

export default async (req) => {
  if (req.method === 'OPTIONS') return jsonResponse({ ok: true }, 200);
  if (req.method !== 'POST') return jsonResponse({ error: 'Method Not Allowed' }, 405);

  try {
    const cfg = getOdooConfig();
    const uid = await authenticateOdoo(cfg);

    const domain = [
      ['project_id', '=', cfg.projectId],
      ['create_date', '>=', cfg.dateFrom],
    ];

    const taskFields = [
      'id',
      'name',
      'active',
      'partner_id',
      'product_description',
      'ordered_qty',
      'delivered_qty',
      'user_id',
      'user_sales',
      'user_design',
      'tag_ids',
      'stage_id',
      'sale_order_date',
      'date_deadline',
      'task_dojob',
    ];

    const tasks = await odooExecute(cfg, uid, 'project.task', 'search_read', [domain], {
      fields: taskFields,
      order: 'sale_order_date desc, create_date desc',
      context: { active_test: false },
    });

    const allDojobIds = [];
    for (const t of tasks) {
      if (Array.isArray(t.task_dojob)) {
        allDojobIds.push(...t.task_dojob);
      }
    }

    const dojobRecords = [];
    const BATCH = 5000;
    for (let i = 0; i < allDojobIds.length; i += BATCH) {
      const batchIds = allDojobIds.slice(i, i + BATCH);
      const batch = await odooExecute(
        cfg,
        uid,
        'task.dojob',
        'search_read',
        [[['id', 'in', batchIds]]],
        { fields: ['id', 'task_do_id', 'do_date', 'task_id', 'description'] }
      );
      dojobRecords.push(...batch);
    }

    const dojobMap = new Map();
    for (const dj of dojobRecords) {
      const tid = Array.isArray(dj.task_id) ? dj.task_id[0] : dj.task_id;
      if (!dojobMap.has(tid)) dojobMap.set(tid, []);
      dojobMap.get(tid).push(dj);
    }

    const stages = await odooExecute(cfg, uid, 'project.task.type', 'search_read', [[]], {
      fields: ['id', 'name', 'sequence', 'fold'],
    });

    const validDesignerIds = [
      ...new Set(
        tasks
          .map((t) => extractId(t.user_design))
          .filter((id) => typeof id === 'number')
      ),
    ];

    const designers = validDesignerIds.length
      ? await odooExecute(
          cfg,
          uid,
          'res.users',
          'search_read',
          [[['id', 'in', validDesignerIds]]],
          { fields: ['id', 'name'] }
        )
      : [];

    const allTagIds = [
      ...new Set(
        tasks.flatMap((t) => (Array.isArray(t.tag_ids) ? t.tag_ids : [])).filter((id) => typeof id === 'number')
      ),
    ];
    let tagNameMap = {};
    if (allTagIds.length) {
      try {
        const tagRecords = await odooExecute(
          cfg,
          uid,
          'project.tags',
          'search_read',
          [[['id', 'in', allTagIds]]],
          { fields: ['id', 'name'] }
        );
        tagNameMap = Object.fromEntries(tagRecords.map((tg) => [tg.id, tg.name || '']));
      } catch {
        tagNameMap = {};
      }
    }

    const converted = tasks.map((t) => convertTask(t, dojobMap, tagNameMap));
    const activeCount = tasks.filter((t) => t.active).length;
    const archivedCount = tasks.length - activeCount;

    return jsonResponse({
      success: true,
      total: converted.length,
      active: activeCount,
      archived: archivedCount,
      stages: stages.sort((a, b) => (a.sequence || 0) - (b.sequence || 0)),
      designers,
      data: converted,
    });
  } catch (err) {
    return jsonResponse({ error: err.message, type: err.name || 'Error' }, 500);
  }
};
