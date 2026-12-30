// Shared Google Gemini AI Helper for Netlify Functions

export const SYSTEM_PROMPT = `Kamu adalah AI Assistant KPI untuk Divisi Design & Layout Prepress (Pra-CTP) di sebuah perusahaan percetakan.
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
  * Jalur A (Standar order baru): File In -> AW -> ACC AW -> ACC Dummy/Digital -> Layout -> Review -> Lempar CTP (~12 hari)
  * Jalur B (Tanpa Dummy/Digital): Order urgent/simpel, langsung dari ACC AW ke Layout
  * Jalur C (Tanpa AW, Minta Digital): File 1-up klien siap, langsung cetak dummy/digital proof
  * Jalur D (Tanpa AW, Langsung Layout): File siap cetak sudah ACC, langsung layout (target 1-3 hari)
  * Jalur E (Re-Layout / Repeat Order): Desain lama ubah plat/mesin/pisau (target 1-3 hari)
  * Jalur F (Layout Manual vs Step & Repeat): Penataan ganging/kombinasi beberapa item
- Standar Waktu & SLA (Kebijakan KPI 2027):
  * Jam Kerja Operasional: Senin–Jumat 08:00–17:00 (9 jam = 1 hari kerja), Sabtu 08:00–13:00 (5 jam = 0,56 hari kerja), Minggu & tanggal merah kantor = Libur (0 jam)
  * Mode Net Internal (Default): Target <= 8 Hari Kerja (waktu tunggu ACC klien dipisahkan). Mode Gross: Target <= 12 Hari Kerja (ujung-ke-ujung).
  * Penilaian KPI Scorecard murni berdasarkan pencapaian Kecepatan (tanpa penalti kuota 16 project/bulan), dilengkapi Poin Kontribusi = Poin Tier Produk (Tier A=3, Tier B=2, Tier C=1) x Pengali Kategori Job (Order Baru=1,5x, Repeat Perubahan=1,0x, Repeat=0,6x).
  * Analisis mempertimbangkan Rata-rata (Mean) dan Median agar outlier >30 hari tidak mendistorsi performa
  * Kategori Baru (Non-Bobot KPI Prepress): "Desain dari Prima" -> "Desain Prima Selesai" untuk layanan pembuatan desain kreatif dari nol saat customer belum memiliki file; dilacak terpisah dan tidak memengaruhi penilaian prepress
  * Zero Reject dari CTP: Tidak boleh ada reject/pengembalian file karena kelalaian layout/review internal
- Tim Designer: Dio, Dina, Rizky, Galang, Rizky Mahendra, Effendy, Naufal`;

const DEFAULT_GEMINI_MODELS = ['gemini-3.8-flash', 'gemini-3.5-flash', 'gemini-3.5-flash-lite'];
const RETIRED_GEMINI_MODELS = new Set(['gemini-2.0-flash', 'gemini-2.0-flash-lite', 'gemini-1.5-flash', 'gemini-1.5-pro']);

export function getGeminiConfig() {
  const apiKey = (process.env.GEMINI_API_KEY || '').trim();
  const modelsEnv = process.env.GEMINI_MODELS || DEFAULT_GEMINI_MODELS.join(',');
  const configured = modelsEnv
    .split(',')
    .map(m => m.trim())
    .filter(m => m && !RETIRED_GEMINI_MODELS.has(m));
  const models = [...new Set([...DEFAULT_GEMINI_MODELS, ...configured])];
  if (!apiKey) {
    throw new Error('GEMINI_API_KEY belum diatur di Environment Variables');
  }
  return { apiKey, models };
}

function getEndpointCandidates(apiKey, model) {
  const customBase = (process.env.GEMINI_API_BASE || '').trim().replace(/\/+$/, '');
  if (customBase) {
    return [`${customBase}/models/${model}:generateContent?key=${encodeURIComponent(apiKey)}`];
  }
  const vertexUrl = `https://aiplatform.googleapis.com/v1/publishers/google/models/${model}:generateContent?key=${encodeURIComponent(apiKey)}`;
  const aiStudioUrl = `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent?key=${encodeURIComponent(apiKey)}`;
  // Keys starting with "AQ." are typically Vertex AI Express Mode / modern Google Auth Keys
  return apiKey.startsWith('AQ.') ? [vertexUrl, aiStudioUrl] : [aiStudioUrl, vertexUrl];
}

export async function callGemini({ systemInstruction, contents, temperature = 0.7, responseMimeType = null }) {
  const { apiKey, models } = getGeminiConfig();
  let lastError = null;

  const payload = {
    contents,
    generationConfig: {
      temperature,
    },
  };
  if (systemInstruction) {
    payload.systemInstruction = { parts: [{ text: systemInstruction }] };
  }
  if (responseMimeType) {
    payload.generationConfig.responseMimeType = responseMimeType;
  }

  for (const model of models) {
    const endpoints = getEndpointCandidates(apiKey, model);
    for (const url of endpoints) {
      try {
        const resp = await fetch(url, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload),
        });

        if (!resp.ok) {
          const errText = await resp.text().catch(() => '');
          lastError = `Gemini (${model}) HTTP ${resp.status}: ${errText.slice(0, 220)}`;
          continue;
        }

        const data = await resp.json();
        const parts = data?.candidates?.[0]?.content?.parts || [];
        const text = parts.map(p => p.text || '').join('').trim();
        if (text) {
          const clean = text.replace(/<think>[\s\S]*?<\/think>/gi, '').trim();
          return { text: clean || text, model };
        }
        lastError = `Gemini (${model}) tidak memberikan teks respons`;
      } catch (err) {
        lastError = `Gagal menghubungi Gemini (${model}): ${err.message}`;
      }
    }
  }

  throw new Error(lastError || 'Semua model Gemini gagal dihubungi');
}

export async function searchOutlineKb(query, limit = 3) {
  const baseUrl = (process.env.OUTLINE_URL || 'https://kb.primaprint.co.id').trim().replace(/\/+$/, '');
  const apiKey = (process.env.OUTLINE_API_KEY || '').trim();
  if (!baseUrl || !apiKey || !query) return { contextText: '', sources: [] };

  try {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 7000);
    const resp = await fetch(`${baseUrl}/api/documents.search`, {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${apiKey}`,
        'Content-Type': 'application/json',
        Accept: 'application/json',
      },
      body: JSON.stringify({ query: query.slice(0, 120), limit }),
      signal: controller.signal,
    });
    clearTimeout(timer);
    if (!resp.ok) return { contextText: '', sources: [] };

    const json = await resp.json();
    const results = json?.data || [];
    const snippets = [];
    const sources = [];
    for (const item of results.slice(0, limit)) {
      const doc = item.document || {};
      const title = doc.title || 'Dokumen KB';
      const relUrl = doc.url || '';
      const fullUrl = relUrl.startsWith('/') ? `${baseUrl}${relUrl}` : relUrl;
      const cleanCtx = String(item.context || '').replace(/<[^>]+>/g, '').trim();
      if (cleanCtx) snippets.push(`- [${title}]: ${cleanCtx.slice(0, 350)}`);
      sources.push({ title, url: fullUrl });
    }
    return { contextText: snippets.join('\n'), sources };
  } catch {
    return { contextText: '', sources: [] };
  }
}

export function extractJsonObject(text) {
  const cleaned = (text || '')
    .replace(/<think>[\s\S]*?<\/think>/gi, '')
    .replace(/^```(?:json)?\s*|\s*```$/gi, '')
    .trim();
  try {
    return JSON.parse(cleaned);
  } catch {
    const start = cleaned.indexOf('{');
    const end = cleaned.lastIndexOf('}');
    if (start !== -1 && end > start) {
      return JSON.parse(cleaned.slice(start, end + 1));
    }
    throw new Error('Respons Gemini bukan format JSON yang valid');
  }
}
