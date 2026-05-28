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
│   ├── Filter (Tipe, Kategori, Rentang Tanggal, Pencarian)
│   ├── Daftar Transaksi (Tabel Paginasi)
│   ├── Tambah Transaksi → form.html
│   ├── Edit Transaksi   → form.html?id={id}
│   └── Hapus Transaksi  (Modal Konfirmasi)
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

    CATEGORY {
        int    id    PK
        string name
        string type  "income | expense"
        string color "hex color"
    }

    TRANSACTION {
        int     id          PK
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
        int     categoryId FK
        string  month      "YYYY-MM"
        decimal amount
    }

    USER      ||--o{ TRANSACTION : "creates"
    CATEGORY  ||--o{ TRANSACTION : "classifies"
    CATEGORY  ||--o{ BUDGET      : "has budget"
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
    G --> I[[Halaman Kategori]]
    G --> J[[Halaman Anggaran]]
    G --> K[[Halaman Laporan]]

    H --> H1[Filter & Cari]
    H --> H2[Tambah Transaksi] --> H2a[Form + Validasi] --> H2b[(localStorage)]
    H --> H3[Edit Transaksi]   --> H2a
    H --> H4[Hapus Transaksi]  --> H4a{Konfirmasi?} -->|✅| H2b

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

| No  | File                      | Judul              | Milestone |
| --- | ------------------------- | ------------------ | --------- |
| 1   | `index.html`              | Halaman Login      | 3         |
| 2   | `pages/dashboard.html`    | Dashboard Utama    | 3         |
| 3   | `pages/transactions.html` | Daftar Transaksi   | 3         |
| 4   | `pages/form.html`         | Form Tambah/Edit   | 3         |
| 5   | `pages/reports.html`      | Laporan Keuangan   | 3         |
| 6   | `pages/categories.html`   | Manajemen Kategori | 3         |
| 7   | `pages/budget.html`       | Anggaran (Budget)  | 3         |

### 5.2 Komponen Reusable

| Komponen               | Deskripsi                                                                     |
| ---------------------- | ----------------------------------------------------------------------------- |
| **Sidebar**            | Fixed nav, injected via `sidebar.js`, active state per halaman, toggle mobile |
| **Top Header**         | Sticky header, toggle mobile, tanggal, avatar user                            |
| **Stat Card**          | Icon + label + nilai + perubahan, animasi fade-in-up                          |
| **Data Table**         | Header sticky, row hover, responsif dengan horizontal scroll                  |
| **Modal**              | Backdrop blur, konfirmasi hapus + form dialog                                 |
| **Toast Notification** | Muncul kanan bawah, auto dismiss 3 detik                                      |
| **Badge**              | Pill badge untuk income (hijau) / expense (merah)                             |
| **Progress Bar**       | Budget progress dengan warna dinamis                                          |
| **Form Validation**    | JS inline validation, pesan error per field                                   |
| **Chart.js Charts**    | Line (tren), Doughnut (komposisi), Bar (perbandingan)                         |

---

## 6. Teknologi & Library

| Library     | Versi | Sumber       | Fungsi                        |
| ----------- | ----- | ------------ | ----------------------------- |
| TailwindCSS | 3.x   | CDN          | Utility-first CSS framework   |
| Chart.js    | 4.x   | CDN          | Visualisasi grafik interaktif |
| Inter Font  | —     | Google Fonts | Tipografi utama               |
| Heroicons   | —     | Inline SVG   | Ikon antarmuka                |

---

## 7. Design System

### 7.1 Palet Warna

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

### 7.2 Tipografi

| Style     | Size            | Weight       | Tailwind                  |
| --------- | --------------- | ------------ | ------------------------- |
| Heading 1 | 1.5rem / 24px   | 700 Bold     | `text-2xl font-bold`      |
| Heading 2 | 1.25rem / 20px  | 600 SemiBold | `text-xl font-semibold`   |
| Heading 3 | 1rem / 16px     | 600 SemiBold | `text-base font-semibold` |
| Body      | 0.875rem / 14px | 400 Regular  | `text-sm`                 |
| Caption   | 0.75rem / 12px  | 400 Regular  | `text-xs`                 |

### 7.3 Spacing & Radius

- **Grid gap**: `gap-4` (16px) atau `gap-6` (24px)
- **Card padding**: `p-5` (20px) atau `p-6` (24px)
- **Card radius**: `rounded-2xl` (16px)
- **Button radius**: `rounded-xl` (12px)
- **Input radius**: `rounded-xl` (12px)

---

## 8. Struktur Folder

```
finance-tracking/
├── docs/
│   └── perancangan.md          ← Milestone 1 (dokumen ini)
├── assets/
│   ├── css/
│   │   └── style.css           ← Custom CSS (extends Tailwind)
│   ├── js/
│   │   ├── mock-data.js        ← Data layer (localStorage CRUD)
│   │   └── sidebar.js          ← Sidebar component
│   └── img/                    ← Aset gambar (placeholder)
├── pages/
│   ├── dashboard.html          ← Milestone 3
│   ├── transactions.html       ← Milestone 3
│   ├── form.html               ← Milestone 3
│   ├── reports.html            ← Milestone 3
│   ├── categories.html         ← Milestone 3
│   └── budget.html             ← Milestone 3
└── index.html                  ← Halaman Login
```

---

## 9. Link Desain

> Desain dibuat menggunakan metode **Code-First → Design Documentation**:
> Karena implementasi kode (HTML/CSS/JS) telah selesai terlebih dahulu, desain Figma
> dihasilkan dengan mengimpor halaman via plugin **"HTML to Figma" (Builder.io)**
> dan screenshot halaman yang berjalan di browser.

### Cara Membuat Link Figma dari Proyek Ini:

1. Buka halaman HTML di browser (gunakan Live Server di VS Code)
2. Di Figma → Plugin → **HTML to Figma** by Builder.io → masukkan URL halaman
3. Atau: Screenshot setiap halaman → Import ke Figma Frame (1440×900)
4. Publish → Share → salin link publik → tempel di bawah

---

- **🎨 Figma Design**: `https://www.figma.com/design/WuIf5jDNotYehpCclRJ6tm/FinTreck?node-id=3-3165&t=jLlwn15hparC35vu-1`
- **💻 Repository GitHub**: `[Tempel link GitHub setelah push]`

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

---

## 10. Kelompok - 6

| Nama              | NIM          |
| ----------------- | ------------ |
| Marcela Hutahuruk | —            |
| Muchyi Utama      | 231011450337 |
| Nur Raihan        | 231011450549 |
| Wisfie Syahbani   | 231011450603 |

---

_Dokumen dibuat untuk keperluan Tugas Kelompok — Mata Kuliah Pemrograman Web — Semester 5_
