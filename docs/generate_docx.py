"""Generate perancangan.docx from markdown content."""
from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import copy

doc = Document()

# ── Page margins ──────────────────────────────────────────────────────────────
for section in doc.sections:
    section.top_margin    = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin   = Cm(3)
    section.right_margin  = Cm(2.5)

# ── Styles helpers ─────────────────────────────────────────────────────────────
def set_font(run, bold=False, italic=False, size=11, color=None, name="Calibri"):
    run.bold   = bold
    run.italic = italic
    run.font.size = Pt(size)
    run.font.name = name
    if color:
        run.font.color.rgb = RGBColor(*color)

def shade_cell(cell, fill_hex):
    tc   = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd  = OxmlElement("w:shd")
    shd.set(qn("w:val"),   "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"),  fill_hex)
    tcPr.append(shd)

def set_cell_border(cell, **kwargs):
    """kwargs: top, bottom, left, right — each a dict {val, sz, color}."""
    tc   = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement("w:tcBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        if side in kwargs:
            attrs = kwargs[side]
            el = OxmlElement(f"w:{side}")
            el.set(qn("w:val"),   attrs.get("val",   "single"))
            el.set(qn("w:sz"),    str(attrs.get("sz", 6)))
            el.set(qn("w:space"), "0")
            el.set(qn("w:color"), attrs.get("color", "auto"))
            tcBorders.append(el)
    tcPr.append(tcBorders)

def add_styled_table(doc, headers, rows, col_widths=None):
    n_cols = len(headers)
    table  = doc.add_table(rows=1 + len(rows), cols=n_cols)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.LEFT

    # Header row
    hdr_row = table.rows[0]
    for i, h in enumerate(headers):
        cell = hdr_row.cells[i]
        shade_cell(cell, "2563EB")
        cell.paragraphs[0].clear()
        run = cell.paragraphs[0].add_run(h)
        set_font(run, bold=True, size=10, color=(255, 255, 255))
        cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Data rows
    for r_i, row_data in enumerate(rows):
        row = table.rows[r_i + 1]
        fill = "EFF6FF" if r_i % 2 == 0 else "FFFFFF"
        for c_i, cell_val in enumerate(row_data):
            cell = row.cells[c_i]
            shade_cell(cell, fill)
            cell.paragraphs[0].clear()
            run = cell.paragraphs[0].add_run(str(cell_val))
            set_font(run, size=9.5)

    # Column widths
    if col_widths:
        for col_i, w in enumerate(col_widths):
            for row in table.rows:
                row.cells[col_i].width = Inches(w)

    return table

def add_h1(doc, text):
    p = doc.add_heading(level=1)
    p.clear()
    run = p.add_run(text)
    set_font(run, bold=True, size=16, color=(30, 64, 175), name="Calibri")
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    return p

def add_h2(doc, text):
    p = doc.add_heading(level=2)
    p.clear()
    run = p.add_run(text)
    set_font(run, bold=True, size=13, color=(37, 99, 235), name="Calibri")
    return p

def add_h3(doc, text):
    p = doc.add_heading(level=3)
    p.clear()
    run = p.add_run(text)
    set_font(run, bold=True, size=11, color=(30, 58, 138), name="Calibri")
    return p

def add_body(doc, text, bold=False, italic=False):
    p = doc.add_paragraph()
    run = p.add_run(text)
    set_font(run, bold=bold, italic=italic, size=10.5)
    return p

def add_code_block(doc, lines):
    for line in lines:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.4)
        run = p.add_run(line)
        run.font.name = "Courier New"
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(30, 58, 138)

def add_separator(doc):
    p = doc.add_paragraph()
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"),  "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "2563EB")
    pBdr.append(bottom)
    pPr.append(pBdr)

# ══════════════════════════════════════════════════════════════════════════════
# COVER
# ══════════════════════════════════════════════════════════════════════════════
p_cover = doc.add_paragraph()
p_cover.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p_cover.add_run("PERANCANGAN SISTEM")
set_font(run, bold=True, size=22, color=(30, 64, 175))

p_sub = doc.add_paragraph()
p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p_sub.add_run("Aplikasi Manajemen Keuangan — FinTrack")
set_font(run, size=14, color=(37, 99, 235))

p_group = doc.add_paragraph()
p_group.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p_group.add_run("Kelompok 6  |  Pemrograman Web  |  Semester 5  |  2026")
set_font(run, size=11, italic=True, color=(100, 116, 139))

add_separator(doc)
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 1. IDENTITAS PROYEK
# ══════════════════════════════════════════════════════════════════════════════
add_h2(doc, "1. Identitas Proyek")
add_styled_table(doc,
    headers=["Atribut", "Detail"],
    rows=[
        ["Nama Aplikasi", "FinTrack — Aplikasi Manajemen Keuangan"],
        ["Tema Visual",   "Material Design + Blue Color Scheme"],
        ["Teknologi",     "HTML5, CSS3 (TailwindCSS CDN), JavaScript (Vanilla)"],
        ["Data Storage",  "localStorage — Mock Data (Client-Side Only)"],
        ["Library Grafik","Chart.js v4 (CDN)"],
        ["Tipografi",     "Inter — Google Fonts"],
    ],
    col_widths=[1.8, 4.5]
)
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 2. HIRARKI MENU
# ══════════════════════════════════════════════════════════════════════════════
add_h2(doc, "2. Hirarki Menu (Navigasi Sidebar)")
menu_lines = [
    "FinTrack Admin Panel",
    "├── Dashboard",
    "│   ├── Kartu Ringkasan (Pemasukan, Pengeluaran, Saldo, Jumlah Transaksi)",
    "│   ├── Grafik Tren Bulanan (Line Chart — 6 Bulan)",
    "│   ├── Grafik Komposisi Pengeluaran (Doughnut Chart)",
    "│   └── Tabel Transaksi Terbaru",
    "│",
    "├── Transaksi",
    "│   ├── Filter (Tipe, Kategori, Dompet, Rentang Tanggal, Pencarian)",
    "│   ├── Daftar Transaksi (Tabel Paginasi)",
    "│   ├── Tambah Transaksi → form.html",
    "│   ├── Edit Transaksi   → form.html?id={id}",
    "│   └── Hapus Transaksi  (Modal Konfirmasi)",
    "│",
    "├── Dompet",
    "│   ├── Total Saldo Keseluruhan (Summary Card)",
    "│   ├── Daftar Dompet (Grid Card Visual)",
    "│   ├── Tambah / Edit / Hapus Dompet",
    "│   └── Transfer Antar Dompet (Modal Form)",
    "│         ├── Pilih Dompet Asal",
    "│         ├── Pilih Dompet Tujuan",
    "│         ├── Masukkan Jumlah Transfer",
    "│         ├── Pilih Tanggal",
    "│         └── Catatan Transfer (opsional)",
    "│",
    "├── Kategori",
    "│   ├── Daftar Kategori (Pemasukan & Pengeluaran)",
    "│   ├── Tambah Kategori (Modal Form)",
    "│   └── Edit / Hapus Kategori",
    "│",
    "├── Anggaran (Budget)",
    "│   ├── Pilih Bulan",
    "│   ├── Kartu Anggaran vs Realisasi per Kategori",
    "│   ├── Grafik Horizontal Bar (Budget vs Actual)",
    "│   └── Tambah / Edit Anggaran",
    "│",
    "└── Laporan",
    "    ├── Filter Rentang Tanggal",
    "    ├── Ringkasan Statistik",
    "    ├── Grafik Batang Bulanan",
    "    ├── Tabel Breakdown Kategori",
    "    ├── Daftar Transaksi Periode",
    "    └── Cetak / Export",
]
add_code_block(doc, menu_lines)
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 3. DIAGRAM ER
# ══════════════════════════════════════════════════════════════════════════════
add_h2(doc, "3. Diagram ER (Entity Relationship)")
add_body(doc, "Berikut adalah entitas dan relasi antar tabel yang digunakan pada sistem FinTrack:")
doc.add_paragraph()

# Entity tables
entities = [
    ("USER",        ["id (PK)", "username", "password", "name", "email"]),
    ("WALLET",      ["id (PK)", "userId (FK)", "name", "initialBalance", "color  [hex color]"]),
    ("CATEGORY",    ["id (PK)", "name", "type  [income | expense]", "color  [hex color]"]),
    ("TRANSACTION", ["id (PK)", "userId (FK)", "walletId (FK)", "date", "description",
                     "amount", "type  [income | expense]", "categoryId (FK)", "note", "createdAt"]),
    ("BUDGET",      ["id (PK)", "userId (FK)", "categoryId (FK)", "month  [YYYY-MM]", "amount"]),
]

for ent_name, fields in entities:
    add_h3(doc, f"Entitas: {ent_name}")
    t = doc.add_table(rows=1 + len(fields), cols=2)
    t.style = "Table Grid"
    # Header
    hdr = t.rows[0]
    shade_cell(hdr.cells[0], "1E40AF")
    shade_cell(hdr.cells[1], "1E40AF")
    for ci, h in enumerate(["Field", "Keterangan"]):
        hdr.cells[ci].paragraphs[0].clear()
        r = hdr.cells[ci].paragraphs[0].add_run(h)
        set_font(r, bold=True, size=10, color=(255,255,255))
    for fi, field in enumerate(fields):
        row = t.rows[fi + 1]
        shade_cell(row.cells[0], "EFF6FF" if fi % 2 == 0 else "FFFFFF")
        shade_cell(row.cells[1], "EFF6FF" if fi % 2 == 0 else "FFFFFF")
        row.cells[0].paragraphs[0].clear()
        r = row.cells[0].paragraphs[0].add_run(field.split("(")[0].split("[")[0].strip())
        set_font(r, size=9.5, name="Courier New")
        row.cells[1].paragraphs[0].clear()
        note = ""
        if "(PK)" in field: note = "Primary Key"
        elif "(FK)" in field: note = "Foreign Key"
        elif "[" in field: note = field[field.find("[")+1:field.find("]")]
        r2 = row.cells[1].paragraphs[0].add_run(note)
        set_font(r2, size=9.5)
    t.columns[0].width = Inches(2.5)
    t.columns[1].width = Inches(3.5)
    doc.add_paragraph()

add_h3(doc, "Relasi Antar Entitas")
add_styled_table(doc,
    headers=["Entitas Asal", "Relasi", "Entitas Tujuan"],
    rows=[
        ["USER",     "satu ke banyak (1..N)", "WALLET"],
        ["USER",     "satu ke banyak (1..N)", "TRANSACTION"],
        ["WALLET",   "satu ke banyak (1..N)", "TRANSACTION"],
        ["CATEGORY", "satu ke banyak (1..N)", "TRANSACTION"],
        ["CATEGORY", "satu ke banyak (1..N)", "BUDGET"],
    ],
    col_widths=[2.0, 2.5, 2.0]
)
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 4. USER FLOW
# ══════════════════════════════════════════════════════════════════════════════
add_h2(doc, "4. User Flow Diagram")
add_body(doc, "Alur penggunaan aplikasi FinTrack dari awal hingga setiap fitur utama:")
doc.add_paragraph()

flow_lines = [
    "[Buka Aplikasi]",
    "     |",
    "[Login Page]",
    "     |",
    "{Kredensial Valid?}",
    "  |-- GAGAL   --> [Tampilkan Error] --> kembali ke Login Page",
    "  |-- BERHASIL --+",
    "                 |",
    "            [Dashboard]",
    "              |-- [Lihat Ringkasan (Kartu Statistik, Grafik, Transaksi Terbaru)]",
    "              |-- [Navigasi Sidebar]",
    "                    |-- [Halaman Transaksi]",
    "                    |     |-- Filter & Cari (termasuk filter Dompet)",
    "                    |     |-- Tambah Transaksi --> [Form + Validasi + Pilih Dompet] --> [localStorage]",
    "                    |     |-- Edit Transaksi   --> [Form + Validasi] --> [localStorage]",
    "                    |     +-- Hapus Transaksi  --> {Konfirmasi?} --> [localStorage]",
    "                    |-- [Halaman Dompet]",
    "                    |     |-- Lihat Total Saldo Keseluruhan",
    "                    |     |-- Tambah / Edit / Hapus Dompet",
    "                    |     +-- Transfer Antar Dompet",
    "                    |           |-- Pilih Dompet Asal & Tujuan",
    "                    |           |-- Isi Jumlah + Validasi Saldo",
    "                    |           +-- SUKSES --> 2 transaksi otomatis (Keluar + Masuk)",
    "                    |-- [Halaman Kategori]",
    "                    |     |-- Tambah / Edit / Hapus Kategori",
    "                    |-- [Halaman Anggaran]",
    "                    |     |-- Pilih Bulan",
    "                    |     |-- Set Anggaran per Kategori",
    "                    |     +-- Lihat Progress Budget vs Aktual",
    "                    +-- [Halaman Laporan]",
    "                          |-- Filter Tanggal",
    "                          |-- Lihat Grafik Bulanan",
    "                          +-- Cetak Laporan",
]
add_code_block(doc, flow_lines)
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 5. HALAMAN & KOMPONEN
# ══════════════════════════════════════════════════════════════════════════════
add_h2(doc, "5. Halaman & Komponen")

add_h3(doc, "5.1 Daftar Halaman")
add_styled_table(doc,
    headers=["No", "File", "Judul", "Milestone"],
    rows=[
        ["1", "index.html",              "Halaman Login",        "3"],
        ["2", "pages/dashboard.html",    "Dashboard Utama",      "3"],
        ["3", "pages/transactions.html", "Daftar Transaksi",     "3"],
        ["4", "pages/form.html",         "Form Tambah/Edit",     "3"],
        ["5", "pages/reports.html",      "Laporan Keuangan",     "3"],
        ["6", "pages/categories.html",   "Manajemen Kategori",   "3"],
        ["7", "pages/budget.html",       "Anggaran (Budget)",    "3"],
        ["8", "pages/wallets.html",      "Manajemen Dompet",     "3"],
    ],
    col_widths=[0.4, 2.2, 1.9, 0.9]
)
doc.add_paragraph()

add_h3(doc, "5.2 Komponen Reusable")
add_styled_table(doc,
    headers=["Komponen", "Deskripsi"],
    rows=[
        ["Sidebar",           "Fixed nav, injected via sidebar.js, active state per halaman, toggle mobile"],
        ["Top Header",        "Sticky header, toggle mobile, tanggal, avatar user"],
        ["Stat Card",         "Icon + label + nilai + perubahan, animasi fade-in-up"],
        ["Wallet Card",       "Credit card visual, gradient warna dinamis, saldo real-time"],
        ["Data Table",        "Header sticky, row hover, responsif dengan horizontal scroll"],
        ["Modal",             "Backdrop blur, konfirmasi hapus + form dialog"],
        ["Transfer Modal",    "Form transfer antar dompet, validasi saldo mencukupi"],
        ["Toast Notification","Muncul kanan bawah, auto dismiss 3 detik"],
        ["Badge",             "Pill badge untuk income (hijau) / expense (merah) / transfer (biru)"],
        ["Progress Bar",      "Budget progress dengan warna dinamis"],
        ["Form Validation",   "JS inline validation, pesan error per field"],
        ["Chart.js Charts",   "Line (tren), Doughnut (komposisi), Bar (perbandingan)"],
    ],
    col_widths=[1.8, 4.5]
)
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 6. FITUR TRANSFER ANTAR DOMPET
# ══════════════════════════════════════════════════════════════════════════════
add_h2(doc, "6. Fitur Transfer Antar Dompet")

add_h3(doc, "6.1 Deskripsi Fitur")
add_body(doc,
    "Fitur Transfer Antar Dompet memungkinkan pengguna memindahkan saldo dari satu dompet ke dompet "
    "lain secara mudah. Proses transfer dicatat secara otomatis sebagai dua transaksi: satu transaksi "
    "pengeluaran di dompet asal (kategori 'Transfer Keluar') dan satu transaksi pemasukan di dompet "
    "tujuan (kategori 'Transfer Masuk'). Kategori transfer dibuat otomatis jika belum ada."
)
doc.add_paragraph()

add_h3(doc, "6.2 Alur Transfer")
transfer_flow = [
    "[Buka Halaman Dompet]  -->  [Klik 'Transfer Saldo']",
    "     |",
    "[Modal Transfer Terbuka]",
    "     |-- Pilih Dompet Asal  (tampilkan saldo saat ini)",
    "     |-- Pilih Dompet Tujuan (tidak boleh sama dengan asal)",
    "     |-- Isi Jumlah Transfer  --> Validasi: > 0 & saldo mencukupi",
    "     |-- Isi Tanggal (default: hari ini)",
    "     |-- Isi Catatan (opsional)",
    "     |",
    "[Klik 'Kirim Transfer']",
    "     |",
    "{Validasi Saldo Mencukupi?}",
    "  |-- GAGAL   --> Tampilkan pesan error saldo tidak cukup",
    "  |-- BERHASIL",
    "        |-- Buat transaksi EXPENSE di Dompet Asal",
    "        |     Deskripsi : 'Transfer ke [Nama Dompet Tujuan]'",
    "        |     Kategori  : Transfer Keluar (dibuat otomatis jika belum ada)",
    "        |",
    "        +-- Buat transaksi INCOME di Dompet Tujuan",
    "              Deskripsi : 'Transfer dari [Nama Dompet Asal]'",
    "              Kategori  : Transfer Masuk (dibuat otomatis jika belum ada)",
]
add_code_block(doc, transfer_flow)
doc.add_paragraph()

add_h3(doc, "6.3 Validasi Transfer")
add_styled_table(doc,
    headers=["Kondisi", "Pesan Error"],
    rows=[
        ["Dompet asal tidak dipilih",         "Dompet asal wajib dipilih"],
        ["Dompet tujuan tidak dipilih",        "Dompet tujuan wajib dipilih"],
        ["Dompet asal = Dompet tujuan",        "Dompet sumber dan tujuan tidak boleh sama"],
        ["Jumlah transfer = 0 atau kosong",    "Jumlah transfer wajib diisi dan lebih dari 0"],
        ["Saldo dompet asal tidak mencukupi",  "Saldo tidak mencukupi (Saldo: Rp X)"],
    ],
    col_widths=[3.0, 3.5]
)
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 7. TEKNOLOGI & LIBRARY
# ══════════════════════════════════════════════════════════════════════════════
add_h2(doc, "7. Teknologi & Library")
add_styled_table(doc,
    headers=["Library", "Versi", "Sumber", "Fungsi"],
    rows=[
        ["TailwindCSS", "3.x", "CDN",          "Utility-first CSS framework"],
        ["Chart.js",    "4.x", "CDN",          "Visualisasi grafik interaktif"],
        ["Inter Font",  "—",   "Google Fonts", "Tipografi utama"],
        ["Heroicons",   "—",   "Inline SVG",   "Ikon antarmuka"],
    ],
    col_widths=[1.3, 0.7, 1.2, 3.1]
)
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 8. DESIGN SYSTEM
# ══════════════════════════════════════════════════════════════════════════════
add_h2(doc, "8. Design System")

add_h3(doc, "8.1 Palet Warna")
add_styled_table(doc,
    headers=["Token", "Hex", "Tailwind", "Penggunaan"],
    rows=[
        ["Primary 600",  "#2563eb", "blue-600",    "Tombol, link, highlight"],
        ["Primary 800",  "#1e40af", "blue-800",    "Sidebar gradient atas"],
        ["Primary 900",  "#1e3a8a", "blue-900",    "Sidebar gradient bawah"],
        ["Success",      "#10b981", "emerald-500", "Pemasukan, sukses"],
        ["Danger",       "#ef4444", "red-500",     "Pengeluaran, hapus, error"],
        ["Warning",      "#f59e0b", "amber-500",   "Peringatan, anggaran terlampaui"],
        ["Surface",      "#ffffff", "white",       "Kartu, modal, input"],
        ["Background",   "#f1f5f9", "slate-100",   "Halaman background"],
        ["Text Primary", "#1e293b", "slate-800",   "Judul, teks penting"],
        ["Text Muted",   "#64748b", "slate-500",   "Teks sekunder, label"],
        ["Border",       "#e2e8f0", "slate-200",   "Garis pembatas"],
    ],
    col_widths=[1.2, 0.9, 1.2, 3.0]
)
doc.add_paragraph()

add_h3(doc, "8.2 Tipografi")
add_styled_table(doc,
    headers=["Style", "Size", "Weight", "Tailwind"],
    rows=[
        ["Heading 1", "1.5rem / 24px",   "700 Bold",     "text-2xl font-bold"],
        ["Heading 2", "1.25rem / 20px",  "600 SemiBold", "text-xl font-semibold"],
        ["Heading 3", "1rem / 16px",     "600 SemiBold", "text-base font-semibold"],
        ["Body",      "0.875rem / 14px", "400 Regular",  "text-sm"],
        ["Caption",   "0.75rem / 12px",  "400 Regular",  "text-xs"],
    ],
    col_widths=[1.2, 1.4, 1.3, 2.4]
)
doc.add_paragraph()

add_h3(doc, "8.3 Spacing & Radius")
spacing_items = [
    "Grid gap      : gap-4 (16px) atau gap-6 (24px)",
    "Card padding  : p-5 (20px) atau p-6 (24px)",
    "Card radius   : rounded-2xl (16px)",
    "Button radius : rounded-xl (12px)",
    "Input radius  : rounded-xl (12px)",
]
for item in spacing_items:
    p = doc.add_paragraph(style="List Bullet")
    run = p.add_run(item)
    set_font(run, size=10.5)
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 9. STRUKTUR FOLDER
# ══════════════════════════════════════════════════════════════════════════════
add_h2(doc, "9. Struktur Folder")
folder_lines = [
    "finance-tracking/",
    "├── docs/",
    "│   ├── perancangan.md          <- Dokumen perancangan sistem",
    "│   ├── perancangan.docx        <- Dokumen perancangan (format Word)",
    "│   └── generate_docx.py        <- Script generator dokumen Word",
    "├── assets/",
    "│   ├── css/",
    "│   │   └── style.css           <- Custom CSS (extends Tailwind)",
    "│   ├── js/",
    "│   │   ├── mock-data.js        <- Data layer (localStorage CRUD + Transfer)",
    "│   │   └── sidebar.js          <- Sidebar component",
    "│   └── img/                    <- Aset gambar (placeholder)",
    "├── pages/",
    "│   ├── dashboard.html          <- Milestone 3",
    "│   ├── transactions.html       <- Milestone 3",
    "│   ├── form.html               <- Milestone 3 (includes wallet selector)",
    "│   ├── reports.html            <- Milestone 3",
    "│   ├── categories.html         <- Milestone 3",
    "│   ├── budget.html             <- Milestone 3",
    "│   └── wallets.html            <- Milestone 3 (Manajemen & Transfer Dompet)",
    "└── index.html                  <- Halaman Login",
]
add_code_block(doc, folder_lines)
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 10. LINK DESAIN
# ══════════════════════════════════════════════════════════════════════════════
add_h2(doc, "10. Link Desain")
links = [
    ("Figma Design",      "https://www.figma.com/design/WuIf5jDNotYehpCclRJ6tm/FinTreck?node-id=3-3165&t=jLlwn15hparC35vu-1"),
    ("Repository GitHub", "https://github.com/Wizfie/fintrack-kelompok-6.git"),
    ("Link Web App",      "https://wizfie.github.io/fintrack-kelompok-6/"),
]
for label, url in links:
    p = doc.add_paragraph()
    run_label = p.add_run(f"{label}: ")
    set_font(run_label, bold=True, size=10.5)
    run_url = p.add_run(url)
    set_font(run_url, size=10.5, color=(37, 99, 235))
    run_url.font.underline = True
doc.add_paragraph()

add_h3(doc, "Halaman yang Didokumentasikan di Figma")
add_styled_table(doc,
    headers=["Frame", "Sumber File"],
    rows=[
        ["Login / Autentikasi", "index.html"],
        ["Dashboard Utama",     "pages/dashboard.html"],
        ["Daftar Transaksi",    "pages/transactions.html"],
        ["Form Tambah/Edit",    "pages/form.html"],
        ["Laporan Keuangan",    "pages/reports.html"],
        ["Manajemen Kategori",  "pages/categories.html"],
        ["Anggaran (Budget)",   "pages/budget.html"],
        ["Manajemen Dompet",    "pages/wallets.html"],
    ],
    col_widths=[2.2, 2.5]
)
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 11. KELOMPOK
# ══════════════════════════════════════════════════════════════════════════════
add_h2(doc, "11. Kelompok 6")
add_styled_table(doc,
    headers=["Nama", "NIM"],
    rows=[
        ["Marcella Hutauruk", "231011450674"],
        ["Muchyi Utama",      "231011450337"],
        ["Nur Raihan",        "231011450549"],
        ["Wisfie Syahbani",   "231011450603"],
    ],
    col_widths=[2.8, 2.0]
)
doc.add_paragraph()

# ── Footer note ───────────────────────────────────────────────────────────────
add_separator(doc)
p_foot = doc.add_paragraph()
p_foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p_foot.add_run(
    "Dokumen dibuat untuk keperluan Tugas Kelompok — Mata Kuliah Pemrograman Web — Semester 5"
)
set_font(run, italic=True, size=9, color=(100, 116, 139))

# ── Save ──────────────────────────────────────────────────────────────────────
out_path = "perancangan.docx"
doc.save(out_path)
print(f"DONE: {out_path}")
