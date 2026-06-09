/**
 * FinTrack - Sidebar Component
 * Injects sidebar HTML and handles mobile toggle
 */

const NAV_ITEMS = [
  {
    id: "dashboard",
    label: "Dashboard",
    href: "dashboard.html",
    icon: `<svg xmlns="http://www.w3.org/2000/svg" class="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6"/></svg>`,
  },
  {
    id: "transactions",
    label: "Transaksi",
    href: "transactions.html",
    icon: `<svg xmlns="http://www.w3.org/2000/svg" class="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M8 7h12m0 0l-4-4m4 4l-4 4m0 6H4m0 0l4 4m-4-4l4-4"/></svg>`,
  },
  {
    id: "wallets",
    label: "Dompet",
    href: "wallets.html",
    icon: `<svg xmlns="http://www.w3.org/2000/svg" class="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M17 9V7a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2m2 4h10a2 2 0 002-2v-6a2 2 0 00-2-2H9a2 2 0 00-2 2v6a2 2 0 002 2zm7-5a1 1 0 11-2 0 1 1 0 012 0z"/></svg>`,
  },
  {
    id: "categories",
    label: "Kategori",
    href: "categories.html",
    icon: `<svg xmlns="http://www.w3.org/2000/svg" class="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M7 7h.01M7 3h5c.512 0 1.024.195 1.414.586l7 7a2 2 0 010 2.828l-7 7a2 2 0 01-2.828 0l-7-7A1.994 1.994 0 013 12V7a4 4 0 014-4z"/></svg>`,
  },
  {
    id: "budget",
    label: "Anggaran",
    href: "budget.html",
    icon: `<svg xmlns="http://www.w3.org/2000/svg" class="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M3 10h18M7 15h1m4 0h1m-7 4h12a3 3 0 003-3V8a3 3 0 00-3-3H6a3 3 0 00-3 3v8a3 3 0 003 3z"/></svg>`,
  },
  {
    id: "reports",
    label: "Laporan",
    href: "reports.html",
    icon: `<svg xmlns="http://www.w3.org/2000/svg" class="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"/></svg>`,
  },
];

function initSidebar(activePage) {
  const sidebar = document.getElementById("sidebar");
  if (!sidebar) return;

  const navHTML = NAV_ITEMS.map((item) => {
    const active = item.id === activePage;
    const cls = active
      ? "flex items-center gap-3 mx-3 px-3 py-2.5 rounded-xl bg-white/20 text-white font-semibold text-sm transition-all"
      : "flex items-center gap-3 mx-3 px-3 py-2.5 rounded-xl text-blue-200 hover:bg-white/10 hover:text-white text-sm transition-all";
    const dot = active
      ? '<span class="ml-auto w-1.5 h-1.5 rounded-full bg-white"></span>'
      : "";
    return `<a href="${item.href}" class="${cls}">${item.icon}<span>${item.label}</span>${dot}</a>`;
  }).join("");

  const activeUser = DB.getActiveUser() || { name: "Tamu", email: "guest@fintrack.id" };
  const initial = activeUser.name ? activeUser.name.charAt(0).toUpperCase() : "?";

  sidebar.innerHTML = `
    <!-- Brand -->
    <div class="flex items-center gap-3 px-5 py-5 border-b border-blue-700/60">
      <div class="w-9 h-9 rounded-xl bg-white/20 backdrop-blur flex items-center justify-center flex-shrink-0">
        <svg xmlns="http://www.w3.org/2000/svg" class="w-5 h-5 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2">
          <path stroke-linecap="round" stroke-linejoin="round" d="M12 8c-1.657 0-3 .895-3 2s1.343 2 3 2 3 .895 3 2-1.343 2-3 2m0-8c1.11 0 2.08.402 2.599 1M12 8V7m0 1v8m0 0v1m0-1c-1.11 0-2.08-.402-2.599-1M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/>
        </svg>
      </div>
      <div>
        <p class="text-white font-bold text-base leading-none">FinTrack</p>
        <p class="text-blue-300 text-xs mt-0.5">Manajemen Keuangan</p>
      </div>
    </div>
    <!-- Nav -->
    <nav class="flex-1 py-4 space-y-1 overflow-y-auto">
      <p class="text-blue-400 text-[10px] font-bold uppercase tracking-widest px-6 mb-3">Menu Utama</p>
      ${navHTML}
    </nav>
    <!-- User & Logout -->
    <div class="border-t border-blue-700/60 p-4 space-y-1">
      <div class="flex items-center gap-3 px-3 py-2 rounded-xl">
        <div class="w-8 h-8 rounded-full bg-blue-500 flex items-center justify-center flex-shrink-0 font-bold text-white text-xs">${initial}</div>
        <div class="overflow-hidden">
          <p class="text-white text-sm font-medium truncate">${activeUser.name}</p>
          <p class="text-blue-300 text-xs truncate">${activeUser.email}</p>
        </div>
      </div>
      <button onclick="logout()" class="w-full flex items-center gap-3 px-3 py-2.5 rounded-xl text-blue-200 hover:bg-red-500/20 hover:text-red-300 text-sm transition-all">
        <svg xmlns="http://www.w3.org/2000/svg" class="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2">
          <path stroke-linecap="round" stroke-linejoin="round" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1"/>
        </svg>
        Keluar
      </button>
    </div>`;

  // Mobile toggle
  const overlay = document.getElementById("sidebarOverlay");
  const toggleBtn = document.getElementById("sidebarToggle");
  if (toggleBtn) {
    toggleBtn.addEventListener("click", () => {
      sidebar.classList.toggle("-translate-x-full");
      overlay && overlay.classList.toggle("hidden");
    });
  }
  if (overlay) {
    overlay.addEventListener("click", () => {
      sidebar.classList.add("-translate-x-full");
      overlay.classList.add("hidden");
    });
  }
}
