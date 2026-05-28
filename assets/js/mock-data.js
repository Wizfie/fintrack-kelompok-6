/**
 * FinTrack - Mock Data Layer
 * Manages all application data using localStorage
 */

const STORAGE = {
  AUTH: "fintrack_auth",
  TRANSACTIONS: "fintrack_transactions",
  CATEGORIES: "fintrack_categories",
  BUDGETS: "fintrack_budgets",
};

const DEFAULT_CATEGORIES = [
  { id: 1, name: "Gaji", type: "income", color: "#10b981" },
  { id: 2, name: "Freelance", type: "income", color: "#3b82f6" },
  { id: 3, name: "Investasi", type: "income", color: "#8b5cf6" },
  { id: 4, name: "Bonus", type: "income", color: "#f59e0b" },
  { id: 5, name: "Lain-lain (Pemasukan)", type: "income", color: "#6b7280" },
  { id: 6, name: "Makanan & Minuman", type: "expense", color: "#f97316" },
  { id: 7, name: "Transportasi", type: "expense", color: "#eab308" },
  { id: 8, name: "Kesehatan", type: "expense", color: "#ef4444" },
  { id: 9, name: "Hiburan", type: "expense", color: "#a855f7" },
  { id: 10, name: "Tagihan & Utilitas", type: "expense", color: "#64748b" },
  { id: 11, name: "Belanja", type: "expense", color: "#ec4899" },
  { id: 12, name: "Pendidikan", type: "expense", color: "#14b8a6" },
  {
    id: 13,
    name: "Lain-lain (Pengeluaran)",
    type: "expense",
    color: "#9ca3af",
  },
];

const DEFAULT_TRANSACTIONS = [
  // May 2026
  {
    id: 1,
    date: "2026-05-01",
    description: "Gaji Bulanan Mei",
    categoryId: 1,
    amount: 8500000,
    type: "income",
    note: "Transfer dari PT. ABC",
  },
  {
    id: 2,
    date: "2026-05-02",
    description: "Makan Siang",
    categoryId: 6,
    amount: 45000,
    type: "expense",
    note: "",
  },
  {
    id: 3,
    date: "2026-05-03",
    description: "Ojek Online",
    categoryId: 7,
    amount: 28000,
    type: "expense",
    note: "",
  },
  {
    id: 4,
    date: "2026-05-05",
    description: "Freelance Web Design",
    categoryId: 2,
    amount: 2000000,
    type: "income",
    note: "Project website UMKM Batik",
  },
  {
    id: 5,
    date: "2026-05-05",
    description: "Tagihan Listrik",
    categoryId: 10,
    amount: 350000,
    type: "expense",
    note: "Token listrik bulan Mei",
  },
  {
    id: 6,
    date: "2026-05-07",
    description: "Belanja Supermarket",
    categoryId: 11,
    amount: 850000,
    type: "expense",
    note: "Belanja bulanan Indomaret",
  },
  {
    id: 7,
    date: "2026-05-10",
    description: "Internet Rumah",
    categoryId: 10,
    amount: 289000,
    type: "expense",
    note: "IndiHome bulan Mei",
  },
  {
    id: 8,
    date: "2026-05-12",
    description: "Nonton Bioskop",
    categoryId: 9,
    amount: 75000,
    type: "expense",
    note: "",
  },
  {
    id: 9,
    date: "2026-05-15",
    description: "Pemeriksaan Dokter",
    categoryId: 8,
    amount: 200000,
    type: "expense",
    note: "Check up rutin",
  },
  {
    id: 10,
    date: "2026-05-15",
    description: "Dividen Saham BBCA",
    categoryId: 3,
    amount: 1250000,
    type: "income",
    note: "Quarterly dividend",
  },
  {
    id: 11,
    date: "2026-05-18",
    description: "Makan Malam Keluarga",
    categoryId: 6,
    amount: 320000,
    type: "expense",
    note: "Di restoran Padang",
  },
  {
    id: 12,
    date: "2026-05-20",
    description: "Kursus Online Udemy",
    categoryId: 12,
    amount: 149000,
    type: "expense",
    note: "Kursus React.js",
  },
  {
    id: 13,
    date: "2026-05-22",
    description: "Bonus Proyek Klien",
    categoryId: 4,
    amount: 1500000,
    type: "income",
    note: "Bonus dari klien XYZ",
  },
  {
    id: 14,
    date: "2026-05-25",
    description: "Bensin Motor",
    categoryId: 7,
    amount: 60000,
    type: "expense",
    note: "",
  },
  {
    id: 15,
    date: "2026-05-27",
    description: "Obat & Vitamin",
    categoryId: 8,
    amount: 85000,
    type: "expense",
    note: "Apotek K24",
  },
  {
    id: 16,
    date: "2026-05-28",
    description: "Makan Siang Kantor",
    categoryId: 6,
    amount: 35000,
    type: "expense",
    note: "",
  },
  // April 2026
  {
    id: 17,
    date: "2026-04-01",
    description: "Gaji Bulanan April",
    categoryId: 1,
    amount: 8500000,
    type: "income",
    note: "",
  },
  {
    id: 18,
    date: "2026-04-03",
    description: "Freelance Logo Design",
    categoryId: 2,
    amount: 750000,
    type: "income",
    note: "Desain logo startup lokal",
  },
  {
    id: 19,
    date: "2026-04-05",
    description: "Tagihan Listrik",
    categoryId: 10,
    amount: 320000,
    type: "expense",
    note: "",
  },
  {
    id: 20,
    date: "2026-04-07",
    description: "Belanja Bulanan",
    categoryId: 11,
    amount: 920000,
    type: "expense",
    note: "",
  },
  {
    id: 21,
    date: "2026-04-10",
    description: "Makan & Minuman April",
    categoryId: 6,
    amount: 450000,
    type: "expense",
    note: "",
  },
  {
    id: 22,
    date: "2026-04-15",
    description: "Internet & Pulsa",
    categoryId: 10,
    amount: 350000,
    type: "expense",
    note: "",
  },
  {
    id: 23,
    date: "2026-04-18",
    description: "Weekend Trip Puncak",
    categoryId: 9,
    amount: 500000,
    type: "expense",
    note: "Wisata keluarga",
  },
  {
    id: 24,
    date: "2026-04-20",
    description: "Return Reksa Dana",
    categoryId: 3,
    amount: 500000,
    type: "income",
    note: "",
  },
  {
    id: 25,
    date: "2026-04-22",
    description: "Transportasi April",
    categoryId: 7,
    amount: 250000,
    type: "expense",
    note: "",
  },
  {
    id: 26,
    date: "2026-04-28",
    description: "Kesehatan April",
    categoryId: 8,
    amount: 180000,
    type: "expense",
    note: "",
  },
  // March 2026
  {
    id: 27,
    date: "2026-03-01",
    description: "Gaji Bulanan Maret",
    categoryId: 1,
    amount: 8500000,
    type: "income",
    note: "",
  },
  {
    id: 28,
    date: "2026-03-05",
    description: "Tagihan Utilitas Maret",
    categoryId: 10,
    amount: 680000,
    type: "expense",
    note: "Listrik + Internet + Air",
  },
  {
    id: 29,
    date: "2026-03-08",
    description: "Belanja Bulanan Maret",
    categoryId: 11,
    amount: 780000,
    type: "expense",
    note: "",
  },
  {
    id: 30,
    date: "2026-03-10",
    description: "Freelance App UI",
    categoryId: 2,
    amount: 1200000,
    type: "income",
    note: "Desain UI mobile app",
  },
  {
    id: 31,
    date: "2026-03-15",
    description: "Makanan & Transport",
    categoryId: 6,
    amount: 600000,
    type: "expense",
    note: "",
  },
  {
    id: 32,
    date: "2026-03-20",
    description: "Hiburan Maret",
    categoryId: 9,
    amount: 300000,
    type: "expense",
    note: "",
  },
  {
    id: 33,
    date: "2026-03-25",
    description: "Pemeriksaan Medis",
    categoryId: 8,
    amount: 250000,
    type: "expense",
    note: "",
  },
  {
    id: 34,
    date: "2026-03-28",
    description: "Dividen Reksa Dana",
    categoryId: 3,
    amount: 750000,
    type: "income",
    note: "",
  },
  // February 2026
  {
    id: 35,
    date: "2026-02-01",
    description: "Gaji Bulanan Februari",
    categoryId: 1,
    amount: 8500000,
    type: "income",
    note: "",
  },
  {
    id: 36,
    date: "2026-02-08",
    description: "Tagihan Utilitas Feb",
    categoryId: 10,
    amount: 610000,
    type: "expense",
    note: "",
  },
  {
    id: 37,
    date: "2026-02-10",
    description: "Belanja Bulanan Feb",
    categoryId: 11,
    amount: 850000,
    type: "expense",
    note: "",
  },
  {
    id: 38,
    date: "2026-02-14",
    description: "Valentine Dinner",
    categoryId: 6,
    amount: 450000,
    type: "expense",
    note: "Makan malam spesial",
  },
  {
    id: 39,
    date: "2026-02-20",
    description: "Freelance Februari",
    categoryId: 2,
    amount: 1800000,
    type: "income",
    note: "",
  },
  {
    id: 40,
    date: "2026-02-25",
    description: "Transportasi Februari",
    categoryId: 7,
    amount: 350000,
    type: "expense",
    note: "",
  },
  // January 2026
  {
    id: 41,
    date: "2026-01-01",
    description: "Gaji Bulanan Januari",
    categoryId: 1,
    amount: 8500000,
    type: "income",
    note: "Gaji awal tahun 2026",
  },
  {
    id: 42,
    date: "2026-01-05",
    description: "Tagihan Utilitas Jan",
    categoryId: 10,
    amount: 590000,
    type: "expense",
    note: "",
  },
  {
    id: 43,
    date: "2026-01-10",
    description: "Belanja Tahun Baru",
    categoryId: 11,
    amount: 1200000,
    type: "expense",
    note: "Kebutuhan awal tahun",
  },
  {
    id: 44,
    date: "2026-01-15",
    description: "Freelance Januari",
    categoryId: 2,
    amount: 1500000,
    type: "income",
    note: "",
  },
  {
    id: 45,
    date: "2026-01-25",
    description: "Transportasi Januari",
    categoryId: 7,
    amount: 280000,
    type: "expense",
    note: "",
  },
];

const DEFAULT_BUDGETS = [
  { id: 1, categoryId: 6, month: "2026-05", amount: 800000 },
  { id: 2, categoryId: 7, month: "2026-05", amount: 400000 },
  { id: 3, categoryId: 8, month: "2026-05", amount: 300000 },
  { id: 4, categoryId: 9, month: "2026-05", amount: 200000 },
  { id: 5, categoryId: 10, month: "2026-05", amount: 700000 },
  { id: 6, categoryId: 11, month: "2026-05", amount: 1000000 },
  { id: 7, categoryId: 12, month: "2026-05", amount: 200000 },
];

// ── Initialize ──────────────────────────────────────────────────────────────
function initData() {
  if (!localStorage.getItem(STORAGE.CATEGORIES))
    localStorage.setItem(
      STORAGE.CATEGORIES,
      JSON.stringify(DEFAULT_CATEGORIES),
    );
  if (!localStorage.getItem(STORAGE.TRANSACTIONS))
    localStorage.setItem(
      STORAGE.TRANSACTIONS,
      JSON.stringify(DEFAULT_TRANSACTIONS),
    );
  if (!localStorage.getItem(STORAGE.BUDGETS))
    localStorage.setItem(STORAGE.BUDGETS, JSON.stringify(DEFAULT_BUDGETS));
}

// ── DB Object ────────────────────────────────────────────────────────────────
const DB = {
  // Categories
  getCategories() {
    return JSON.parse(localStorage.getItem(STORAGE.CATEGORIES) || "[]");
  },
  getCategoryById(id) {
    return this.getCategories().find((c) => c.id === id);
  },
  addCategory(data) {
    const list = this.getCategories();
    const item = { ...data, id: Date.now() };
    list.push(item);
    localStorage.setItem(STORAGE.CATEGORIES, JSON.stringify(list));
    return item;
  },
  updateCategory(id, data) {
    const list = this.getCategories();
    const i = list.findIndex((c) => c.id === id);
    if (i !== -1) {
      list[i] = { ...list[i], ...data };
      localStorage.setItem(STORAGE.CATEGORIES, JSON.stringify(list));
    }
  },
  deleteCategory(id) {
    localStorage.setItem(
      STORAGE.CATEGORIES,
      JSON.stringify(this.getCategories().filter((c) => c.id !== id)),
    );
  },

  // Transactions
  getTransactions() {
    return JSON.parse(localStorage.getItem(STORAGE.TRANSACTIONS) || "[]");
  },
  getTransactionById(id) {
    return this.getTransactions().find((t) => t.id === id);
  },
  addTransaction(data) {
    const list = this.getTransactions();
    const item = {
      ...data,
      id: Date.now(),
      createdAt: new Date().toISOString(),
    };
    list.unshift(item);
    localStorage.setItem(STORAGE.TRANSACTIONS, JSON.stringify(list));
    return item;
  },
  updateTransaction(id, data) {
    const list = this.getTransactions();
    const i = list.findIndex((t) => t.id === id);
    if (i !== -1) {
      list[i] = { ...list[i], ...data };
      localStorage.setItem(STORAGE.TRANSACTIONS, JSON.stringify(list));
    }
  },
  deleteTransaction(id) {
    localStorage.setItem(
      STORAGE.TRANSACTIONS,
      JSON.stringify(this.getTransactions().filter((t) => t.id !== id)),
    );
  },

  // Budgets
  getBudgets() {
    return JSON.parse(localStorage.getItem(STORAGE.BUDGETS) || "[]");
  },
  getBudgetsByMonth(m) {
    return this.getBudgets().filter((b) => b.month === m);
  },
  addBudget(data) {
    const list = this.getBudgets();
    const item = { ...data, id: Date.now() };
    list.push(item);
    localStorage.setItem(STORAGE.BUDGETS, JSON.stringify(list));
    return item;
  },
  updateBudget(id, data) {
    const list = this.getBudgets();
    const i = list.findIndex((b) => b.id === id);
    if (i !== -1) {
      list[i] = { ...list[i], ...data };
      localStorage.setItem(STORAGE.BUDGETS, JSON.stringify(list));
    }
  },
  deleteBudget(id) {
    localStorage.setItem(
      STORAGE.BUDGETS,
      JSON.stringify(this.getBudgets().filter((b) => b.id !== id)),
    );
  },
};

// ── Utilities ────────────────────────────────────────────────────────────────
function formatCurrency(amount) {
  return new Intl.NumberFormat("id-ID", {
    style: "currency",
    currency: "IDR",
    minimumFractionDigits: 0,
  }).format(amount);
}
function formatDate(d) {
  return new Date(d + "T00:00:00").toLocaleDateString("id-ID", {
    day: "numeric",
    month: "long",
    year: "numeric",
  });
}
function formatDateShort(d) {
  return new Date(d + "T00:00:00").toLocaleDateString("id-ID", {
    day: "2-digit",
    month: "short",
    year: "numeric",
  });
}
function getCurrentMonth() {
  const n = new Date();
  return `${n.getFullYear()}-${String(n.getMonth() + 1).padStart(2, "0")}`;
}
function getMonthLabel(m) {
  const [y, mo] = m.split("-");
  return new Date(y, mo - 1, 1).toLocaleDateString("id-ID", {
    month: "long",
    year: "numeric",
  });
}

// ── Auth ─────────────────────────────────────────────────────────────────────
function checkAuth() {
  if (localStorage.getItem(STORAGE.AUTH) !== "true")
    window.location.href = "../index.html";
}
function logout() {
  if (confirm("Apakah Anda yakin ingin keluar?")) {
    localStorage.removeItem(STORAGE.AUTH);
    window.location.href = "../index.html";
  }
}

// ── Toast ────────────────────────────────────────────────────────────────────
function showToast(message, type = "success") {
  let container = document.getElementById("toastContainer");
  if (!container) {
    container = document.createElement("div");
    container.id = "toastContainer";
    container.className =
      "fixed bottom-5 right-5 z-[200] flex flex-col gap-2 pointer-events-none";
    document.body.appendChild(container);
  }
  const colors = {
    success: "bg-emerald-500",
    error: "bg-red-500",
    warning: "bg-amber-500",
    info: "bg-blue-500",
  };
  const icons = {
    success:
      '<path stroke-linecap="round" stroke-linejoin="round" d="M5 13l4 4L19 7"/>',
    error:
      '<path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12"/>',
    warning:
      '<path stroke-linecap="round" stroke-linejoin="round" d="M12 9v2m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/>',
    info: '<path stroke-linecap="round" stroke-linejoin="round" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/>',
  };
  const toast = document.createElement("div");
  toast.className = `pointer-events-auto ${colors[type] || colors.info} text-white px-4 py-3 rounded-xl shadow-lg text-sm font-medium flex items-center gap-2 opacity-0 translate-y-2 transition-all duration-300`;
  toast.innerHTML = `<svg xmlns="http://www.w3.org/2000/svg" class="w-4 h-4 flex-shrink-0" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2.5">${icons[type] || icons.info}</svg><span>${message}</span>`;
  container.appendChild(toast);
  requestAnimationFrame(() => {
    toast.classList.remove("opacity-0", "translate-y-2");
  });
  setTimeout(() => {
    toast.classList.add("opacity-0", "translate-y-2");
    setTimeout(() => toast.remove(), 300);
  }, 3000);
}

initData();
