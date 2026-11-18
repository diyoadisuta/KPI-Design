# DOKUMEN STANDAR OPERASIONAL PROSEDUR (SOP) & ALUR KERJA (WORKFLOW)
## DIVISI DESAIN & LAYOUT PREPRESS (PRA-CTP)

**Versi:** 2.0 (Fokus Divisi Desain & Layout)  
**Ruang Lingkup Operasional:** Mulai dari **File In** (Penerimaan Bahan/Brief) hingga **Lempar File ke CTP** (Serah Terima File Siap Ekspos). *Eksekusi mesin CTP dan ruang cetak berada di luar lingkup divisi ini.*  
**Standar SLA / KPI Utama:** Rata-rata total waktu pengerjaan **12 Hari Kerja** (*File In* s/d *Lempar File ke CTP*).

---

## 1. Batasan Ruang Lingkup & Tanggung Jawab Divisi

Divisi Desain & Layout Prepress bertanggung jawab penuh atas kesiapan visual, akurasi struktur pisau/lipatan, pembuktian warna/bentuk (*Dummy/Digital Proof*), hingga penataan tata letak cetak (*Layouting*) sebelum diserahkan ke Divisi CTP.

* **Titik Mulai (Start Trigger):** **File In** — Saat file mentah/desain awal, sampel fisik, serta SPK/Brief lengkap diterima dari Marketing/PPIC/Klien.
* **Titik Akhir (Stop Trigger):** **Lempar File ke CTP** — Saat file *layout* final yang sudah lolos *Review* (QC Internal) masuk ke *folder* serah terima Divisi CTP tanpa ada penolakan teknis.
* **Di Luar Tanggung Jawab Divisi:** Antrean *Shooter* CTP, eksposur laser plat fisik, *developing* plat, dan kalibrasi mesin cetak di *pressroom* (dikelola oleh Divisi CTP & Produksi).

---

## 2. Alur Kerja Standar (Standard Master Workflow)

Untuk pekerjaan reguler (pesanan baru/standar), alur kerja berjalan melewati 7 tahapan berurutan berikut:

```
[1. FILE IN] ──► [2. AW (Artwork)] ──► [3. ACC AW] ──► [4. ACC DUMMY / DIGITAL]
                                                                 │
    ┌────────────────────────────────────────────────────────────┘
    ▼
[5. LAYOUT]  ──► [6. REVIEW (QC)]  ──► [7. LEMPAR FILE KE CTP] (Selesai / Stop KPI)
```

### Detail Tahapan Operasional Standar:

#### Tahap 1: File In (Penerimaan & Verifikasi Awal)
1. Menerima paket kerja dari Marketing/Admin/PPIC yang berisi: Brief/SPK, file sumber (AI/PDF/CDR/PSD), atau acuan sampel fisik.
2. **Pengecekan Kelengkapan (Preflight Awal):**
   * Dimensi ukuran jadi, jenis bahan kertas, dan spesifikasi *finishing* (pond/lipat/lem/varnish/spot UV).
   * Kelengkapan *font* (atau harus sudah *create outline*), *link image* beresolusi cukup (minimal 300 dpi), dan acuan warna (CMYK / kode Pantone).
3. **Pencatatan KPI:** Waktu **File In** dicatat pada *logsheet/tracker* sebagai **Hari ke-0 (Start Timer KPI)**. Jika bahan belum lengkap, status ditahan (*Hold*) dan belum dihitung sebagai beban keterlambatan Desain.

#### Tahap 2: AW (Pembuatan / Penyesuaian Artwork 1-Up)
1. Desainer mengolah atau merapikan desain menjadi format **Artwork (AW) 1-up** siap cetak sesuai struktur pisau (*die-line*) atau ukuran bersih.
2. Menambahkan *bleed* standar, mengatur pemisahan *layer* (CMYK, *Spot Color*, *Die-cut*, *Varnish/Emboss*), serta memastikan teks hitam kecil berstatus *overprint*.
3. Menghasilkan file *preview* (PDF/JPEG berwatermark spesifikasi) untuk diajukan ke klien/Marketing.

#### Tahap 3: ACC AW (Persetujuan Artwork)
1. Mengirimkan *preview* AW 1-up kepada Marketing/Klien untuk diperiksa (teks, warna visual, ukuran, posisi elemen, dan tanda pisau).
2. Jika ada **Revisi AW**, file dikembalikan ke Tahap 2 untuk diperbaiki hingga mendapatkan tanda tangan atau konfirmasi resmi **ACC AW**.

#### Tahap 4: ACC Dummy / Digital (Proofing Fisik)
1. Setelah AW disetujui (atau sesuai jalur khusus), tim mencetak **Digital Proof** (acuan warna) dan/atau merakit **Dummy Fisik** (acuan bentuk konstruksi kotak/lipatan buku).
2. Dummy/Digital Proof diserahkan untuk divalidasi oleh Klien/Marketing/QC.
3. Tahap ini dinyatakan selesai setelah fisik *dummy* atau cetakan *digital* ditandatangani (**ACC Dummy / Digital**).

#### Tahap 5: Layout (Penataan Cetak / Montase)
Setelah *approval* dikantongi, operator melakukan penataan ke ukuran lembar cetak (*plano*/plat) menggunakan metode yang sesuai dengan jenis pekerjaan:
1. **Metode Step & Repeat / Nesting Otomatis:** Menggunakan perangkat lunak khusus (seperti *Kodak Pandora / Arden* untuk *packaging* & label, atau *Kodak Preps* untuk buku/majalah/kalender) agar presisi dan hemat bahan.
2. **Metode Layout Manual:** Penataan manual di perangkat lunak grafis (misal: Adobe Illustrator) untuk kasus khusus seperti kombinasi berbagai bentuk desain (*ganging/kombinasi*), penyesuaian pisau pond eksisting yang tidak standar, atau tata letak kustom.
3. **Penerapan Tanda Cetak (Mark System):** Memasang *Color Bar*, *Crop Mark* (tanda potong), *Register Mark*, *Fold Mark*, serta keterangan identitas SPK/plat di area pinggir kertas (*gripper* & *margin* mesin cetak).

#### Tahap 6: Review (Quality Control Internal Sebelum CTP)
Sebelum file dilempar ke Divisi CTP, *Leader* / Rekan Pemeriksa wajib melakukan **Review (Cross-Check)** dengan daftar periksa berikut:
* [ ] Apakah file yang di-*layout* adalah versi terakhir yang sudah **ACC AW & ACC Dummy**?
* [ ] Apakah ukuran kertas, margin *gripper* mesin, dan jarak antar pisau (*gutter/bleed*) sudah benar?
* [ ] Apakah jumlah separasi warna (CMYK + Spot) sudah tepat dan tidak ada *spot color* ganda yang salah ketik?
* [ ] Apakah *layer non-cetak* (garis pisau *die-line*, panduan lipat, catatan ukuran) sudah dipisahkan/dimatikan agar tidak ikut terekam ke plat cetak?
* [ ] Apakah orientasi bolak-balik (*front-to-back* / balik kertas) sudah presisi?

#### Tahap 7: Lempar File ke CTP (Handover)
1. File *layout* yang telah lulus **Review** diekspor ke format standar serah terima (PDF Siap RIP / Paket File Final) dan dimasukkan ke *folder* antrean Divisi CTP.
2. Mengisi catatan serah terima (Nama Job, No. SPK, Ukuran Plat/Mesin, Jumlah Warna, Jam & Tanggal Serah Terima).
3. **Pencatatan KPI:** Waktu saat file masuk ke Divisi CTP dicatat sebagai **Titik Akhir (Stop Timer KPI)**.

---

## 3. Matriks Alur Pengecualian (Exception Workflows)

Dalam praktiknya, tidak semua pekerjaan melewati 7 tahapan secara penuh. Berikut adalah aturan main untuk **6 Jalur Pengecualian** yang diakui dalam operasional:

| Kode Jalur | Kondisi / Kasus Khusus | Urutan Alur Kerja (Workflow Path) | Ketentuan Operasional & Mitigasi |
| :--- | :--- | :--- | :--- |
| **JALUR A**<br>*(Standar)* | Order Baru Normal | `File In` $\rightarrow$ `AW` $\rightarrow$ `ACC AW` $\rightarrow$ `ACC Dummy/Digital` $\rightarrow$ `Layout` $\rightarrow$ `Review` $\rightarrow$ `Lempar CTP` | Alur lengkap sesuai prosedur standar (SLA acuan ~12 hari). |
| **JALUR B**<br>*(Tanpa Dummy / Digital)* | Order cepat (*urgent*), desain sederhana, atau klien menolak pembuatan *dummy* | `File In` $\rightarrow$ `AW` $\rightarrow$ `ACC AW` $\rightarrow$ `Layout` $\rightarrow$ `Review` $\rightarrow$ `Lempar CTP` | Wajib ada bukti tertulis **ACC AW** dan konfirmasi bahwa cetak mengacu pada *file digital* (tanpa komplain warna/bentuk fisik *dummy*). |
| **JALUR C**<br>*(Tanpa AW, Minta Digital Dulu)* | File dari klien sudah siap (1-up final), tapi klien ingin lihat hasil cetak *digital/dummy* sebelum naik cetak | `File In` $\rightarrow$ `ACC Dummy/Digital` $\rightarrow$ `Layout` $\rightarrow$ `Review` $\rightarrow$ `Lempar CTP` | Saat *File In*, tim hanya melakukan *preflight* cepat lalu langsung cetak *digital/dummy*. Jika saat *dummy* ada koreksi warna/ukuran, baru masuk ke proses revisi AW. |
| **JALUR D**<br>*(Tanpa AW, Langsung Layout)* | File 1-up dari klien sudah *final/print-ready* & sudah ACC sebelumnya, tidak perlu *dummy* | `File In` $\rightarrow$ `Layout` $\rightarrow$ `Review` $\rightarrow$ `Lempar CTP` | Fokus utama pada kecepatan penataan (*Layout*) dan ketelitian saat *Review* (pastikan *bleed* dan *overprint* file klien aman). |
| **JALUR E**<br>*(Re-Layout: Layout Lama ke Baru)* | *Repeat order* dengan desain yang sama, namun pindah mesin cetak, ganti ukuran kertas, atau ganti jumlah *up* (pisau baru) | `File In (Data Lama)` $\rightarrow$ `Layout (Ubah ke Baru)` $\rightarrow$ `Review` $\rightarrow$ `Lempar CTP` | Mengambil file AW terakhir yang sudah ter-ACC dari arsip, lalu membongkar *layout* lama dan menyusunnya ke spesifikasi *layout* baru. |
| **JALUR F**<br>*(Layout Manual vs Step & Repeat)* | Pekerjaan kombinasi banyak item (*ganging*) atau bentuk pisau *interlock* khusus | Berlaku di **Tahap 5 (Layout)** pada jalur mana pun | Operator menentukan apakah dieksekusi via **Step & Repeat otomatis** (Pandora/Preps) atau **Layout Manual** (Illustrator). *Review* pada Layout Manual wajib memeriksa jarak antar item secara ekstra ketat. |

---

## 4. Aturan Perhitungan KPI & Standar Waktu (SLA 12 Hari)

KPI Divisi Desain & Layout diukur secara sederhana dan transparan menggunakan rumus:

$$\text{Total Lead Time KPI} = \text{Tanggal Lempar File ke CTP} - \text{Tanggal File In}$$

### A. Distribusi Standar Waktu (Rata-Rata 12 Hari Kerja)
Sebagai acuan kontrol harian pada alur standar (Jalur A), alokasi waktu rata-rata 12 hari kerja dibagi ke dalam fase berikut:

| Fase Tahapan | Estimasi Alokasi Waktu | Penanggung Jawab Utama | Keterangan |
| :--- | :---: | :--- | :--- |
| **1. File In & Pengerjaan AW Awal** | **2 – 3 Hari** | Tim Desain | Olah desain 1-up, pisau, dan persiapan *preview* pertama. |
| **2. Proses Revisi & ACC AW** | **3 – 4 Hari** | Marketing / Klien & Desain | Siklus kirim *preview*, revisi desain, hingga turun **ACC AW**. |
| **3. Pembuatan & ACC Dummy / Digital** | **2 – 3 Hari** | Tim Dummy / Desain & Klien | Cetak *digital*, rakit *dummy*, pengiriman, hingga **ACC Dummy**. |
| **4. Layout (Manual / Step & Repeat)** | **1 – 2 Hari** | Operator Layout | Penataan ke ukuran plat/plano dan pemasangan *mark*. |
| **5. Review (QC) & Lempar File ke CTP** | **0.5 – 1 Hari** | Leader / QC & Operator | Pemeriksaan silang (*review*) dan transfer ke folder CTP. |
| **TOTAL RATA-RATA** | **12 Hari Kerja** | **Divisi Desain & Layout** | **Target SLA Maksimal dari File In s/d Lempar CTP** |

*(Catatan: Untuk Jalur Pengecualian seperti Jalur D atau E yang tidak melewati proses AW dan Dummy, target waktu penyelesaian otomatis lebih singkat, berkisar antara **1 – 3 Hari Kerja**).*

### B. Indikator Penilaian KPI Divisi
1. **On-Time Delivery (Ketepatan Waktu $\le 12$ Hari):**
   * Persentase pekerjaan yang berhasil dilempar ke CTP dalam rentang waktu $\le 12$ hari kerja sejak *File In*.
2. **Aturan Jeda Waktu Tunggu (Hold / Freeze Time):**
   * Apabila keterlambatan murni disebabkan oleh klien/Marketing yang menahan konfirmasi **ACC AW** atau **ACC Dummy** melebihi batas wajar (misal $> 5$ hari tanpa kabar), maka tanggal *hold* wajib dicatat di tabel *monitoring* sebagai faktor pengurang (eksklusi) beban keterlambatan tim Desain.
3. **Zero Reject dari Divisi CTP (Akurasi Tahap Review):**
   * File yang sudah berstatus **Lempar ke CTP** tidak boleh dikembalikan (*reject*) karena kesalahan internal (seperti salah ukuran plat, *layer* pisau belum mati, *bleed* kurang, atau salah versi ACC). Jika terjadi *re-layout* akibat kesalahan internal, maka waktu perbaikan tetap memotong skor KPI.

---

## 5. Format Tabel Monitoring Harian (Acuan Spreadsheet)

Untuk memudahkan pelacakan KPI dari *File In* sampai *Lempar CTP*, pencatatan di *Spreadsheet* menggunakan kolom standar berikut:

| No. SPK / Job | Nama Produk & Klien | Jalur Workflow (A/B/C/D/E) | Metode Layout (Manual / S&R) | Tgl File In (Start) | Tgl Selesai AW | Tgl ACC AW | Tgl ACC Dummy / Digital | Tgl Layout & Review | Tgl Lempar ke CTP (End) | Total Hari Kerja | Status KPI ($\le 12$ Hari) | Catatan / Kendala |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| *001/XI/26* | *Box Kosmetik X* | *Jalur A (Normal)* | *Step & Repeat* | *02 Nov* | *04 Nov* | *07 Nov* | *11 Nov* | *12 Nov* | *13 Nov* | *10 Hari* | *TERCAPAI* | *Lancar* |
| *002/XI/26* | *Label Botol Y* | *Jalur B (No Dummy)* | *Manual* | *03 Nov* | *04 Nov* | *06 Nov* | *-* | *07 Nov* | *07 Nov* | *4 Hari* | *TERCAPAI* | *Tanpa Dummy* |
| *003/XI/26* | *Innerbox Z* | *Jalur E (Ubah Layout)* | *Step & Repeat* | *05 Nov* | *-* | *-* | *-* | *06 Nov* | *06 Nov* | *1 Hari* | *TERCAPAI* | *Pindah mesin cetak* |
