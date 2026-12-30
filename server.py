"""
KPI Dashboard Server with Odoo API Proxy + Local Ollama AI Assistant

Custom HTTP server that:
1. Serves static files (index.html, app.js, style.css, etc.)
2. Provides API endpoints for Odoo integration:
   - POST /api/odoo/sync       — Fetch all tasks from Odoo, convert, save to data.json
   - POST /api/odoo/update-task — Update task fields (designer, stage) in Odoo
   - POST /api/odoo/update-dojob — Create/update workflow timestamps in Odoo
3. Provides AI Assistant endpoint:
   - POST /api/ai/chat         — Send message + KPI context to Local Ollama, return reply
   - POST /api/ai/report       — Generate structured JSON insights for the AI PPTX report

Usage: python server.py
       python server.py --port 8000
"""

import json
import urllib.request
import urllib.parse
import urllib.error
import os
import sys
import io
import re
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from datetime import datetime
import traceback

# Force UTF-8 output on Windows
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))


def load_env_file(env_path=None):
    """Load environment variables from .env file (uses python-dotenv if available, or built-in parser)."""
    if env_path is None:
        env_path = os.path.join(SCRIPT_DIR, '.env')
    try:
        from dotenv import load_dotenv
        load_dotenv(env_path)
        return
    except ImportError:
        pass

    if not os.path.exists(env_path):
        return

    with open(env_path, 'r', encoding='utf-8') as f:
        for raw_line in f:
            line = raw_line.strip()
            if not line or line.startswith('#') or '=' not in line:
                continue
            key, val = line.split('=', 1)
            key = key.strip()
            val = val.strip()
            if len(val) >= 2 and ((val[0] == '"' and val[-1] == '"') or (val[0] == "'" and val[-1] == "'")):
                val = val[1:-1]
            if key and key not in os.environ:
                os.environ[key] = val


load_env_file()

# ===== Odoo Configuration (loaded from .env) =====
_raw_odoo_url = os.environ.get('ODOO_URL', '').strip()
if _raw_odoo_url and not _raw_odoo_url.endswith('/jsonrpc'):
    _raw_odoo_url = _raw_odoo_url.rstrip('/') + '/jsonrpc'
ODOO_URL = _raw_odoo_url
ODOO_DB = os.environ.get('ODOO_DB', '').strip()
ODOO_USER = os.environ.get('ODOO_USER', '').strip()
ODOO_API_KEY = os.environ.get('ODOO_API_KEY', '').strip()
PROJECT_ID = int(os.environ.get('ODOO_PROJECT_ID', '4'))
DATE_FROM = os.environ.get('ODOO_DATE_FROM', '2026-01-02 00:00:00').strip()

# ===== Supabase Configuration (loaded from .env for frontend injection) =====
SUPABASE_URL = os.environ.get('SUPABASE_URL', '').strip()
SUPABASE_ANON_KEY = os.environ.get('SUPABASE_ANON_KEY', '').strip()

# ===== CMS Admin PIN (loaded from .env) =====
CMS_ADMIN_PIN = os.environ.get('CMS_ADMIN_PIN', '').strip()

# ===== Outline Knowledge Base Configuration (loaded from .env) =====
OUTLINE_URL = os.environ.get('OUTLINE_URL', 'https://kb.primaprint.co.id').strip().rstrip('/')
OUTLINE_API_KEY = os.environ.get('OUTLINE_API_KEY', '').strip()

# ===== Odoo Field Mappings =====
DOJOB_FIELD_MAP = {
    1:  'fileIn',
    2:  'progressAW',
    3:  'sendAWkeCust',
    4:  'accAWdariCust',
    5:  'sendKeDigitalPrint',
    6:  'receiveDigital',
    7:  'sendDigitalKeCust',
    8:  'accDigitalDariCust',
    9:  'progressDummy',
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
}

# Reverse map: field name -> task.do ID
FIELD_TO_DOJOB_ID = {v: k for k, v in DOJOB_FIELD_MAP.items()}

TAG_BARU = 26
TAG_REPEAT = 25

# ===== Google Gemini AI Configuration (loaded from .env) =====
DEFAULT_GEMINI_MODELS = ['gemini-3.8-flash', 'gemini-3.5-flash', 'gemini-3.5-flash-lite']
RETIRED_GEMINI_MODELS = {'gemini-2.0-flash', 'gemini-2.0-flash-lite', 'gemini-1.5-flash', 'gemini-1.5-pro'}

GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', '').strip()
GEMINI_API_BASE = os.environ.get('GEMINI_API_BASE', '').strip().rstrip('/')
_gemini_models_env = os.environ.get('GEMINI_MODELS', ','.join(DEFAULT_GEMINI_MODELS))
_configured_models = [m.strip() for m in _gemini_models_env.split(',') if m.strip() and m.strip() not in RETIRED_GEMINI_MODELS]
GEMINI_MODELS = list(dict.fromkeys(DEFAULT_GEMINI_MODELS + _configured_models))

SYSTEM_PROMPT = """Kamu adalah AI Assistant KPI untuk Divisi Design & Layout Prepress (Pra-CTP) di sebuah perusahaan percetakan.
Tugas kamu:
1. Menganalisis data KPI (kecepatan kerja, beban kerja designer, lead time)
2. Mengidentifikasi hambatan/bottleneck dalam alur kerja (workflow)
3. Memberikan rekomendasi konkret dan actionable berdasarkan SOP resmi divisi
4. Menjawab pertanyaan spesifik tentang performa designer atau tahapan produksi

Gunakan bahasa Indonesia yang natural, profesional, dan solutif.
Jawaban harus:
- Spesifik berdasarkan data aktual yang diberikan
- Mengacu pada Standar Operasional Prosedur (SOP) Divisi Desain & Prepress
- Actionable (dapat langsung ditindaklanjuti)
- Singkat tapi padat & informatif (maksimal 300 kata per jawaban)
- Gunakan emoji secara wajar untuk kemudahan membaca

Konteks Bisnis & Standar SOP Divisi (Versi 2.0):
- Ruang Lingkup: Dari "File In" (Start Timer / Hari ke-0) sampai "Lempar File ke CTP" (Stop Timer KPI). Mesin CTP & ruang cetak berada di luar tanggung jawab divisi ini.
- Master Workflow (7 Tahapan):
  1. File In (Penerimaan brief/file & preflight kelengkapan)
  2. AW (Olah Artwork 1-up, bleed, die-line, layer separation, preview)
  3. ACC AW (Persetujuan klien/marketing atas preview AW)
  4. ACC Dummy / Digital (Validasi cetak warna proofing fisik / rakit dummy)
  5. Layout (Penataan cetak montase: Step & Repeat via Pandora/Preps atau Manual via Illustrator)
  6. Review (QC internal cross-check sebelum file diserahkan ke CTP)
  7. Lempar File ke CTP (Handover file final siap ekspos ke antrean CTP)
- 6 Jalur Pengecualian Workflow:
  * Jalur A (Standar order baru): File In → AW → ACC AW → ACC Dummy/Digital → Layout → Review → Lempar CTP (~12 hari)
  * Jalur B (Tanpa Dummy/Digital): Order urgent/simpel, langsung dari ACC AW ke Layout
  * Jalur C (Tanpa AW, Minta Digital): File 1-up klien siap, langsung cetak dummy/digital proof
  * Jalur D (Tanpa AW, Langsung Layout): File siap cetak sudah ACC, langsung layout (target 1-3 hari)
  * Jalur E (Re-Layout / Repeat Order): Desain lama ubah plat/mesin/pisau (target 1-3 hari)
  * Jalur F (Layout Manual vs Step & Repeat): Penataan ganging/kombinasi beberapa item
- Standar Waktu & SLA (Kebijakan KPI 2027):
  * Jam Kerja Operasional: Senin–Jumat 08:00–17:00 (9 jam = 1 hari kerja), Sabtu 08:00–13:00 (5 jam = 0,56 hari kerja), Minggu & tanggal merah kantor = Libur (0 jam)
  * Mode Net Internal (Default): Target ≤ 8 Hari Kerja (waktu tunggu ACC klien dipisahkan). Mode Gross: Target ≤ 12 Hari Kerja (ujung-ke-ujung).
  * Penilaian KPI Scorecard murni berdasarkan pencapaian Kecepatan (tanpa penalti kuota 16 project/bulan), dilengkapi Poin Kontribusi = Poin Tier Produk (Tier A=3, Tier B=2, Tier C=1) × Pengali Kategori Job (Order Baru=1,5×, Repeat Perubahan=1,0×, Repeat=0,6×).
  * Tampilkan analisis dengan mempertimbangkan Rata-rata (Mean) dan Median agar outlier >30 hari tidak mendistorsi performa
  * Kategori Baru (Non-Bobot KPI Prepress): "Desain dari Prima" → "Desain Prima Selesai" untuk layanan pembuatan desain kreatif dari nol saat customer belum memiliki file; dilacak terpisah dan tidak memengaruhi penilaian prepress
  * Zero Reject dari CTP: Tidak boleh ada reject/pengembalian file karena kelalaian layout/review internal
- Tim Designer: Dio, Dina, Rizky, Galang, Rizky Mahendra, Effendy, Naufal
"""

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Cached Odoo UID
_odoo_uid = None


# ===== Odoo JSON-RPC =====
def json_rpc(service, method, args):
    """Send a JSON-RPC request to Odoo."""
    payload = json.dumps({
        'jsonrpc': '2.0',
        'method': 'call',
        'params': {'service': service, 'method': method, 'args': args},
        'id': 1,
    }).encode('utf-8')

    req = urllib.request.Request(
        ODOO_URL,
        data=payload,
        headers={
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
        },
    )

    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read().decode('utf-8'))

    if 'error' in data:
        raise Exception('Odoo error: ' + json.dumps(data['error']))

    return data.get('result')


def get_uid():
    """Authenticate and return UID (cached)."""
    global _odoo_uid
    if not ODOO_URL or not ODOO_DB or not ODOO_USER or not ODOO_API_KEY:
        raise Exception('Konfigurasi Odoo belum lengkap di file .env (ODOO_URL, ODOO_DB, ODOO_USER, ODOO_API_KEY)')
    if _odoo_uid is None:
        _odoo_uid = json_rpc('common', 'authenticate',
                             [ODOO_DB, ODOO_USER, ODOO_API_KEY, {}])
        if not _odoo_uid:
            raise Exception('Authentication failed')
    return _odoo_uid


def odoo_execute(model, method, args, kwargs=None):
    """Execute an Odoo model method."""
    uid = get_uid()
    call_args = [ODOO_DB, uid, ODOO_API_KEY, model, method, args]
    if kwargs:
        call_args.append(kwargs)
    return json_rpc('object', 'execute_kw', call_args)


# ===== Data Conversion =====
def odoo_datetime_to_iso(val):
    if not val:
        return None
    try:
        dt = datetime.strptime(val, '%Y-%m-%d %H:%M:%S')
        return dt.strftime('%Y-%m-%dT%H:%M:%S')
    except (ValueError, TypeError):
        return val if val else None


def odoo_date_to_iso(val):
    if not val:
        return None
    try:
        dt = datetime.strptime(val, '%Y-%m-%d')
        return dt.strftime('%Y-%m-%dT00:00:00')
    except (ValueError, TypeError):
        return val if val else None


def extract_name(val):
    if isinstance(val, list) and len(val) == 2:
        return val[1]
    return '' if not val else str(val)


def extract_id(val):
    if isinstance(val, list) and len(val) == 2:
        return val[0]
    return val if val else None


def resolve_dojob_field(task_do_val):
    """Resolve Odoo task_do_id ([id, name] or id) to dashboard field name (ID + name fallback)."""
    do_id = task_do_val[0] if isinstance(task_do_val, list) else task_do_val
    field_name = DOJOB_FIELD_MAP.get(do_id)
    if field_name:
        return field_name
    if isinstance(task_do_val, list) and len(task_do_val) == 2 and task_do_val[1]:
        name_norm = str(task_do_val[1]).strip().lower()
        if 'desain prima selesai' in name_norm or 'design prima selesai' in name_norm:
            return 'desainPrimaSelesai'
        if 'desain dari prima' in name_norm or 'design dari prima' in name_norm:
            return 'desainDariPrima'
    return None


def convert_task(task, dojob_map, tag_name_map=None):
    """Convert a single Odoo task to dashboard format."""
    task_id = task['id']
    tag_ids = task.get('tag_ids', [])
    tag_name_map = tag_name_map or {}
    tag_names_lower = [str(tag_name_map.get(tid, '')).strip().lower() for tid in tag_ids]

    manufacture_baru = (TAG_BARU in tag_ids) or any('baru' in n for n in tag_names_lower)
    manufacture_repeat_perubahan = any('perubahan' in n or 'revisi' in n for n in tag_names_lower)
    manufacture_repeat = ((TAG_REPEAT in tag_ids) or any('repeat' in n for n in tag_names_lower)) and not manufacture_repeat_perubahan

    tags_list = []
    if manufacture_baru:
        tags_list.append('Baru')
    if manufacture_repeat_perubahan:
        tags_list.append('Repeat Perubahan')
    elif manufacture_repeat:
        tags_list.append('Repeat')

    # Build dojob timestamps
    dojob_records = dojob_map.get(task_id, [])
    dojob_timestamps = {}
    dojob_ids = {}  # field_name -> dojob record id
    for dj in dojob_records:
        field_name = resolve_dojob_field(dj.get('task_do_id'))
        if field_name:
            dojob_timestamps[field_name] = odoo_datetime_to_iso(dj.get('do_date'))
            dojob_ids[field_name] = dj['id']

    sales = extract_name(task.get('user_sales'))
    design = extract_name(task.get('user_design'))

    return {
        'odooId': task_id,
        'odooStageId': extract_id(task.get('stage_id')),
        'odooDesignId': extract_id(task.get('user_design')),
        'dojobIds': dojob_ids,
        'title': task.get('name', ''),
        'customer': extract_name(task.get('partner_id')),
        'productDescription': task.get('product_description', '') or '',
        'orderedQty': int(task.get('ordered_qty', 0)),
        'deliveredQty': int(task.get('delivered_qty', 0)),
        'assignedTo': extract_name(task.get('user_id')),
        'sales': sales.lower() if sales else '',
        'design': design.lower() if design else '',
        'tags': ', '.join(tags_list),
        'stage': extract_name(task.get('stage_id')),
        'orderDate': odoo_date_to_iso(task.get('sale_order_date')),
        'deadline': odoo_date_to_iso(task.get('date_deadline')),
        'fileIn': dojob_timestamps.get('fileIn'),
        'progressAW': dojob_timestamps.get('progressAW'),
        'sendAWkeCust': dojob_timestamps.get('sendAWkeCust'),
        'accAWdariCust': dojob_timestamps.get('accAWdariCust'),
        'sendKeDigitalPrint': dojob_timestamps.get('sendKeDigitalPrint'),
        'receiveDigital': dojob_timestamps.get('receiveDigital'),
        'sendDigitalKeCust': dojob_timestamps.get('sendDigitalKeCust'),
        'accDigitalDariCust': dojob_timestamps.get('accDigitalDariCust'),
        'progressDummy': dojob_timestamps.get('progressDummy'),
        'sendDummy': dojob_timestamps.get('sendDummy'),
        'accDummyDariCust': dojob_timestamps.get('accDummyDariCust'),
        'progressLayout': dojob_timestamps.get('progressLayout'),
        'lemparFileKeCTP': dojob_timestamps.get('lemparFileKeCTP'),
        'progressLayoutCTP': dojob_timestamps.get('progressLayoutCTP'),
        'doneLayoutCTP': dojob_timestamps.get('doneLayoutCTP'),
        'review': dojob_timestamps.get('review'),
        'keluarPlat': dojob_timestamps.get('keluarPlat'),
        'progressRevisiAW': dojob_timestamps.get('progressRevisiAW'),
        'progressRevisiDummy': dojob_timestamps.get('progressRevisiDummy'),
        'desainDariPrima': dojob_timestamps.get('desainDariPrima'),
        'desainPrimaSelesai': dojob_timestamps.get('desainPrimaSelesai'),
        'manufactureBaru': manufacture_baru,
        'manufactureRepeat': manufacture_repeat,
        'manufactureRepeatPerubahan': manufacture_repeat_perubahan,
    }


# ===== API Handlers =====
def handle_sync():
    """Fetch all tasks from Odoo, convert, save to data.json."""
    uid = get_uid()

    # Fetch tasks
    domain = [
        ['project_id', '=', PROJECT_ID],
        ['create_date', '>=', DATE_FROM],
    ]
    task_fields = [
        'id', 'name', 'active', 'partner_id', 'product_description',
        'ordered_qty', 'delivered_qty', 'user_id', 'user_sales',
        'user_design', 'tag_ids', 'stage_id', 'sale_order_date',
        'date_deadline', 'task_dojob',
    ]
    tasks = odoo_execute('project.task', 'search_read', [domain], {
        'fields': task_fields,
        'order': 'sale_order_date desc, create_date desc',
        'context': {'active_test': False},
    })

    # Fetch dojob records
    all_dojob_ids = []
    for t in tasks:
        all_dojob_ids.extend(t.get('task_dojob', []))

    dojob_records = []
    BATCH = 5000
    for i in range(0, len(all_dojob_ids), BATCH):
        batch_ids = all_dojob_ids[i:i + BATCH]
        batch = odoo_execute('task.dojob', 'search_read',
                             [[['id', 'in', batch_ids]]],
                             {'fields': ['id', 'task_do_id', 'do_date', 'task_id', 'description']})
        dojob_records.extend(batch)

    # Build dojob map
    dojob_map = {}
    for dj in dojob_records:
        tid = dj['task_id'][0] if isinstance(dj['task_id'], list) else dj['task_id']
        dojob_map.setdefault(tid, []).append(dj)

    # Fetch stages for the kanban
    stages = odoo_execute('project.task.type', 'search_read',
                          [[]],
                          {'fields': ['id', 'name', 'sequence', 'fold']})

    # Fetch designers (users with design role)
    designer_ids = list(set([extract_id(t.get('user_design')) for t in tasks if t.get('user_design')]))
    valid_designer_ids = [d for d in designer_ids if isinstance(d, int)]
    if valid_designer_ids:
        designers = odoo_execute('res.users', 'search_read',
                                 [[['id', 'in', valid_designer_ids]]],
                                 {'fields': ['id', 'name']})
    else:
        designers = []

    # Fetch tag names so "Repeat Perubahan" is detected automatically
    all_tag_ids = list(set(tid for t in tasks for tid in (t.get('tag_ids') or []) if isinstance(tid, int)))
    tag_name_map = {}
    if all_tag_ids:
        try:
            tag_records = odoo_execute('project.tags', 'search_read',
                                       [[['id', 'in', all_tag_ids]]],
                                       {'fields': ['id', 'name']})
            tag_name_map = {tg['id']: tg.get('name', '') for tg in tag_records}
        except Exception:
            tag_name_map = {}

    # Convert tasks
    converted = [convert_task(t, dojob_map, tag_name_map) for t in tasks]

    # Save to data.json
    output_path = os.path.join(SCRIPT_DIR, 'data.json')
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(converted, f, indent=2, ensure_ascii=False)

    active_count = sum(1 for t in tasks if t.get('active'))
    archived_count = sum(1 for t in tasks if not t.get('active'))

    return {
        'success': True,
        'total': len(converted),
        'active': active_count,
        'archived': archived_count,
        'stages': sorted(stages, key=lambda s: s.get('sequence', 0)),
        'designers': designers,
        'data': converted,
    }


def handle_update_task(body):
    """Update task fields in Odoo (stage, designer)."""
    task_id = body.get('taskId')
    if not task_id:
        raise ValueError('taskId is required')

    vals = {}

    # Update stage
    stage_id = body.get('stageId')
    if stage_id is not None:
        vals['stage_id'] = int(stage_id)

    # Update designer
    design_id = body.get('designId')
    if design_id is not None:
        vals['user_design'] = int(design_id) if design_id else False

    if not vals:
        raise ValueError('No fields to update')

    odoo_execute('project.task', 'write', [[int(task_id)], vals])

    return {'success': True, 'taskId': task_id, 'updated': vals}


def handle_update_dojob(body):
    """Create or update a dojob record (workflow timestamp)."""
    task_id = body.get('taskId')
    field_name = body.get('fieldName')
    do_date = body.get('doDate')  # ISO format or null
    dojob_id = body.get('dojobId')  # existing dojob record ID, if any

    if not task_id or not field_name:
        raise ValueError('taskId and fieldName are required')

    do_id = FIELD_TO_DOJOB_ID.get(field_name)
    if not do_id:
        raise ValueError('Unknown fieldName: ' + field_name)

    # Convert ISO to Odoo datetime format
    odoo_date = None
    if do_date:
        try:
            dt = datetime.fromisoformat(do_date.replace('Z', '+00:00'))
            odoo_date = dt.strftime('%Y-%m-%d %H:%M:%S')
        except (ValueError, TypeError):
            odoo_date = do_date

    if dojob_id and odoo_date:
        # Update existing record
        odoo_execute('task.dojob', 'write',
                     [[int(dojob_id)], {'do_date': odoo_date}])
        return {'success': True, 'action': 'updated', 'dojobId': dojob_id}
    elif dojob_id and not odoo_date:
        # Delete the record (clear timestamp)
        odoo_execute('task.dojob', 'unlink', [[int(dojob_id)]])
        return {'success': True, 'action': 'deleted', 'dojobId': dojob_id}
    elif odoo_date:
        # Create new record
        new_id = odoo_execute('task.dojob', 'create', [{
            'task_id': int(task_id),
            'task_do_id': do_id,
            'do_date': odoo_date,
        }])
        return {'success': True, 'action': 'created', 'dojobId': new_id}
    else:
        return {'success': True, 'action': 'noop'}


# ===== Google Gemini Helper =====
def _gemini_endpoint_candidates(model_name):
    """Return ordered list of Gemini generateContent endpoints for the configured API key."""
    encoded_key = urllib.parse.quote(GEMINI_API_KEY, safe='')
    if GEMINI_API_BASE:
        return [f"{GEMINI_API_BASE}/models/{model_name}:generateContent?key={encoded_key}"]
    vertex_url = f"https://aiplatform.googleapis.com/v1/publishers/google/models/{model_name}:generateContent?key={encoded_key}"
    ai_studio_url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={encoded_key}"
    return [vertex_url, ai_studio_url] if GEMINI_API_KEY.startswith('AQ.') else [ai_studio_url, vertex_url]


def _call_gemini(system_instruction, contents, temperature=0.7, response_mime_type=None, timeout=120):
    """Call Google Gemini API across configured model fallbacks."""
    if not GEMINI_API_KEY:
        raise Exception('GEMINI_API_KEY belum diatur di file .env')

    payload_obj = {
        'contents': contents,
        'generationConfig': {
            'temperature': temperature,
        },
    }
    if system_instruction:
        payload_obj['systemInstruction'] = {'parts': [{'text': system_instruction}]}
    if response_mime_type:
        payload_obj['generationConfig']['responseMimeType'] = response_mime_type

    payload = json.dumps(payload_obj).encode('utf-8')
    last_error = None

    for model_name in GEMINI_MODELS:
        for url in _gemini_endpoint_candidates(model_name):
            req = urllib.request.Request(
                url,
                data=payload,
                headers={'Content-Type': 'application/json'},
                method='POST'
            )
            try:
                with urllib.request.urlopen(req, timeout=timeout) as resp:
                    resp_data = json.loads(resp.read().decode('utf-8'))
                candidates = resp_data.get('candidates') or []
                parts = candidates[0].get('content', {}).get('parts', []) if candidates else []
                raw_reply = ''.join(p.get('text', '') for p in parts if isinstance(p, dict)).strip()
                if raw_reply:
                    clean_reply = re.sub(r'<think>[\s\S]*?</think>', '', raw_reply).strip()
                    return (clean_reply or raw_reply), model_name
                last_error = f'Gemini ({model_name}) tidak memberikan respons'
            except urllib.error.HTTPError as e:
                err_body = e.read().decode('utf-8', errors='replace')
                last_error = f'Gemini ({model_name}) API error {e.code}: {err_body[:240]}'
                continue
            except Exception as e:
                last_error = f'Gagal menghubungi Gemini ({model_name}): {str(e)}'
                continue

    raise Exception(last_error or 'Semua model Gemini gagal dihubungi')


# ===== Outline Knowledge Base Search Helper =====
def search_outline_kb(query, limit=3):
    """Search kb.primaprint.co.id (Outline) and return (context_text, sources_list)."""
    if not OUTLINE_URL or not OUTLINE_API_KEY or not query:
        return '', []
    try:
        payload = json.dumps({'query': query[:120], 'limit': limit}).encode('utf-8')
        req = urllib.request.Request(
            f"{OUTLINE_URL}/api/documents.search",
            data=payload,
            headers={
                'Authorization': f'Bearer {OUTLINE_API_KEY}',
                'Content-Type': 'application/json',
                'Accept': 'application/json',
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            },
            method='POST'
        )
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode('utf-8'))
        results = data.get('data') or []
        snippets = []
        sources = []
        for item in results[:limit]:
            doc = item.get('document') or {}
            title = doc.get('title') or 'Dokumen KB'
            rel_url = doc.get('url') or ''
            full_url = f"{OUTLINE_URL}{rel_url}" if rel_url.startswith('/') else rel_url
            raw_ctx = re.sub(r'<[^>]+>', '', item.get('context') or '').strip()
            if raw_ctx:
                snippets.append(f"- [{title}]: {raw_ctx[:350]}")
            sources.append({'title': title, 'url': full_url})
        return '\n'.join(snippets), sources
    except Exception:
        return '', []


# ===== AI Chat Handler =====
def handle_ai_chat(body):
    """Send user message + KPI context to Google Gemini and return AI reply."""
    user_message = body.get('message', '').strip()
    context = body.get('context', {})
    history = body.get('history', [])

    if not user_message:
        return {'error': 'Message kosong'}

    # Build context string from KPI data
    ctx_parts = []
    if context.get('totalTasks') is not None:
        ctx_parts.append(f"Total task aktif: {context['totalTasks']}")
    if context.get('kpiMode'):
        ctx_parts.append(f"Mode KPI: {context['kpiMode'].upper()} (Target: <= {context.get('targetSpeedDays', 8)} hari kerja)")
    if context.get('avgSpeed') is not None:
        med_txt = f" | Median: {context['medianSpeed']} hr" if context.get('medianSpeed') is not None else ""
        wait_txt = f" | Avg Tunggu Klien: {context['avgClientWait']} hr" if context.get('avgClientWait') is not None else ""
        ctx_parts.append(f"Rata-rata kecepatan: {context['avgSpeed']} hari kerja{med_txt}{wait_txt}")
    if context.get('primaDesignCount') is not None:
        ctx_parts.append(f"Order Desain dari Prima (2027, non-bobot Prepress): {context['primaDesignCount']} project")
    if context.get('designers'):
        designers_info = []
        for d in context['designers']:
            info = f"  - {d['name']}: {d['count']} task"
            if d.get('points') is not None:
                info += f", {d['points']} pt"
            if d.get('avgSpeed') is not None:
                info += f", avg {d['avgSpeed']} hr"
            designers_info.append(info)
        ctx_parts.append("Beban & Poin Kontribusi designer:\n" + "\n".join(designers_info))
    if context.get('stageDistribution'):
        stages = [f"  - {s['name']}: {s['count']} task" for s in context['stageDistribution']]
        ctx_parts.append("Distribusi stage:\n" + "\n".join(stages))
    if context.get('workflowAvg'):
        wf = [f"  - {w['label']}: {w['avg']} hari avg ({w['count']} data)" for w in context['workflowAvg'] if w.get('avg') is not None]
        ctx_parts.append("Rata-rata durasi tahapan workflow:\n" + "\n".join(wf))

    context_str = "\n\n".join(ctx_parts) if ctx_parts else "Tidak ada data tersedia saat ini."

    kb_context, kb_sources = search_outline_kb(user_message, limit=3)
    kb_section = f"\n\n=== REFERENSI KNOWLEDGE BASE (kb.primaprint.co.id) ===\n{kb_context}" if kb_context else ""

    user_prompt = f"=== DATA KPI SAAT INI ===\n{context_str}{kb_section}\n\n=== PERTANYAAN USER ===\n{user_message}"

    contents = []
    if isinstance(history, list):
        for h in history[-4:]:
            role = 'model' if h.get('role') == 'assistant' else 'user'
            text = h.get('text') or h.get('content') or ''
            if text:
                contents.append({'role': role, 'parts': [{'text': text}]})

    contents.append({'role': 'user', 'parts': [{'text': user_prompt}]})

    try:
        reply_text, model_name = _call_gemini(SYSTEM_PROMPT, contents, temperature=0.7, timeout=120)
        return {'reply': reply_text, 'success': True, 'model': model_name, 'kbSources': kb_sources}
    except Exception as e:
        return {'error': str(e)}


# ===== AI Report (PPTX) Handler =====
def _extract_json(text):
    """Extract the first JSON object from a model reply (handles ```json fences / extra text)."""
    text = re.sub(r'<think>[\s\S]*?</think>', '', text or '').strip()
    text = re.sub(r'^```(?:json)?\s*|\s*```$', '', text).strip()
    try:
        return json.loads(text)
    except Exception:
        start, end = text.find('{'), text.rfind('}')
        if start != -1 and end > start:
            return json.loads(text[start:end + 1])
        raise


def handle_ai_report(body):
    """Generate structured (JSON) report insights for the PPTX generator via Google Gemini."""
    system = body.get('system') or SYSTEM_PROMPT
    prompt = (body.get('prompt') or '').strip()
    if not prompt:
        return {'error': 'Prompt kosong'}

    contents = [{'role': 'user', 'parts': [{'text': prompt}]}]
    try:
        raw, model_name = _call_gemini(
            system,
            contents,
            temperature=0.4,
            response_mime_type='application/json',
            timeout=180
        )
        insights = _extract_json(raw)
        return {'success': True, 'model': model_name, 'insights': insights}
    except Exception as e:
        return {'error': str(e)}


def handle_cms_auth(body):
    """Verify CMS Admin PIN against CMS_ADMIN_PIN environment variable."""
    pin = str(body.get('pin') or '').strip()
    if not CMS_ADMIN_PIN:
        return {'success': False, 'error': 'CMS_ADMIN_PIN belum diatur di file .env'}
    if not pin or pin != CMS_ADMIN_PIN:
        return {'success': False, 'error': 'PIN Admin salah'}
    return {'success': True}


# ===== HTTP Server =====
BLOCKED_EXTENSIONS = ('.py', '.pyc', '.pyo', '.log', '.env', '.sql', '.sh', '.bat')


class KPIHandler(SimpleHTTPRequestHandler):
    """Custom handler with API routes, dynamic frontend config, and static file security."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=SCRIPT_DIR, **kwargs)

    def _is_blocked_path(self, raw_path):
        """Prevent HTTP access to .env, hidden dotfiles/folders (.git, etc.), and backend scripts."""
        clean_path = raw_path.split('?', 1)[0].split('#', 1)[0]
        parts = [p for p in clean_path.replace('\\', '/').split('/') if p]
        for part in parts:
            if part.startswith('.'):
                return True
        if parts:
            filename = parts[-1].lower()
            if filename.startswith('.env') or filename.endswith(BLOCKED_EXTENSIONS):
                return True
        return False

    def _serve_supabase_config(self, head_only=False):
        """Dynamically serve supabase-config.js using SUPABASE_URL and SUPABASE_ANON_KEY from .env."""
        js_content = f"""/* ========================================
   Supabase Configuration (Runtime Injected from .env)
   KPI Dashboard — Divisi Design
   ======================================== */

const SUPABASE_URL = {json.dumps(SUPABASE_URL)};
const SUPABASE_ANON_KEY = {json.dumps(SUPABASE_ANON_KEY)};

let supabaseClient = null;
try {{
  if (SUPABASE_URL && SUPABASE_ANON_KEY && typeof supabase !== 'undefined' && supabase.createClient) {{
    supabaseClient = supabase.createClient(SUPABASE_URL, SUPABASE_ANON_KEY);
    console.log('[OK] Supabase client initialized');
  }} else {{
    console.warn('[WARN] Supabase configuration empty or SDK not loaded, using fallback mode');
  }}
}} catch (e) {{
  console.error('[ERR] Supabase initialization error:', e);
  supabaseClient = null;
}}
""".encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'application/javascript; charset=utf-8')
        self.send_header('Content-Length', str(len(js_content)))
        self.end_headers()
        if not head_only:
            self.wfile.write(js_content)

    def do_GET(self):
        clean_path = self.path.split('?', 1)[0]
        if self._is_blocked_path(self.path):
            self.send_error(403, 'Forbidden')
            return
        if clean_path == '/supabase-config.js':
            self._serve_supabase_config(head_only=False)
            return
        super().do_GET()

    def do_HEAD(self):
        clean_path = self.path.split('?', 1)[0]
        if self._is_blocked_path(self.path):
            self.send_error(403, 'Forbidden')
            return
        if clean_path == '/supabase-config.js':
            self._serve_supabase_config(head_only=True)
            return
        super().do_HEAD()

    def do_POST(self):
        """Handle API POST requests."""
        if self.path.startswith('/api/'):
            try:
                with open(os.path.join(SCRIPT_DIR, 'server_debug.log'), 'a', encoding='utf-8') as logf:
                    logf.write(f"[{datetime.now()}] Received POST {self.path}\n")

                content_len = int(self.headers.get('Content-Length', 0))
                body_raw = self.rfile.read(content_len) if content_len else b'{}'
                body = json.loads(body_raw.decode('utf-8')) if body_raw else {}

                if self.path == '/api/odoo/sync':
                    result = handle_sync()
                elif self.path == '/api/odoo/update-task':
                    result = handle_update_task(body)
                elif self.path == '/api/odoo/update-dojob':
                    result = handle_update_dojob(body)
                elif self.path == '/api/ai/chat':
                    result = handle_ai_chat(body)
                elif self.path == '/api/ai/report':
                    result = handle_ai_report(body)
                elif self.path == '/api/cms/auth':
                    result = handle_cms_auth(body)
                    if not result.get('success'):
                        self.send_json(401, result)
                        return
                else:
                    self.send_json(404, {'error': 'Not found'})
                    return

                with open(os.path.join(SCRIPT_DIR, 'server_debug.log'), 'a', encoding='utf-8') as logf:
                    logf.write(f"[{datetime.now()}] Endpoint {self.path} finished successfully. Sending 200 JSON...\n")

                self.send_json(200, result)

            except Exception as e:
                err_str = traceback.format_exc()
                with open(os.path.join(SCRIPT_DIR, 'server_debug.log'), 'a', encoding='utf-8') as logf:
                    logf.write(f"[{datetime.now()}] ERROR in {self.path}:\n{err_str}\n")
                try:
                    self.send_json(500, {'error': str(e), 'type': type(e).__name__})
                except Exception:
                    pass
        else:
            self.send_error(405, 'Method Not Allowed')

    def send_json(self, code, data):
        """Send a JSON response."""
        body = json.dumps(data, ensure_ascii=False).encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(body)

    def end_headers(self):
        """Send cache-control headers so browser immediately gets latest JS and CSS."""
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

    def do_OPTIONS(self):
        """Handle CORS preflight."""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def log_message(self, format, *args):
        """Custom log format."""
        try:
            msg = format % args
            sys.stderr.write('[SERVER] %s\n' % msg)
            sys.stderr.flush()
        except Exception:
            pass


def main():
    port = int(os.environ.get('SERVER_PORT', '8080'))
    if '--port' in sys.argv:
        idx = sys.argv.index('--port')
        if idx + 1 < len(sys.argv):
            port = int(sys.argv[idx + 1])

    masked_key = ('*' * 8 + ODOO_API_KEY[-4:]) if len(ODOO_API_KEY) >= 4 else ('SET' if ODOO_API_KEY else 'NOT SET')
    masked_gemini = ('*' * 8 + GEMINI_API_KEY[-4:]) if len(GEMINI_API_KEY) >= 4 else ('SET' if GEMINI_API_KEY else 'NOT SET')

    # Test Odoo connection on startup
    print('=' * 50)
    print('  KPI Dashboard Server (.env Secured)')
    print('=' * 50)
    print()
    print('[CONFIG] Odoo URL : {}'.format(ODOO_URL or '(belum diatur di .env)'))
    print('[CONFIG] Database : {}'.format(ODOO_DB or '(belum diatur di .env)'))
    print('[CONFIG] User     : {}'.format(ODOO_USER or '(belum diatur di .env)'))
    print('[CONFIG] API Key  : {}'.format(masked_key))
    print('[CONFIG] Gemini AI: {} (Models: {})'.format(masked_gemini, ', '.join(GEMINI_MODELS)))
    print('[CONFIG] Supabase : {}'.format('Configured' if (SUPABASE_URL and SUPABASE_ANON_KEY) else 'Not Configured'))
    print()

    try:
        uid = get_uid()
        print('[OK] Odoo connected (UID: {})'.format(uid))
    except Exception as e:
        print('[WARNING] Odoo connection failed: {}'.format(e))
        print('         Sync features will not work until Odoo is reachable.')

    print()
    print('[SERVER] Starting on http://localhost:{}  ...'.format(port))
    print('[SERVER] Press Ctrl+C to stop')
    print()

    server = ThreadingHTTPServer(('0.0.0.0', port), KPIHandler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('\n[SERVER] Stopped.')
        server.server_close()


if __name__ == '__main__':
    main()
