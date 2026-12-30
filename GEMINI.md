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

### 4. Standar Waktu (SLA) & Rumus Perhitungan KPI (Kebijakan 2027)
$$\text{Gross Lead Time} = \text{Hari Kerja}(\text{File In} \rightarrow \text{Lempar File ke CTP})$$
$$\text{Net Internal} = \text{Gross Lead Time} - \text{Waktu Tunggu Klien (ACC AW + ACC Digital + ACC Dummy)}$$

* **Jam Kerja Operasional Primaprint:**
  - **Senin – Jumat:** `08:00 – 17:00` (**9 jam** = `1,0` hari kerja).
  - **Sabtu:** `08:00 – 13:00` (**5 jam** $\approx$ `0,6` hari kerja).
  - **Minggu & Tanggal Merah Kantor:** `0 jam` (Libur — dikelola melalui fitur **Kalender Libur** di dashboard).
* **Target SLA Utama (Tanpa Penalti Kuota 16 Project/Bulan):**
  - **Mode Net Internal (Default):** Rata-rata kecepatan murni internal **$\le 8$ Hari Kerja**.
  - **Mode Gross:** Rata-rata total waktu pengerjaan ujung-ke-ujung **$\le 12$ Hari Kerja**.
  - Pemantauan selalu menampilkan **Rata-rata (Mean)** berdampingan bersama **Median** agar outlier $> 30$ hari tidak mendistorsi performa.
* **Sistem Poin Kontribusi (`Tier Produk A/B/C × Kategori Job`):**
  - Menggantikan penalti kuota `≥ 16 project/bulan` dengan metrik produktivitas berbasis kompleksitas: $\text{Poin} = \text{Poin Tier} \times \text{Pengali Job}$.
  - **Tier Produk** (dapat disesuaikan di dashboard lewat *Tier Produk*): **Tier A (Kompleks = `3,0` pt)** untuk Paperbag/Dus/Buku/Booklet/Kal Meja, **Tier B (Menengah = `2,0` pt)** untuk Stiker/Amplop/Brosur/Kartu/Hang Tag/Label/Sleeve, **Tier C (Ringan = `1,0` pt)** untuk Etiket/Inner/Nota/Flyer/Service Lain.
  - **Pengali Kategori Job:** Order Baru **`1,5×`**, Repeat Perubahan **`1,0×`**, Repeat (tanpa perubahan) **`0,6×`**, Tanpa Tag **`1,0×`**.
* **Pemisahan Waktu Tunggu Klien (Full Net Internal / Opsi A):** Seluruh durasi menunggu persetujuan klien/marketing (`Send AW → ACC AW`, `Send Digital → ACC Digital`, `Send Dummy → ACC Dummy`) otomatis dipisahkan dari durasi kerja murni designer dan ditampilkan transparan sebagai metrik tersendiri.
* **Kategori Baru 2027 (`Desain dari Prima` → `Desain Prima Selesai`):** Layanan pembuatan desain kreatif dari nol saat customer belum memiliki file/artwork. Dipantau pada panel tracking terpisah (**non-bobot / tidak memengaruhi skor penilaian KPI Prepress**).
* **Alokasi Distribusi Waktu (Jalur A):**
  - File In & AW Awal: **2 – 3 Hari**
  - Revisi & ACC AW: **3 – 4 Hari**
  - Pembuatan & ACC Dummy/Digital: **2 – 3 Hari**
  - Layout (Manual / S&R): **1 – 2 Hari**
  - Review (QC) & Lempar CTP: **0.5 – 1 Hari**
  - Total Target Gross: **$\le 12$ Hari Kerja**
* **Zero Reject CTP:** File tidak boleh dikembalikan dari CTP akibat kesalahan internal prepress.

---
Dokumen referensi lengkap tersimpan di:
- [docs/sop_workflow_divisi_desain_layout_pra_ctp.md](file:///c:/Users/user/Documents/KPIDesign/KPIDesign%20-%20upgraded/docs/sop_workflow_divisi_desain_layout_pra_ctp.md)
- [docs/kb_primaprint_sync.md](file:///c:/Users/user/Documents/KPIDesign/KPIDesign%20-%20upgraded/docs/kb_primaprint_sync.md) *(Sinkronisasi Outline Knowledge Base `kb.primaprint.co.id`: SOP Prepress, Checklist Review Job Design Cetak F4, SOP Tool AI, Ide & Solusi, Notulensi Rapat Design)*
