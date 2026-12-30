# Sinkronisasi Knowledge Base Prima Print (kb.primaprint.co.id)

> Disinkronkan dari Collection **Design** pada 2026-12-12

---

## SOP Workflow & Manual Teknis Divisi Prepress
* **Link:** https://kb.primaprint.co.id/doc/sop-workflow-manual-teknis-divisi-prepress-zH3bZWf82X
* **Last Updated:** 2026-12-12

Dokumen ini mengatur alur kerja (*workflow*) standar, standar waktu pengerjaan (*Service Level Agreement* / SLA), jalur pengecualian (*Exception Workflows*), serta standar teknis operasional divisi Prepress mulai dari penerimaan file (`File In`) hingga pengiriman file siap RIP ke bagian CTP dan pembuatan Film.

Terkait pemilihan perangkat/tool desain yang dipakai saat produksi artwork, lihat [SOP Desain — Pemilihan Tool AI (Firefly / VTracer / Upscayl / Vectorizer.AI)](/doc/sop-desain-pemilihan-tool-ai-firefly-vtracer-upscayl-vectorizerai-0feclQWzh4).


---

## 1. Visualisasi Alur Kerja Utama (7 Tahap Standar)

```mermaid
flowchart TD
    Start([START KPI: Tahap 1 - File In & Preflight]) --> R1[Review 1: Diskusi Sales / Kalkulasi]
    R1 --> A[Tahap 2: AW / Artwork 1-Up & Revisi]
    A --> B[Tahap 3: Pengajuan & ACC AW]
    B --> C{Perlu Dummy / Digital Proof?}
    C -- Ya (Jalur A) --> D[Tahap 4: Cetak & ACC Dummy / Digital]
    C -- Tidak (Jalur B) --> R2[Review 2: Cek 1-Up Sebelum S&R]
    D --> R2
    R2 --> E[Tahap 5: Layout / Montase]
    E --> F{Metode Layout?}
    F -- Ganging / Interlock / Buku --> G1[Layout Manual - Illustrator]
    F -- Kemasan / Label Standar --> G2[Step & Repeat - Pandora/Preps]
    G1 --> H[Tahap 6: Review 3 / QC Internal Tim]
    G2 --> H
    H --> I{Lolos Cross-Check?}
    I -- Revisi / Ada Kesalahan --> E
    I -- Valid & Aman --> J([STOP KPI: Tahap 7 - Lempar File ke CTP & Film])
```


---

## 2. Detail 7 Tahapan Pengerjaan, Alokasi SLA & Standar Teknis

Total target SLA standar untuk pengerjaan normal (Jalur A) adalah **≤ 12 Hari Kerja** (dihitung sejak `Start KPI` pada Tahap 1 hingga `Stop KPI` pada Tahap 7).

### Tahap 1: File In & Preflight *(START KPI)*

**Alokasi Waktu:** 2–3 Hari (termasuk pengerjaan AW awal).

**Standar Pemeriksaan File Customer:**


1. **Backup:** File asli customer wajib langsung disimpan / di-*backup* sebelum diolah.
2. **Informasi Awal:** Tanyakan *software* yang digunakan untuk desain serta acuan Gambar, Teks, dan Warna.
3. **Konten & Posisi:** Pelajari nama produk, pastikan teks terbaca jelas (tidak ada yang hilang/berbeda), dan cek posisi (*center*/jarak gambar terhadap pisau).
4. **Dimensi & Bleed:** Cek ukuran jadi (*open* dan *close*). Sisiran/lebihan (*bleed/spilling*) wajib ada minimal **2,5 mm**.
5. **Warna & Teks Hitam:** Warna harus **CMYK atau Warna Khusus (Pantone)**. Jika masih RGB, konversi ke CMYK dan wajib informasikan risiko perubahan warna kepada customer. *Text black* wajib **100% Black** (bukan CMYK *rich black*).
6. **Link, Font & Resolusi:** Pastikan tidak ada gambar *missing link*, tidak ada *missing font* (*convert to outline*), dan resolusi gambar minimal **300 dpi**.
7. **Review Tahap 1:** Lakukan *review* setelah terima file bersama bagian **Sales / Kalkulasi** (terutama jika jarak antar pisau < 5 mm).

### Tahap 2: AW (Artwork 1-Up), Konstruksi Pisau & Revisi

**Alokasi Waktu:** Gabung Fase 1 (2–3 Hari).

**Standar Teknis Pisau, Bleed & Finishing:**


1. **Jarak Pisau:** Jarak pisau dengan teks minimal **2 mm**. Jarak antar pisau minimal **5 mm** (jika kurang dari 5 mm, wajib konfirmasi ke bagian **Kalkulasi** terlebih dahulu).
2. **Kompensasi Lidah Lem (Glue Flap):** Sisi lidah lem yang akan dilem **dikurangi 0,5–1 mm** (offset masuk / *short*) agar lem tidak melet atau keluar garis potong setelah dilem.
   * **Default 0,5 mm** untuk bahan <350 gsm (art paper, art carton 260–310, duplex 310).
   * **1 mm untuk bahan ≥350 gsm** (duplex 350, ivory 350, kraft 350, E-flute 150) karena ketebalan kertas mendorong lem melet di sisi luar saat dilipat-lem.
   * Angka kompensasi yang dipakai **wajib ditulis di file pisau** (layer keterangan) dan dicatat di Checklist OneUp pada [Checklist Kebutuhan Review Job Design (Cetak F4)](/doc/checklist-kebutuhan-review-job-design-cetak-f4-fddWiJL1JT).
   * Jangan melebihi 1 mm: area lem jadi terlalu sempit dan ikatan lem melemah.
   * Wajib uji lipat-lem pada dummy 1 pcs sebelum CTP: cek tidak ada lem melet di sisi luar dan sambungan menutup rapat.
3. **Aturan Bleed S&R:** Jika menggunakan *Step & Repeat*, *bleed* di area lidah lem diperbesar minimal **2 mm** dan wajib meminta **ACC tertulis** untuk *bleed* tersebut.
4. **Aturan Finishing & Lidah Lem:**
   * Jika *finishing* menggunakan **Varnish Matt / Laminating**, lidah lem **perlu perforasi**.
   * Jika *finishing* menggunakan **OPV / UV**, lidah lem **tidak perlu perforasi**.
   * Jika *finishing* kombinasi **Drip-off / Spot UV + Hotprint**, proses produksi wajib **Hotprint terlebih dahulu baru Drip-off / Spot UV**.
5. **Manajemen Layer & Objek:** Buka semua *layer* yang terkunci (*unlock*), sederhanakan nama *layer*, pisahkan *layer* (CMYK, Spot, Die-cut), dan atur *overprint* untuk teks hitam.

**Standar Pengiriman Desain & Revisi (Internal Prima):**


1. **Format Email:** Kirim hasil desain/revisi dalam format **JPG RGB ukuran kecil (1–2 MB)**.
2. **Penamaan File Desain Baru:** `NoArtwork_NamaProduk` (dokumentasi perubahan: `NoArtwork_NamaProduk_{keterangan}`).
3. **Penamaan File Revisi:** `NoArtwork_NamaProduk_R1`, `NoArtwork_NamaProduk_R2`, dst. (dokumentasi perubahan: `NoArtwork_NamaProduk_R1_[Keterangan]`).
4. **Identitas Pengiriman:** Setiap pengiriman *artwork* wajib mencantumkan keterangan **Prima Print dan tanggal**.

### Tahap 3: ACC AW

**Alokasi Waktu:** 3–4 Hari.

**Ketentuan Validasi:**


1. File ACC Artwork (dan file revisi) **wajib menggunakan Kop Surat Prima** (mencantumkan Versi, Penjelasan, dan Tanggal).
2. Sebelum diberikan ke customer, lakukan ACC internal terlebih dahulu oleh **PPIC Prepress + Desainer + Pak Luki (jika perlu)**.
3. Wajib mendapatkan **bukti ACC tertulis** dari customer (melalui email, *print digital*, atau *print offset*) sebelum melangkah ke proses berikutnya.

### Tahap 4: ACC Dummy / Digital

**Alokasi Waktu:** 2–3 Hari.

**Aktivitas Utama:**

* Mencetak *Digital Proof* sebagai acuan warna cetak dan/atau merakit *Dummy Fisik* sebagai acuan konstruksi bentuk, lipatan, dan ukuran produk.
* Menunggu hingga *Dummy/Digital Proof* ditandatangani oleh klien sebagai bukti persetujuan final sebelum proses montase.
* **Catatan 4 Tahap ACC:** Pastikan kejelasan status untuk 4 jenis ACC proyek: (1) Dummy, (2) Digital, (3) Warna Cetak, dan (4) Hasil Finishing (plong, hot print, emboss, spot UV, lem, dll).

### Tahap 5: Layout (Montase)

**Alokasi Waktu:** 1–2 Hari.

**Pra-Syarat Wajib (Review Tahap 2):**

* Lakukan *review* setelah file **1-up** siap sebelum masuk ke proses *Step & Repeat*.
* Untuk perubahan teks & gambar pada *Step & Repeat*, wajib menggunakan metode **Copy-Paste** dari file 1-up yang sudah valid.
* *Unlock* semua objek, hapus objek pengecekan yang tidak perlu, lalu **Group 1 pcs** sebelum melakukan *Copy-Paste*.
* Letakkan file asli 1-up (yang sudah OK) di **pojok kiri bawah** sebagai acuan *Step & Repeat*.

**Standar Pelaksanaan Layout (Manual vs Step & Repeat):**


1. **Acuan JO:** Layout wajib sesuai panduan *Job Order* (JO) atau keterangan PPIC (jumlah pcs dalam 1 druk, ukuran potong kertas, jenis layout `1M` / `2M balik kertas`, dan jumlah warna).
2. **Pemilihan Metode:**
   * **Step & Repeat (Pandora / Preps):** Wajib digunakan untuk **semua pisau baru** dengan jumlah susunan minimal **4 pcs** ke atas.
   * **Layout Manual (Illustrator):** Digunakan untuk kombinasi banyak item (*ganging*) atau pisau *interlock* khusus. Sebisa mungkin gunakan *software* yang sama dengan file asli. Jika terdiri dari banyak file, setiap file **wajib di-group** saat mengatur posisi.
3. **Aturan Warna & Overprint:** Selalu aktifkan **Overprint Black**. Warna **White tidak boleh Overprint**.
4. **Rotasi 180°:** Jika posisi file diputar 180°, wajib periksa ulang arah gambar, gradasi, *shadow*, serta posisi gabungan gambar dan teks.
5. **Markah Cetak:** Tambahkan **Cross Potong** dengan setting **Registration** (keluar di semua plat warna). Jika ukuran kertas tidak mepet, tambahkan **Color Bar**.
6. **Cetak Acuan:** Hasil *print* kertas untuk layout akhir wajib dicetak dari file **PDF**.

### Tahap 6: Review (QC Internal)

**Alokasi Waktu:** 0,5–1 Hari (gabung dengan proses lempar CTP).

**Aktivitas Utama (Review Tahap 3):**

* Pemeriksaan silang (*cross-check*) menyeluruh oleh **seluruh staf Prepress** setelah layout selesai dan sebelum dilempar ke CTP.

**Poin Pengecekan Wajib:**

* Kesesuaian gambar, teks, dan logo dengan versi **ACC terakhir / acuan cetak**.
* Kebenaran ukuran kertas plano & area *gripper* (pegangan mesin).
* Jumlah separasi warna sudah sesuai SPK/JO.
* **Mematikan *layer* non-cetak** (seperti garis pisau / *die-cut* dan panduan) agar tidak ikut tercetak di plat.
* Presisi cetakan bolak-balik (*front-back registration*).
* **Kompensasi lidah lem 0,5–1 mm sudah diterapkan** dan angkanya sesuai ketebalan bahan (0,5 mm <350 gsm; 1 mm ≥350 gsm).

### Tahap 7: Lempar File ke CTP & Pembuatan Film *(STOP KPI)*

**Alokasi Waktu:** Bagian dari 0,5–1 Hari (Fase QC + CTP).

**Standar Kelengkapan Serah Terima ke CTP:**


1. **Ekspor & Log:** Ekspor file layout final menjadi **PDF Siap RIP** ke folder antrean Divisi CTP dan catat jam/tanggal serah terima (**STOP KPI**). Target: *Zero Reject* dari CTP.
2. **Kelengkapan Berkas Fisik / Acuan:**
   * **Jika Tidak Ada Perubahan:** Lampirkan **Print Asli + File Layout**.
   * **Jika Ada Perubahan:** Lampirkan **Print Asli Sebelum Dirubah + File ACC + File Layout**.
3. **Acuan & Signature:** Sertakan Acuan Cetak (Standar, Digital, atau ACC Datang), berikan keterangan pada acuan teks/gambar, serta wajib bubuhkan **Signature (Tanggal & Nama Desainer)**.

**Standar Pembuatan Film (Pisau Plong, Emboss, Hot Print, Spot UV):**


1. Tambahkan **tulisan terbaca** di film dan keterangan **nama order**.
2. Tambahkan **Cross Potong** yang presisi.
3. Garis **Rit (creasing)** wajib menggunakan **garis putus-putus**.
4. Untuk **Film Spot UV** yang posisinya berada pas di garis potong, wajib diberikan **lebihan (*bleed*)** agar tidak berisiko meleset saat proses plong.
5. **Otorisasi ACC Film:**
   * Film **Hotprint & Emboss** → ACC ke **Pak Yudi**.
   * Film **Pisau Plong** → ACC ke **Pak Bambang**.


---

## 3. Matriks 6 Jalur Pengecualian (Exception Workflows) & Aturan Hold Time

| Kode Jalur | Kondisi / Kasus Operasional | Alur Tahapan (Workflow Path) | Target & Ketentuan Khusus |
|:-----------|:----------------------------|:-----------------------------|:--------------------------|
| **JALUR A** *(Standar)* | Order Baru Normal           | `File In` → `AW` → `ACC AW` → `ACC Dummy/Digital` → `Layout` → `Review` → `Lempar CTP` | Target SLA standar **≤ 12 Hari Kerja**. |
| **JALUR B** *(Tanpa Dummy)* | Order cepat (*urgent*), desain sederhana, atau klien menolak *dummy* | `File In` → `AW` → `ACC AW` → `Layout` → `Review` → `Lempar CTP` | Wajib ada bukti tertulis **ACC AW** & persetujuan acuan file digital. |
| **JALUR C** *(Minta Digital Dulu)* | File 1-up klien sudah siap, tapi minta bukti cetak digital/*dummy* dulu | `File In` → `ACC Dummy/Digital` → `Layout` → `Review` → `Lempar CTP` | *Preflight* cepat saat `File In`, lalu langsung cetak digital/*dummy*. |
| **JALUR D** *(Langsung Layout)* | File 1-up klien sudah *print-ready* & sudah ACC sebelumnya | `File In` → `Layout` → `Review` → `Lempar CTP` | Target selesai cepat **1–3 Hari Kerja**. Pastikan *bleed* & *overprint* aman. |
| **JALUR E** *(Re-Layout)* | *Repeat order* desain sama, pindah mesin / ganti ukuran plano / pisau baru | `File In (Data Lama)` → `Layout Baru` → `Review` → `Lempar CTP` | Target selesai cepat **1–3 Hari Kerja**. Bongkar layout lama ke spesifikasi baru. |
| **JALUR F** *(Manual vs S&R)* | Kombinasi banyak item (*ganging*) atau pisau *interlock* khusus | Berlaku pada **Tahap 5 (Layout)** di jalur mana pun | Review pada **Layout Manual** wajib memeriksa jarak antar item secara ekstra ketat. |


---

## 4. Ringkasan Kendali Mutu (Quality Control) & Otorisasi ACC

| Tahapan | PIC / Otorisasi | Acuan / Dokumen Validasi | KPI / Target Utama |
|:--------|:----------------|:-------------------------|:-------------------|
| **1. File In & Review 1** | Operator Prepress, Sales & Kalkulasi | SPK / JO, Backup File Asli & Hasil Preflight | **START KPI** (2–3 Hari) |
| **2. AW (1-Up) & Revisi** | Operator Prepress | File Master 1-Up (`NoArtwork_NamaProduk`) | Selesai bersama Fase 1 |
| **3. ACC AW** | PPIC Prepress, Desainer, Pak Luki & Klien | File ACC Berkop Surat Prima (Tertulis) | Alokasi 3–4 Hari   |
| **4. ACC Dummy/Digital** | Operator, PPIC & Klien | Digital Proof / Dummy Fisik Bertanda Tangan | Alokasi 2–3 Hari   |
| **5. Review 2 & Layout** | Operator Prepress | File S&R (≥ 4 pcs, pojok kiri bawah) / Manual | Alokasi 1–2 Hari   |
| **6. Review 3 (QC Final)** | **Seluruh Staf Prepress** | Form Cross-Check QC (Layer Pisau Off, PDF Print) | Alokasi 0,5–1 Hari |
| **7. Lempar CTP & Film** | Operator Prepress (ACC Film: Pak Yudi / Pak Bambang) | PDF Siap RIP, Print Asli, Acuan Cetak & Signature | **STOP KPI** (*Zero Reject*, Total ≤ 12 Hari) |
| **8. ACC Cetak & Finishing** | Tim Desain, PPIC Cetak/Finishing, Mandor & Pak Luki | Pencocokan Hasil Cetak/Plong/UV dgn File ACC | Zero Komplain Produksi |


---

## 5. Catatan Revisi

* **Kompensasi lidah lem 0,5–1 mm** (default 0,5 mm; 1 mm untuk bahan ≥350 gsm) ditetapkan sebagai standar Tahap 2 dan poin QC Tahap 6. Rujukan kasus & uraian: [Ide dan Solusi](/doc/ide-dan-solusi-iZtaxyluL5) poin D.9.

*Kontributor:* `*dio@primaprint.co.id*` · Revisi kompensasi lidah lem oleh `*dio@primaprint.co.id*`

*Diperbarui oleh:* `*dio@primaprint.co.id*`

---

## Checklist Kebutuhan Review Job Design (Cetak F4)
* **Link:** https://kb.primaprint.co.id/doc/checklist-kebutuhan-review-job-design-cetak-f4-fddWiJL1JT
* **Last Updated:** 2026-12-11

# Checklist Kebutuhan Review Job Design (Cetak F4)

Formulir kelengkapan berkas untuk review job design. Pelaksanaannya mengikuti alur 7 tahap pada [SOP Workflow & Manual Teknis Divisi Prepress](/doc/sop-workflow-manual-teknis-divisi-prepress-zH3bZWf82X), khususnya **Tahap 6: Review (QC Internal)**. Formulir Checklist Awal, OneUp, dan Akhir dihasilkan otomatis oleh [Panduan Penggunaan Aplikasi QCPrepress Studio](/doc/panduan-penggunaan-aplikasi-qcprepress-studio-8dsYrZ7TbQ).

**Ukuran cetak:** semua dokumen dan formulir dicetak di kertas **F4 (210 × 330 mm)**.


---

## 1. Daftar Kebutuhan (Wajib)

| No  | Item Kebutuhan | Fungsi pada Review | Wajib / Kondisional |
|:---:|:---------------|:-------------------|:--------------------|
| 1   | **SPK**        | Acuan utama: ukuran trim & layout, jumlah up, bahan, jumlah & jenis warna, mesin cetak, finishing, qty | Wajib               |
| 2   | **Checklist Awal** | Bukti preflight file asli: bleed min 2,5 mm, CMYK/spot, text black 100% K, font outline, link lengkap, resolusi ≥ 300 dpi | Wajib               |
| 3   | **File Asli**  | Pembanding konten, teks, logo, dan posisi terhadap AW, one-up, dan layout | Wajib               |
| 4   | **ACC AW**     | Bukti approval artwork: berkop Prima, memuat versi, penjelasan perubahan, tanggal | Wajib               |
| 5   | **ACC Digital / Dummy** | Acuan warna cetak (digital proof) dan/atau acuan konstruksi bentuk, lipatan, ukuran (dummy fisik) yang sudah ditandatangani klien | Jika ada            |
| 6   | **Checklist OneUp** | Cek master 1-up: ukuran, bleed (lidah lem +2 mm bila S&R), jarak pisau, overprint, marker pisau | Jika layout memakai Step & Repeat |
| 7   | **Layout Cetak** | Sumber cetak dari PDF: imposisi, ukuran plano, area gripper, cross potong, color bar, overprint black, rotasi 180°, separasi sesuai SPK | Wajib               |
| 8   | **Film Pisau** | Garis potong & rit: rit putus-putus, cross potong presisi, nama order terbaca, ACC ke Pak Bambang | Wajib               |
| 9   | **Film Finishing** | Acuan hotprint / emboss / spot UV / drip-off / varnish / plong. Jenis & keberadaan film mengikuti SPK. Spot UV di garis potong wajib bleed. ACC hotprint & emboss ke Pak Yudi | Jika ada — acuan di SPK |
| 10  | **Checklist Akhir** | Cross-check final sebelum CTP: file desain, diecut, prepress imposisi, mesin cetak, acuan warna, finishing | Wajib               |


---

## 2. Pemetaan Item per Titik Review

| Titik Review | Item yang wajib ada di meja review | Yang diputuskan |
|:-------------|:-----------------------------------|:----------------|
| **Review 1** — File In / Preflight | SPK · Checklist Awal · File Asli   | File layak olah atau balik ke customer (konversi RGB, bleed kurang, font/link hilang) |
| **Review 2** — Sebelum Step & Repeat | SPK · File Asli · ACC AW · ACC Digital/Dummy (jika ada) · Checklist OneUp (jika S&R) · Film Pisau | One-up valid & aman diimposisi; bleed lidah lem disetujui; jarak pisau aman |
| **Review 3** — QC Final / sebelum CTP | SPK · Layout Cetak (PDF) · Film Pisau · Film Finishing (jika ada) · ACC AW · ACC Digital/Dummy · Checklist Akhir | Lolos ke CTP & pembuatan film, atau revisi layout |


---

## 3. Aturan Cetak & Lampiran


1. Semua dokumen dicetak di kertas **F4 (210 × 330 mm)**. Checklist Awal, OneUp, dan Akhir pada QCPrepress Studio sudah ter-set otomatis ke ukuran F4.
2. Satu set lengkap per **nomor job / artwork**, tidak dipisah antar-tahap, agar reviewer dapat membandingkan antar-versi.
3. **Print Digital** yang bisa dijadikan acuan cetak dan sudah ACC dilampirkan sebagai **konten fisik** di belakang berkas, diberi nomor urut lampiran pada kolom catatan item 5.
4. Jika print digital tidak dapat dilampirkan fisik, sertakan sebagai **konten** (scan / PDF / foto berlabel tanggal & nomor job) dan cantumkan keterangannya.
5. Perubahan layout setelah review: lampirkan **Print Asli sebelum dirubah + File ACC + File Layout baru**.
6. Setiap lembar acuan wajib diberi keterangan teks/gambar yang dimaksud serta **signature (nama & tanggal)**.
7. Kelengkapan berkas tidak lengkap → **job ditahan, tidak boleh masuk CTP**.


---

## 4. Kolom Lampiran

| No  | Jenis Lampiran | Jumlah Lembar | Tanggal / Label | Keterangan |
|:---:|:---------------|:-------------:|:----------------|:-----------|
| 1   | Print Digital / Acuan Cetak |               |                 |            |
| 2   | Dummy Fisik    |               |                 |            |
| 3   | Film Pisau     |               |                 |            |
| 4   | Film Finishing |               |                 |            |
| 5   |                |               |                 |            |


---

## 5. Tanda Tangan

| DESAINER | REVIEWER / QC | KEPALA PREPRESS |
|:---------|:--------------|:----------------|
| Nama & Tanggal | Nama & Tanggal | Nama & Tanggal  |


---

## 6. Berkas Cetak

Template formulir siap cetak F4 (HTML, print-ready): [Checklist-Kebutuhan-Review-Job-Design-F4.html](https://ai.primaprint.co.id/static/downloads/1ba727_Checklist-Kebutuhan-Review-Job-Design-F4.html)

Cara cetak: buka di browser → Ctrl+P → ukuran kertas F4 / custom 210 × 330 mm → margin 8–9 mm → matikan header/footer.


---

*Kontributor:* `*dio@primaprint.co.id*`


---

## Dokumen Terkait

* [Training / Course](/doc/training-course-EK7oVamBkh)

*Kontributor:* `*dio@primaprint.co.id*`

---

## SOP Desain — Pemilihan Tool AI
* **Link:** https://kb.primaprint.co.id/doc/sop-desain-pemilihan-tool-ai-firefly-vtracer-upscayl-vectorizerai-0feclQWzh4
* **Last Updated:** 2026-12-11

# SOP Desain — Pemilihan Tool AI

Berlaku untuk tim Design Prima Print. Rujukan teknis alur desain umum: [Manual Desain Grafis.docx](/doc/manual-desain-grafisdocx-dpyAWbdGec). Kendala lapangan dan usulan perbaikan dicatat di [Problem](/doc/problem-h4nIlfLzzC) dan [Ide dan Solusi](/doc/ide-dan-solusi-iZtaxyluL5).

## 0. Cek dulu (wajib sebelum buka tool apa pun)


1. **File vektor asli ada?** (AI/EPS/PDF vector/CDR). Kalau ada — pakai itu. Jangan trace ulang.
2. **Target output?** Offset/digital (≥300 dpi efektif 1:1), pond/laser (butuh DXF/garis potong), web/sosmed (RGB cukup).
3. **Resolusi sumber**: `px ÷ target mm → dpi efektif`.
4. **Kerahasiaan**: file klien ber-NDA → tool lokal saja.
5. **Tenggat & volume**: 1 aset vs batch.

## 1. Pohon keputusan

```
Ada file vektor asli?  ── ya ──► pakai asli, STOP
        │ tidak
        ▼
Butuh GAMBAR BARU / ilustrasi / foto / latar?  ── ya ──► FIREFLY
        │ tidak (hanya memperbaiki aset yang ada)
        ▼
Resolusi kurang untuk target cetak?  ── ya ──► UPSCAYL (lokal)
        │ tidak / sudah cukup
        ▼
Butuh VEKTOR dari raster?
        ├─ logo, teks, shape geometris, hasil harus rapi & ringan ──► VTRACER
        │     (gagal 2x / kurva masih pecah / klien minta presisi tinggi)
        │              └──────────────────────────────────────────► VECTORIZER.AI
        └─ foto/tekstur kompleks ──► JANGAN di-trace; pakai raster upscale
```

## 2. Kapan pakai apa

| Tool | Pakai saat | Jangan pakai saat | Output |
|------|------------|-------------------|--------|
| **Upscayl** | Foto/logo raster < 300 dpi efektif; mau coba baca detail sebelum trace; file klien sensitif | Aset sudah tajam; butuh vektor | PNG/TIFF upscale 2–16x |
| **VTracer** | Logo, ikon, line art, siluet stiker; perlu palet warna brand tetap (`--palette`); batch offline; file klien tidak boleh keluar | Foto/tekstur; butuh gradien halus kompleks | SVG (`mode=spline`, `--simplify 1–2`) |
| **Vectorizer.AI** | VTracer gagal 2x; logo detail/kurva presisi tinggi; butuh DXF/EPS siap pond; butuh API batch | Aset sederhana (buang biaya); file NDA tanpa izin klien | SVG/PDF/EPS/DXF |
| **Adobe Firefly** | Butuh elemen baru: ilustrasi kemasan, latar, mockup, Text-to-Vector kasar, Generative Fill untuk extend/retouch foto produk | Logo final; dieline; klien minta hak eksklusif tanpa cek lisensi model partner | PNG raster + SVG (Text-to-Vector) |

## 3. Alur kerja standar

### A. Logo klien resolusi rendah → cetak


1. Upscayl, model `UltraSharp`, 4x. Simpan sebagai `_up4x`.
2. VTracer: `vtracer in.png out.svg --mode spline --simplify 1.5 --palette "#brand,#brand2"`.
3. Cek node count. Kalau > 5.000 node atau ada seam/pecah → Vectorizer.AI.
4. Konversi warna ke CMYK/Pantone **manual** di Illustrator. Trace selalu output RGB; jangan andalkan auto-convert.
5. Pasang ke dieline internal, cek 1:1 mm, pastikan CutContour/Crease di layer terpisah.

### B. Ilustrasi kemasan baru


1. Firefly (atau model Flux lokal) → PNG resolusi tinggi.
2. Jangan trace jadi vektor untuk cetak besar. Tempel raster 300 dpi ke panel dieline via tool dieline internal.
3. Bila klien minta artwork editable → Recraft/Illustrator manual, bukan trace.

### C. Foto produk buram untuk katalog


1. Upscayl 4x. Masih lembek → eskalasi Magnific/Topaz (berbayar, butuh approval).
2. Tidak masuk jalur vektor.

## 4. QC wajib sebelum kirim produksi

- [ ] Dpi efektif ≥ 300 pada ukuran 1:1
- [ ] Node SVG wajar (< 5.000 untuk logo)
- [ ] Tidak ada seam/gap, tidak ada shape ber-hole tak perlu
- [ ] Warna sudah CMYK/Pantone, bukan RGB sisa trace
- [ ] Layer CutContour / Crease / Bleed terpisah
- [ ] Teks di-retype, bukan hasil trace
- [ ] File sumber & tool tercatat di job ticket

## 5. Aturan keras

* Default **gratis-lokal dulu** (Upscayl + VTracer). Vectorizer.AI hanya setelah 2x gagal — biaya keluar butuh persetujuan.
* File klien ber-NDA: **hanya** Upscayl/VTracer lokal. Cloud (Firefly, Vectorizer.AI) butuh izin tertulis klien.
* Output Firefly tidak pernah jadi artwork final tanpa vektorisasi/retype manual.
* Trace bukan pengganti file vektor asli.

## 6. Referensi harga (per Des 2026)

| Tool | Biaya |
|------|-------|
| Adobe Firefly | Free (kuota harian) · Standard $9.99/bln (2.000 kredit) · Pro $19.99 (4.000) · Pro Plus $49.99 (10.000) · Teams Premium $199.99 |
| Vectorizer.AI | Web App $9.99/bln unlimited · API mulai $9.99/bln (50 gambar = $0.20/gambar) |
| VTracer | Gratis, MIT (v1.0.0, Nov 2026) |
| Upscayl | Desktop gratis (open source) · Cloud berbayar |

Sumber: [adobe.com/products/firefly/plans](https://www.adobe.com/products/firefly/plans.html), [vectorizer.ai/pricing](https://vectorizer.ai/pricing), [github.com/visioncortex/vtracer](https://github.com/visioncortex/vtracer), [upscayl.org](https://upscayl.org).

*Kontributor:* `*dio@primaprint.co.id*`

---

## Ide dan Solusi
* **Link:** https://kb.primaprint.co.id/doc/ide-dan-solusi-iZtaxyluL5
* **Last Updated:** 2026-12-12

# Ide dan Solusi — Problem Operasional Design & Pre-Press

Kumpulan masalah lapangan divisi Design/Prepress beserta solusinya. Setiap poin dipetakan ke tahapan pada [SOP Workflow & Manual Teknis Divisi Prepress](/doc/sop-workflow-manual-teknis-divisi-prepress-zH3bZWf82X) dan diverifikasi lewat form pada [Checklist Kebutuhan Review Job Design (Cetak F4)](/doc/checklist-kebutuhan-review-job-design-cetak-f4-fddWiJL1JT). Kendala mentah dicatat di [Problem](/doc/problem-h4nIlfLzzC).

**Konteks data:** rata-rata durasi proyek 4.9 hari dari 271 proyek, namun hanya 33% on-target; latency terbesar ada di File In → Progress AW (2.4 hari) dan Send AW → ACC AW Customer (2.5 hari), sementara bottleneck ekstrem berada di luar divisi desain (Antri Kirim 47.3 hari, Finishing Lain-lain 16.5–26.6 hari). Artinya sebagian besar masalah berikut bukan soal kecepatan menggambar, melainkan soal kelengkapan input, pembekuan spesifikasi, dan kontrol teknis file.


---

## A. Masalah Input & Awal Proses

### 1. File customer JPEG/PNG resolusi rendah (<100 ppi), harus redesign ulang → AW ke ACC AW molor

**Akar masalah:** file raster tanpa vektor asli; resolusi tidak diverifikasi di gerbang awal.

**Solusi:**

* Wajib di Tahap 1 (Preflight): hitung dpi efektif = px ÷ ukuran mm pada skala 1:1. Di bawah 300 dpi = file tidak layak olah.
* Minta file vektor asli (AI/EPS/PDF vector/CDR) ke AE lebih dulu. Jika tidak tersedia, jalankan jalur tool sesuai [SOP Desain — Pemilihan Tool AI (Firefly / VTracer / Upscayl / Vectorizer.AI)](/doc/sop-desain-pemilihan-tool-ai-firefly-vtracer-upscayl-vectorizerai-0feclQWzh4): Upscayl 4x UltraSharp → VTracer (logo/line art) → Vectorizer.AI bila trace gagal 2x → konversi CMYK manual.
* Redesign diperlakukan sebagai pekerjaan tambahan resmi: timer KPI di-pause, estimasi hari + biaya masuk Kalkulasi sebelum mulai, dan risiko perubahan warna diinformasikan tertulis ke customer.
* **Dampak yang diharapkan:** tahap Send AW → ACC AW tidak lagi menanggung beban rework di tengah jalan.

### 10. Ukuran etiket dari desain customer perlu revisi karena berpengaruh ke hasil final cetak

**Akar masalah:** dimensi tidak diverifikasi terhadap produk nyata.

**Solusi:**

* Preflight wajib memverifikasi ukuran jadi (open & close) terhadap produk asli atau sample fisik customer, bukan hanya angka di desain.
* Minta ukuran jadi + toleransi tertulis dari customer di awal.
* Susun tabel ukuran standar etiket internal (botol/jar/kan) sebagai pembanding cepat.
* Jika ukuran berubah setelah ACC: Change Request bernomor, timer KPI reset, lanjut ke Jalur E (Re-Layout). Jangan revisi diam-diam.


---

## B. Masalah Layout & Imposisi

### 2. Layout belum di-group per satu up → teks/gambar hilang atau bergeser

**Akar masalah:** copy-paste objek lepas dari file 1-up.

**Solusi:**

* Aturan keras: **Group 1 pcs sebelum copy-paste**, dan copy-paste dari file 1-up yang sudah ACC — bukan menggambar ulang.
* Letakkan file 1-up master di pojok kiri bawah sebagai acuan Step & Repeat.
* Lock layer setelah grup terbentuk.
* Verifikasi memakai Perbandingan Visual di [Panduan Penggunaan Aplikasi QCPrepress Studio](/doc/panduan-penggunaan-aplikasi-qcprepress-studio-8dsYrZ7TbQ) mode Overlay/Difference atau Blink Comparator antara tahap One-Up vs Layout; pergeseran sekecil apa pun langsung terlihat. Temuan dicatat sebagai Pin Masalah, tidak boleh lolos ke CTP.

### 4. Job buku: bolak-balik step & repeat tidak ketemu saat layout

**Akar masalah:** tidak ada peta imposisi halaman.

**Solusi:**

* Buat lembar imposisi buku: nomor halaman → plat → posisi → sisi cetak.
* Gunakan software imposisi (Preps/Quite Imposing), bukan susun manual untuk buku.
* Wajib cross potong dengan setting Registration keluar di semua plat; periksa front-back registration, termasuk arah gambar/gradasi/shadow bila ada rotasi 180°.
* Cetak dummy lipat 1 set (reader spread) untuk ACC sebelum naik cetak.

### 5. Job buku: jarak aman konten 1.5–2 cm dari potong jadi belum dipatuhi → teks mepet/terpotong

**Akar masalah:** guide safe area tidak mengikat secara sistem.

**Solusi:**

* Template buku dengan layer guide safe area 1.5–2 cm dari trim, terkunci.
* Teks/gambar yang menyentuh area itu = auto-reject di Review 1 dan Review 2, bukan catatan opsional.
* Tetap sediakan bleed minimal 2.5 mm.
* QC: overlay garis trim pada print acuan PDF dan cek ulang di dummy fisik.

### 6. Packaging: teks mepet rit/plong → hasil plong miring atau menabrak teks

**Akar masalah:** jarak teks–pisau di bawah standar dan posisi pisau tidak disimulasikan.

**Solusi:**

* Patuhi standar Tahap 2: jarak teks ke garis pisau minimal 2 mm; jarak antar pisau minimal 5 mm; bila kurang dari 5 mm wajib konfirmasi Kalkulasi.
* Buat layer guide safe text dari dieline dan overlay layer pisau pada preview pelat separasi di QCPrepress Studio.
* Cek pisau vs artwork lewat Pixel Diff sebelum CTP; jangan andalkan mata.


---

## C. Masalah Dummy & Perubahan Spesifikasi

### 3. Revisi konten / ukuran / bentuk diecut saat dummy digital → proses stuck dan harus mengulang

**Akar masalah:** spesifikasi belum dibekukan; revisi masuk tanpa jalur resmi.

**Solusi:**

* Bekukan JO setelah ACC AW.
* Semua perubahan setelah pembekuan diperlakukan sebagai **Change Request** bernomor (R1, R2), reset timer KPI, biaya dan waktu disetujui tertulis.
* Wajib ACC 4 jenis sebelum layout: dummy, digital, warna cetak, dan finishing (plong, hot print, emboss, spot UV, lem).
* Perubahan diecut otomatis masuk **Jalur E (Re-Layout)** dengan target 1–3 hari kerja — jangan tambal layout lama.


---

## D. Masalah Pisau, Diecut & Finishing

### 8. Diecut: rit/lipatan miring → revisi pisau di vendor; tutup dus tanpa tekuk → rit/laminasi pecah

**Akar masalah:** file pisau kurang presisi; geometri crease tidak lengkap.

**Solusi:**

* Standar file pisau: garis rit **putus-putus**, cross potong presisi, nama order terbaca, dan ACC ke Pak Bambang sesuai [SOP Workflow & Manual Teknis Divisi Prepress](/doc/sop-workflow-manual-teknis-divisi-prepress-zH3bZWf82X).
* Kirim **DXF/CAD** dengan toleransi 0.1 mm ke vendor, bukan gambar raster.
* Wajib sample plong 1 pcs ACC sebelum produksi massal.
* Tutup dus: tambahkan **double crease** (dua garis tekuk berdekatan) agar rit/laminasi tidak pecah saat dilipat; verifikasi rit tegak lurus di file.

### 9. Pisau menempel di lidah lem belum dikurangi 0,5–1 mm → lem melet/keluar garis setelah dilem

**Akar masalah:** kompensasi lidah lem tidak masuk checklist.

**Solusi:**

* Aturan tetap: lidah lem **short 0,5–1 mm** (offset masuk). **Default 0,5 mm**; pakai **1 mm untuk bahan ≥350 gsm** (duplex 350, ivory 350, kraft 350, E-flute 150) karena ketebalan kertas mendorong lem melet keluar garis potong saat dilipat-lem.
* Untuk bahan <350 gsm (art paper, art carton 260–310), 0,5 mm cukup; jangan lebih karena area lem jadi terlalu sempit dan ikatan lem lemah.
* Bleed area lidah lem diperbesar minimal 2 mm khusus Step & Repeat, dengan ACC tertulis.
* Masukkan sebagai poin wajib di Checklist OneUp pada [Checklist Kebutuhan Review Job Design (Cetak F4)](/doc/checklist-kebutuhan-review-job-design-cetak-f4-fddWiJL1JT) — tulis angka kompensasi yang dipakai di file pisau.
* Uji lipat-lem pada dummy 1 pcs sebelum CTP: cek tidak ada lem melet di sisi luar dan sambungan menutup rapat.


---

## E. Masalah Warna

### 7. Saat naik cetak, warna belum cocok dengan sample customer

**Akar masalah:** acuan warna tidak disepakati di awal; mesin dan tinta berbeda.

**Solusi:**

* Minta sample fisik dan tetapkan acuan tertulis (kode Pantone atau nilai CMYK) bersama customer.
* Cetak digital proof sebagai ACC warna, simpan bertanda tangan.
* Pasang color bar pada layout cetak.
* Kalibrasi ICC profil per mesin cetak.
* Catat resep produksi (mesin, tinta, densitas) di job ticket agar repeat order konsisten.

### 11. Sulit menganalisa separasi warna dengan sample customer karena setting mesin dan tinta berbeda

**Akar masalah:** mata manusia dipakai sebagai alat ukur; tidak ada patch acuan.

**Solusi:**

* Pakai patch chart yang dicetak di mesin tersebut + color bar + densitometer, bukan perbandingan visual mentah.
* Analisa separasi lewat preview pelat di QCPrepress Studio (mode Warna Tinta dan Film Hitam/CTP, plus indikator Area Tinta %) untuk cek overprint, knockout, dan trapping.
* Simpan database "resep warna" per kombinasi warna–mesin–bahan.
* Sample klien wajib dari bahan dan mesin yang sama, diberi label tanggal dan nomor job.


---

## F. Solusi Sistemik (mencegah berulang, bukan tambal per job)


1. **Tiga gerbang wajib:** Preflight → OneUp → QC Final, memakai form F4 pada [Checklist Kebutuhan Review Job Design (Cetak F4)](/doc/checklist-kebutuhan-review-job-design-cetak-f4-fddWiJL1JT). Berkas tidak lengkap = job ditahan, tidak boleh masuk CTP.
2. **Semua temuan jadi Pin Masalah** dengan kategori + severity (CRITICAL/MAJOR/MINOR), bukan catatan di chat atau WhatsApp.
3. **11 kategori masalah di atas dijadikan tag tetap** di [Problem](/doc/problem-h4nIlfLzzC), lalu direkap bulanan per kategori agar KPI divisi tidak lagi terdistorsi oleh bottleneck tahap pasca-desain.
4. **Semua revisi bernomor dan me-reset timer**, sehingga penyebab "stuck karena perubahan" terukur, bukan delay tersembunyi.
5. **SLA customer 2x24 jam** dengan reminder otomatis untuk ACC AW, dan **eskalasi otomatis** untuk proyek tertahan lebih dari 5 hari di stage Finishing dan Antri Kirim.
6. **Wajibkan kelengkapan brief dari Account Executive** sebelum file diserahkan ke designer, agar tahap File In → Progress AW tidak lagi memakan 2.4 hari.


---

*Kontributor: alfaniaputri15@gmail.com · Basis data: Laporan Analisis KPI Divisi Design periode 2026-10-01 s/d 2026-12-11*

*Diperbarui oleh:* `*alfaniaputri15@gmail.com*` · Revisi kompensasi lidah lem 0,5–1 mm oleh `*dio@primaprint.co.id*`


---

## G. Masalah Serah Terima Film ke Vendor (Asia)

### 12. Setelah layout & review final, film (pisau, spot UV, hotprint, finishing lain) lupa tidak dikirim ke Asia sehingga baru dibuat saat akan masuk finishing

**Akar masalah:** pengiriman film ke vendor Asia bukan bagian dari checklist serah terima. Tahap 7 di [SOP Workflow & Manual Teknis Divisi Prepress](/doc/sop-workflow-manual-teknis-divisi-prepress-zH3bZWf82X) hanya mengatur lempar file ke CTP internal; film pisau/finishing disebut sebagai kelengkapan berkas tapi tidak ada bukti "sudah terkirim ke Asia". Tidak ada satu titik yang memaksa pengecekan, sehingga film baru dibuat saat finishing sudah menunggu — waktu tunggu vendor sepenuhnya masuk ke jalur kritis.

**Solusi:**

* **Pisahkan dua jalur serah terima dan catat keduanya:** Jalur 1 = PDF siap RIP ke CTP internal (sudah ada). Jalur 2 = **Film Non-Cetak ke Asia** (pisau plong, spot UV, hotprint, emboss, drip-off, varnish). Keduanya wajib punya timestamp sendiri.
* **Gate keras di Checklist Akhir:** tambahkan poin "Film finishing sudah dikirim ke Asia" dengan isian nama penerima, jam kirim, dan nomor resi/link transfer. Jika belum terisi, job **tidak boleh masuk antrean Finishing**. Form F4 pada [Checklist Kebutuhan Review Job Design (Cetak F4)](/doc/checklist-kebutuhan-review-job-design-cetak-f4-fddWiJL1JT) sudah jadi tempatnya.
* **Kirim film bersamaan dengan lempar CTP, bukan setelahnya.** Film pisau tidak menunggu hasil cetak — file pisau sudah final di Review 2 (sebelum Step & Repeat). Aturan: film pisau dikirim di hari yang sama dengan lempar CTP.
* **Namai file film dengan format baku:** `NoJob_NamaProduk_JenisFilm_Versi` (contoh: `15720_DusKopi_Pisau_R1`). Vendor tidak perlu menebak; salah kirim/versi lama terhindar.
* **ACC film sebelum kirim, bukan sesudah:** film Hotprint & Emboss ACC ke Pak Yudi, film Pisau Plong ACC ke Pak Bambang. Kirim ke Asia hanya setelah ACC tercatat. Ini mencegah revisi pisau bolak-balik ke vendor.
* **Satu folder antrean bersama:** folder `_FILM_TO_ASIA` berisi semua film siap kirim per job, dengan file log `terkirim.csv`. Sisa file di folder = film yang belum terkirim. Ini kontrol visual paling murah.
* **Notifikasi otomatis:** job yang statusnya "Lempar CTP" lebih dari 1 hari kerja tapi belum ada entri kirim film → alert ke PPIC Prepress dan Kepala Prepress.

**Ide tambahan (pencegahan & percepatan):**


1. **Kirim film lebih awal untuk repeat order.** Untuk job dengan pisau yang sudah ada (Jalur E / repeat), tidak perlu kirim ulang — cukup konfirmasi ke Asia bahwa pisau lama dipakai, dengan nomor pisau dan tanggal terakhir dipakai. Hemat 1–3 hari.
2. **Simpan master film pisau di library internal.** Setiap pisau baru yang sudah ACC diarsipkan (DXF + PDF 1:1 + nama pisau + nomor job pertama). Berlaku sebagai aset reusable, bukan dibuat ulang tiap order.
3. **Batch harian ke Asia, bukan kirim satuan.** Satu pengiriman per hari pukul tetap (misal 15.00) berisi semua film siap. Mengurangi beban koordinasi dan menghindari "lupa kirim satu file".
4. **Titik kontrol tunggal (single owner).** Tunjuk satu orang PPIC Prepress sebagai pemegang tanggung jawab "film keluar", bukan tersebar ke tiap designer. Satu nama = satu tanggung jawab.
5. **Ukur sebagai KPI baru:** "Film Delivery Lead Time" (jam dari Lempar CTP → film terkirim ke Asia), target ≤ 1 hari kerja. Masukkan ke dashboard KPI bulanan agar terlihat, karena bottleneck pasca-desain seperti Antri Kirim dan Finishing Lain-lain sudah terbukti jadi penyumbang durasi terbesar [1].
6. **Uji sebab sebelum menambah aturan:** rekap 3 bulan terakhir berapa job yang film finishingnya dibuat mendadak. Jika mayoritas kasus berasal dari perubahan diecut/finishing setelah ACC (masalah no. 3), perbaikan sebenarnya ada di pembekuan spesifikasi, bukan di pengiriman film.


---

*Kontributor: alfaniaputri15@gmail.com · Basis data: Laporan Analisis KPI Divisi Design periode 2026-10-01 s/d 2026-12-11*

*Diperbarui oleh:* `*alfaniaputri15@gmail.com*`


---

## Dokumen Terkait

* [Panduan Penggunaan Aplikasi QCPrepress Studio](/doc/panduan-penggunaan-aplikasi-qcprepress-studio-8dsYrZ7TbQ)
* [Problem](/doc/problem-h4nIlfLzzC)
* [SOP Workflow & Manual Teknis Divisi Prepress](/doc/sop-workflow-manual-teknis-divisi-prepress-zH3bZWf82X)

*Diperbarui oleh:* `*dio@primaprint.co.id*`

---

## Notulensi Rapat Design 2026-12-09
* **Link:** https://kb.primaprint.co.id/doc/2026-12-09-PxdradWvRe
* **Last Updated:** 2026-12-09

# Notulensi Meeting Design — 9 Desember 2026

**Tanggal:** Rabu, 9 Desember 2026, 14.42 WIB

## Ringkasan Eksekutif

Tata kelola Knowledge Base & Open WebUI (*Second Brain*) ditetapkan: hanya kepala divisi yang boleh membuat folder, maksimal 1 level, nama project di Open WebUI wajib disamakan dengan nama folder KB. Database aset motif sudah dirapikan/dinomori dan dikelompokkan menjadi 4 kategori (Abstrak, Circle, Poligon, Simetris). Tim Design diwajibkan menguji coba preview 3D packaging (tanpa Pacdora) langsung ke customer selama 1 minggu sebelum membangun sistem sendiri dengan tim IT. Form revisi customer tetap dipersuasi ke Google Sheets, didampingi uji coba otomasi AI. SOP onboarding akan dipecah per topik dan file lama di Drive/NAS dirapikan menjelang akhir tahun.

## Poin Pembahasan Utama

### 1. Tata Kelola Knowledge Base & Open WebUI (*Second Brain*)

* **Akses & Struktur:** Hanya kepala divisi yang berhak membuat folder di Knowledge Base; staf lain mengisi konten. Struktur folder **maksimal 1 level** (tanpa subfolder bertingkat) agar tetap ringkas.
* **Sinkronisasi Project:** Nama project di Open WebUI harus disamakan dengan nama folder di Knowledge Base (misalnya: *Problem*, *Tools*, *SOP*). Setiap hasil eksplorasi (uji coba *vectorizer* AI, *image generation*, solusi masalah kerja) langsung diringkas dan disimpan ke project terkait.
* **Catatan Penggunaan AI:** Boleh memanfaatkan AI untuk menyusun/merapikan SOP, tetapi hasilnya wajib diarahkan dan diverifikasi ulang karena AI berpotensi berhalusinasi.

### 2. Update Aset Motif & Preview 3D Packaging

* **Database Aset Motif:** Sudah dirapikan, dinomori, dan dikelompokkan menjadi 4 kategori: **Abstrak**, **Circle**, **Poligon**, **Simetris**. Setelah terkumpul semua, akan dibuatkan katalog.
* **Preview 3D Packaging:** Sebelum membangun sistem/aplikasi sendiri bersama tim IT, tim harus **menguji coba langsung ke customer** selama 1 minggu ini dengan mengirimkan preview 3D (tanpa Pacdora) untuk memvalidasi apakah customer mau beralih dari *dummy* cetak digital. Jika tools berbayar seperti Groupy (Rp50 rb) sudah memadai dan cepat, cukup gunakan itu.

### 3. Alternatif Form Revisi Customer

* Muncul ide menggunakan AI untuk membaca screenshot revisi dari grup WA lalu memasukkannya ke Google Sheets, dengan risiko customer enggan mengecek dua tempat.
* **Keputusan:** Uji coba kedua pendekatan, namun tetap utamakan persuasi ke customer (bersama Sales) agar bersedia memakai Google Sheets demi kerapian histori revisi.

### 4. Dokumentasi *Onboarding* & Pembersihan File

* Menanggapi kendala pembelajaran alur produksi buku (*step & repeat*, *layouting*, hingga *proofing* CTP), SOP akan dipecah per topik lebih detail (disertai gambar alur dan istilah teknis, seperti detail *bevel* rokok) sebagai materi *onboarding* di Knowledge Base.
* Menjelang akhir tahun, file desain di Google Drive dan komputer NAS akan dirapikan dan file lama (seperti kalender 2024/2025) akan dibersihkan.

## Action Items & Tindak Lanjut

| Tugas | Tenggat / Arahan |
|:------|:-----------------|
| Buat struktur folder 1 level di Knowledge Base (*Problem*, *Tools*, *SOP*, dll.) dan samakan dengan nama project di Open WebUI | Berlaku untuk semua divisi |
| Kirim & uji coba preview 3D packaging berisi desain asli ke customer (termasuk rokok/packaging lain), catat responsnya | PR minggu ini; bahan evaluasi minggu depan sebelum tahap coding |
| Minta akses *read-only* (folder & email) ke Fahrul untuk Open WebUI | Untuk analisis pembersihan file lama & pelabelan email |
| Susun dokumentasi SOP/*onboarding* lebih detail per bagian (dengan gambar alur & istilah teknis) | Sebelum akhir tahun |
| Rapikan file lama di Google Drive & NAS (kalender 2024/2025, dll.) | Sebelum akhir tahun |

## Dokumen Terkait

* [Notulensi Rapat Design](/doc/notulensi-rapat-design-8XD0O7gfcU)
* [2026-11-03](/doc/2026-11-03-NN3Qd1zxcu)
* [2026-10-27](/doc/2026-10-27-Opmtsfl9hJ)
* [2026-10-20](/doc/2026-10-20-IDchDKQoiq)

*Kontributor:* `*dio@primaprint.co.id*`

