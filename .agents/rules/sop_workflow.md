# KPI Design & SOP Workflow Knowledge Base
## Divisi Desain & Layout Prepress (Pra-CTP)

Dokumen ini merupakan panduan pengetahuan dan aturan operasional (SOP) untuk asistensi AI dan pengembangan sistem KPI Dashboard Divisi Desain.

---

### 1. Ruang Lingkup & Batasan Tanggung Jawab
* **Divisi:** Desain & Layout Prepress (Pra-CTP).
* **Mulai (Start Trigger):** `File In` — Penerimaan file mentah, sampel fisik, dan SPK/Brief lengkap dari Marketing/PPIC/Klien. Dicatat sebagai **Hari ke-0 (Start Timer KPI)**.
* **Selesai (Stop Trigger):** `Lempar File ke CTP` — File layout final yang lolos Review (QC Internal) masuk ke antrean Divisi CTP. Dicatat sebagai **Stop Timer KPI**.
* **Di Luar Lingkup Divisi:** Antrean mesin CTP, eksposur laser plat, developing plat, dan operasional mesin cetak di pressroom.

---

### 2. Alur Kerja Standar (7 Tahapan)
```
[1. File In] ──► [2. AW (Artwork)] ──► [3. ACC AW] ──► [4. ACC Dummy/Digital]
                                                                  │
    ┌─────────────────────────────────────────────────────────────┘
    ▼
[5. Layout]  ──► [6. Review (QC)]  ──► [7. Lempar File ke CTP] (Selesai KPI)
```

1. **File In:** Preflight awal kelengkapan bahan (ukuran, material, font outline, resolusi image min 300 dpi, CMYK/Pantone). Bila belum lengkap, status *Hold*.
2. **AW (Artwork 1-Up):** Olah desain 1-up siap cetak, die-line, bleed, layer separation, overprint teks hitam, buat preview PDF/JPEG berwatermark.
3. **ACC AW:** Pengajuan preview ke klien/marketing hingga persetujuan resmi (ACC).
4. **ACC Dummy / Digital:** Cetak digital proof (warna) atau perakitan dummy fisik (struktur/bentuk). Selesai jika fisik dummy/digital ditandatangani.
5. **Layout (Montase Cetak):** Penataan ke ukuran plano/plat menggunakan:
   - *Step & Repeat Otomatis* (Kodak Pandora / Arden untuk packaging, Kodak Preps untuk buku).
   - *Layout Manual* (Adobe Illustrator) untuk ganging/kombinasi bentuk atau pisau non-standar.
   - Pemasangan Color Bar, Crop Mark, Register Mark, Fold Mark, gripper/margin.
6. **Review (QC Internal):** Pemeriksaan silang kesesuaian revisi terakhir, ukuran plat/kertas, separasi warna, layer non-cetak dinonaktifkan, dan orientasi bolak-balik.
7. **Lempar File ke CTP:** Ekspor PDF Siap RIP ke folder serah terima CTP dan pencatatan serah terima.

---

### 3. Matriks 6 Jalur Pengecualian (Exception Workflows)
* **Jalur A (Standar - Order Baru Normal):** `File In` → `AW` → `ACC AW` → `ACC Dummy/Digital` → `Layout` → `Review` → `Lempar CTP` (Target SLA ~12 Hari).
* **Jalur B (Tanpa Dummy / Digital):** Order cepat (*urgent*) / desain simpel. `File In` → `AW` → `ACC AW` → `Layout` → `Review` → `Lempar CTP`.
* **Jalur C (Tanpa AW, Minta Digital Dulu):** File 1-up klien sudah siap tapi minta bukti cetak fisik. `File In` → `ACC Dummy/Digital` → `Layout` → `Review` → `Lempar CTP`.
* **Jalur D (Tanpa AW, Langsung Layout):** File siap cetak sudah ACC sebelumnya. `File In` → `Layout` → `Review` → `Lempar CTP` (Target 1-3 hari).
* **Jalur E (Re-Layout / Repeat Order):** Desain lama ganti ukuran plano/mesin/pisau. `File In (Data Lama)` → `Layout Baru` → `Review` → `Lempar CTP` (Target 1-3 hari).
* **Jalur F (Layout Manual vs Step & Repeat):** Kasus khusus pada Tahap Layout untuk order kombinasi/ganging pisau kustom.

---

### 4. Standar Waktu (SLA) & Rumus Perhitungan KPI
$$\text{Total Lead Time KPI} = \text{Tanggal Lempar File ke CTP} - \text{Tanggal File In}$$

* **Target SLA Utama:** Rata-rata total waktu pengerjaan **$\le 12$ Hari Kerja**.
* **Alokasi Distribusi Waktu (Jalur A):**
  - File In & AW Awal: **2 – 3 Hari**
  - Revisi & ACC AW: **3 – 4 Hari**
  - Pembuatan & ACC Dummy/Digital: **2 – 3 Hari**
  - Layout (Manual / S&R): **1 – 2 Hari**
  - Review (QC) & Lempar CTP: **0.5 – 1 Hari**
  - Total Target: **12 Hari Kerja**
* **Aturan Hold / Freeze Time:** Jika keterlambatan disebabkan klien/marketing menahan ACC $> 5$ hari, masa tunggu tersebut dicatat sebagai faktor pengurang (*hold time*) keterlambatan tim desain.
* **Zero Reject CTP:** File tidak boleh dikembalikan dari CTP akibat kesalahan internal prepress.

---
Dokumen referensi lengkap tersimpan di: [docs/sop_workflow_divisi_desain_layout_pra_ctp.md](file:///c:/Users/user/Documents/KPIDesign/KPIDesign%20-%20upgraded/docs/sop_workflow_divisi_desain_layout_pra_ctp.md)
