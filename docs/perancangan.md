# PERANCANGAN SISTEM

## Aplikasi Manajemen Keuangan — FinTrack

### Kelompok 6 | Pemrograman Web | Semester 5 | 2026

---

## 1. Identitas Proyek

| Atribut        | Detail                                              |
| -------------- | --------------------------------------------------- |
| Nama Aplikasi  | **FinTrack** — Aplikasi Manajemen Keuangan          |
| Tema Visual    | Material Design + Blue Color Scheme                 |
| Teknologi      | HTML5, CSS3 (TailwindCSS CDN), JavaScript (Vanilla) |
| Data Storage   | `localStorage` — Mock Data (Client-Side Only)       |
| Library Grafik | Chart.js v4 (CDN)                                   |
| Tipografi      | Inter — Google Fonts                                |

---

## 2. Hirarki Menu (Navigasi Sidebar)

```
FinTrack Admin Panel
├── 🏠 Dashboard
│   ├── Kartu Ringkasan (Pemasukan, Pengeluaran, Saldo, Jumlah Transaksi)
│   ├── Grafik Tren Bulanan (Line Chart — 6 Bulan)
│   ├── Grafik Komposisi Pengeluaran (Doughnut Chart)
│   └── Tabel Transaksi Terbaru
│
├── 💸 Transaksi
│   ├── Filter (Tipe, Kategori, Dompet, Rentang Tanggal, Pencarian)
│   ├── Daftar Transaksi (Tabel Paginasi)
│   ├── Tambah Transaksi → form.html
│   ├── Edit Transaksi   → form.html?id={id}
│   └── Hapus Transaksi  (Modal Konfirmasi)
│
├── 👛 Dompet
│   ├── Total Saldo Keseluruhan (Summary Card)
│   ├── Daftar Dompet (Grid Card Visual)
│   ├── Tambah / Edit / Hapus Dompet
│   └── Transfer Antar Dompet (Modal Form)
│       ├── Pilih Dompet Asal
│       ├── Pilih Dompet Tujuan
│       ├── Masukkan Jumlah Transfer
│       ├── Pilih Tanggal
│       └── Catatan Transfer (opsional)
│
├── 🏷️ Kategori
│   ├── Daftar Kategori (Pemasukan & Pengeluaran)
│   ├── Tambah Kategori (Modal Form)
│   └── Edit / Hapus Kategori
│
├── 💰 Anggaran (Budget)
│   ├── Pilih Bulan
│   ├── Kartu Anggaran vs Realisasi per Kategori
│   ├── Grafik Horizontal Bar (Budget vs Actual)
│   └── Tambah / Edit Anggaran
│
└── 📊 Laporan
    ├── Filter Rentang Tanggal
    ├── Ringkasan Statistik
    ├── Grafik Batang Bulanan
    ├── Tabel Breakdown Kategori
    ├── Daftar Transaksi Periode
    └── Cetak / Export
```

---

## 3. Diagram ER (Entity Relationship) — Mermaid.js

```mermaid
erDiagram
    USER {
        int    id        PK
        string username
        string password
        string name
        string email
    }

    WALLET {
        int     id             PK
        int     userId         FK
        string  name
        decimal initialBalance
        string  color          "hex color"
    }

    CATEGORY {
        int    id    PK
        string name
        string type  "income | expense"
        string color "hex color"
    }

    TRANSACTION {
        int     id          PK
        int     userId      FK
        int     walletId    FK
        date    date
        string  description
        decimal amount
        string  type        "income | expense"
        int     categoryId  FK
        string  note
        string  createdAt
    }

    BUDGET {
        int     id         PK
        int     userId     FK
        int     categoryId FK
        string  month      "YYYY-MM"
        decimal amount
    }

    USER      ||--o{ WALLET      : "memiliki"
    USER      ||--o{ TRANSACTION : "membuat"
    WALLET    ||--o{ TRANSACTION : "menyimpan"
    CATEGORY  ||--o{ TRANSACTION : "mengklasifikasikan"
    CATEGORY  ||--o{ BUDGET      : "memiliki anggaran"
```

---

## 4. User Flow Diagram — Mermaid.js

```mermaid
flowchart TD
    A([Buka Aplikasi]) --> B[Login Page]
    B --> C{Kredensial Valid?}
    C -->|❌ Gagal| D[Tampilkan Error] --> B
    C -->|✅ Berhasil| E[[Dashboard]]

    E --> F[Lihat Ringkasan]
    E --> G[Navigasi Sidebar]

    G --> H[[Halaman Transaksi]]
    G --> W[[Halaman Dompet]]
    G --> I[[Halaman Kategori]]
    G --> J[[Halaman Anggaran]]
    G --> K[[Halaman Laporan]]

    H --> H1[Filter & Cari]
    H --> H2[Tambah Transaksi] --> H2a[Form + Validasi + Pilih Dompet] --> H2b[(localStorage)]
    H --> H3[Edit Transaksi]   --> H2a
    H --> H4[Hapus Transaksi]  --> H4a{Konfirmasi?} -->|✅| H2b

    W --> W1[Lihat Total Saldo]
    W --> W2[Tambah Dompet]
    W --> W3[Edit Dompet]
    W --> W4[Hapus Dompet] --> W4a{Konfirmasi?} -->|✅| H2b
    W --> W5[Transfer Antar Dompet] --> W5a[Form Transfer + Validasi Saldo] --> W5b[(2 Transaksi: Keluar + Masuk)]

    I --> I1[Tambah Kategori]
    I --> I2[Edit Kategori]
    I --> I3[Hapus Kategori]

    J --> J1[Pilih Bulan]
    J --> J2[Set Anggaran per Kategori]
    J --> J3[Lihat Progress Budget vs Aktual]

    K --> K1[Filter Tanggal]
    K --> K2[Lihat Grafik Bulanan]
    K --> K3[Cetak Laporan]
```

---

## 5. Halaman & Komponen

### 5.1 Daftar Halaman

| No  | File                      | Judul                  | Milestone |
| --- | ------------------------- | ---------------------- | --------- |
| 1   | `index.html`              | Halaman Login          | 3         |
| 2   | `pages/dashboard.html`    | Dashboard Utama        | 3         |
| 3   | `pages/transactions.html` | Daftar Transaksi       | 3         |
| 4   | `pages/form.html`         | Form Tambah/Edit       | 3         |
| 5   | `pages/reports.html`      | Laporan Keuangan       | 3         |
| 6   | `pages/categories.html`   | Manajemen Kategori     | 3         |
| 7   | `pages/budget.html`       | Anggaran (Budget)      | 3         |
| 8   | `pages/wallets.html`      | Manajemen Dompet       | 3         |

### 5.2 Komponen Reusable

| Komponen               | Deskripsi                                                                     |
| ---------------------- | ----------------------------------------------------------------------------- |
| **Sidebar**            | Fixed nav, injected via `sidebar.js`, active state per halaman, toggle mobile |
| **Top Header**         | Sticky header, toggle mobile, tanggal, avatar user                            |
| **Stat Card**          | Icon + label + nilai + perubahan, animasi fade-in-up                          |
| **Wallet Card**        | Credit card visual, gradient warna dinamis, saldo real-time                   |
| **Data Table**         | Header sticky, row hover, responsif dengan horizontal scroll                  |
| **Modal**              | Backdrop blur, konfirmasi hapus + form dialog                                 |
| **Transfer Modal**     | Form transfer antar dompet, validasi saldo mencukupi                          |
| **Toast Notification** | Muncul kanan bawah, auto dismiss 3 detik                                      |
| **Badge**              | Pill badge untuk income (hijau) / expense (merah) / transfer (biru)           |
| **Progress Bar**       | Budget progress dengan warna dinamis                                          |
| **Form Validation**    | JS inline validation, pesan error per field                                   |
| **Chart.js Charts**    | Line (tren), Doughnut (komposisi), Bar (perbandingan)                         |

---

## 6. Fitur Transfer Antar Dompet

### 6.1 Deskripsi Fitur

Fitur Transfer Antar Dompet memungkinkan pengguna memindahkan saldo dari satu dompet ke dompet lain secara mudah. Proses transfer dicatat secara otomatis sebagai dua transaksi: satu transaksi **pengeluaran** di dompet asal (dengan kategori *Transfer Keluar*) dan satu transaksi **pemasukan** di dompet tujuan (dengan kategori *Transfer Masuk*).

### 6.2 Alur Transfer

```
[Buka Halaman Dompet] → [Klik "Transfer Saldo"]
    ↓
[Modal Transfer Terbuka]
    ↓
[Pilih Dompet Asal] → [Pilih Dompet Tujuan]
    ↓
[Isi Jumlah Transfer] → Validasi (> 0 & saldo cukup)
    ↓
[Isi Tanggal & Catatan (opsional)]
    ↓
[Klik "Kirim Transfer"]
    ↓
{Validasi Saldo Mencukupi?}
  ├── GAGAL  → Tampilkan pesan error saldo tidak cukup
  └── BERHASIL
        ├── Buat transaksi EXPENSE di Dompet Asal
        │     - Deskripsi: "Transfer ke [Nama Dompet Tujuan]"
        │     - Kategori : Transfer Keluar (dibuat otomatis jika belum ada)
        └── Buat transaksi INCOME di Dompet Tujuan
              - Deskripsi: "Transfer dari [Nama Dompet Asal]"
              - Kategori : Transfer Masuk (dibuat otomatis jika belum ada)
```

### 6.3 Validasi Transfer

| Kondisi                              | Pesan Error                                      |
| ------------------------------------ | ------------------------------------------------ |
| Dompet asal tidak dipilih            | "Dompet asal wajib dipilih"                      |
| Dompet tujuan tidak dipilih          | "Dompet tujuan wajib dipilih"                    |
| Dompet asal = Dompet tujuan          | "Dompet sumber dan tujuan tidak boleh sama"      |
| Jumlah transfer ≤ 0                  | "Jumlah transfer wajib diisi dan lebih dari 0"   |
| Saldo dompet asal tidak mencukupi    | "Saldo tidak mencukupi (Saldo: Rp X)"            |

---

## 7. Teknologi & Library

| Library     | Versi | Sumber       | Fungsi                        |
| ----------- | ----- | ------------ | ----------------------------- |
| TailwindCSS | 3.x   | CDN          | Utility-first CSS framework   |
| Chart.js    | 4.x   | CDN          | Visualisasi grafik interaktif |
| Inter Font  | —     | Google Fonts | Tipografi utama               |
| Heroicons   | —     | Inline SVG   | Ikon antarmuka                |

---

## 8. Design System

### 8.1 Palet Warna

| Token        | Hex       | Tailwind      | Penggunaan                      |
| ------------ | --------- | ------------- | ------------------------------- |
| Primary 600  | `#2563eb` | `blue-600`    | Tombol, link, highlight         |
| Primary 800  | `#1e40af` | `blue-800`    | Sidebar gradient atas           |
| Primary 900  | `#1e3a8a` | `blue-900`    | Sidebar gradient bawah          |
| Success      | `#10b981` | `emerald-500` | Pemasukan, sukses               |
| Danger       | `#ef4444` | `red-500`     | Pengeluaran, hapus, error       |
| Warning      | `#f59e0b` | `amber-500`   | Peringatan, anggaran terlampaui |
| Surface      | `#ffffff` | `white`       | Kartu, modal, input             |
| Background   | `#f1f5f9` | `slate-100`   | Halaman background              |
| Text Primary | `#1e293b` | `slate-800`   | Judul, teks penting             |
| Text Muted   | `#64748b` | `slate-500`   | Teks sekunder, label            |
| Border       | `#e2e8f0` | `slate-200`   | Garis pembatas                  |

### 8.2 Tipografi

| Style     | Size            | Weight       | Tailwind                  |
| --------- | --------------- | ------------ | ------------------------- |
| Heading 1 | 1.5rem / 24px   | 700 Bold     | `text-2xl font-bold`      |
| Heading 2 | 1.25rem / 20px  | 600 SemiBold | `text-xl font-semibold`   |
| Heading 3 | 1rem / 16px     | 600 SemiBold | `text-base font-semibold` |
| Body      | 0.875rem / 14px | 400 Regular  | `text-sm`                 |
| Caption   | 0.75rem / 12px  | 400 Regular  | `text-xs`                 |

### 8.3 Spacing & Radius

- **Grid gap**: `gap-4` (16px) atau `gap-6` (24px)
- **Card padding**: `p-5` (20px) atau `p-6` (24px)
- **Card radius**: `rounded-2xl` (16px)
- **Button radius**: `rounded-xl` (12px)
- **Input radius**: `rounded-xl` (12px)

---

## 9. Struktur Folder

```
finance-tracking/
├── docs/
│   ├── perancangan.md          ← Dokumen perancangan sistem
│   ├── perancangan.docx        ← Dokumen perancangan (format Word)
│   └── generate_docx.py        ← Script generator dokumen Word
├── assets/
│   ├── css/
│   │   └── style.css           ← Custom CSS (extends Tailwind)
│   ├── js/
│   │   ├── mock-data.js        ← Data layer (localStorage CRUD + Transfer)
│   │   └── sidebar.js          ← Sidebar component
│   └── img/                    ← Aset gambar (placeholder)
├── pages/
│   ├── dashboard.html          ← Milestone 3
│   ├── transactions.html       ← Milestone 3
│   ├── form.html               ← Milestone 3 (includes wallet selector)
│   ├── reports.html            ← Milestone 3
│   ├── categories.html         ← Milestone 3
│   ├── budget.html             ← Milestone 3
│   └── wallets.html            ← Milestone 3 (Manajemen & Transfer Dompet)
└── index.html                  ← Halaman Login
```

---

## 10. Link Desain

- **🎨 Figma Design**: `https://www.figma.com/design/WuIf5jDNotYehpCclRJ6tm/FinTreck?node-id=3-3165&t=jLlwn15hparC35vu-1`
- **💻 Repository GitHub**: `https://github.com/Wizfie/fintrack-kelompok-6.git`
- **💻 Link Web app**: `https://wizfie.github.io/fintrack-kelompok-6/`

### Halaman yang Perlu Didokumentasikan di Figma:

| Frame               | Sumber File               |
| ------------------- | ------------------------- |
| Login / Autentikasi | `index.html`              |
| Dashboard Utama     | `pages/dashboard.html`    |
| Daftar Transaksi    | `pages/transactions.html` |
| Form Tambah/Edit    | `pages/form.html`         |
| Laporan Keuangan    | `pages/reports.html`      |
| Manajemen Kategori  | `pages/categories.html`   |
| Anggaran (Budget)   | `pages/budget.html`       |
| Manajemen Dompet    | `pages/wallets.html`      |

---

## 11. Kelompok - 6

| Nama              | NIM          |
| ----------------- | ------------ |
| Marcella Hutauruk | 231011450674 |
| Muchyi Utama      | 231011450337 |
| Nur Raihan        | 231011450549 |
| Wisfie Syahbani   | 231011450603 |

---

_Dokumen dibuat untuk keperluan Tugas Kelompok — Mata Kuliah Pemrograman Web — Semester 5_
