// Shared frontend helpers for Master Mariner Assessment & Interview Simulator

async function apiFetch(url, options = {}) {
  const resp = await fetch(url, {
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options,
  });
  const data = await resp.json().catch(() => ({}));
  if (!resp.ok) {
    const detail = data.detail || `Request failed (${resp.status})`;
    throw new Error(detail);
  }
  return data;
}

function showToast(message, type = "info") {
  const container = document.getElementById("toast-container");
  if (!container) return;
  const colors = {
    info: "bg-slate-800 border-sky-500/60 text-slate-100",
    success: "bg-emerald-950/95 border-emerald-500/70 text-emerald-100",
    warning: "bg-amber-950/95 border-amber-500/70 text-amber-100",
    error: "bg-rose-950/95 border-rose-500/70 text-rose-100",
  };
  const el = document.createElement("div");
  el.className = `px-4 py-3 rounded-lg border shadow-xl text-sm max-w-md transition-all ${colors[type] || colors.info}`;
  el.textContent = message;
  container.appendChild(el);
  setTimeout(() => {
    el.classList.add("opacity-0");
    setTimeout(() => el.remove(), 300);
  }, 4500);
}

// Synthesized Web Audio Bridge Sound Cues (zero external audio dependencies)
let _audioCtx = null;
function isSoundEnabled() {
  return localStorage.getItem("mariner_sound") !== "off";
}
function updateSoundBtn() {
  const btn = document.getElementById("sound-toggle-btn");
  if (!btn) return;
  btn.textContent = isSoundEnabled() ? "🔔 Audio" : "🔕 Muted";
}
function toggleSound() {
  localStorage.setItem("mariner_sound", isSoundEnabled() ? "off" : "on");
  updateSoundBtn();
  if (isSoundEnabled()) playBridgeSound("click");
}
function playBridgeSound(kind = "click") {
  if (!isSoundEnabled()) return;
  try {
    const Ctx = window.AudioContext || window.webkitAudioContext;
    if (!Ctx) return;
    if (!_audioCtx) _audioCtx = new Ctx();
    const osc = _audioCtx.createOscillator();
    const gain = _audioCtx.createGain();
    osc.connect(gain);
    gain.connect(_audioCtx.destination);
    const now = _audioCtx.currentTime;

    if (kind === "pass") {
      osc.type = "sine";
      osc.frequency.setValueAtTime(523.25, now);
      osc.frequency.setValueAtTime(659.25, now + 0.08);
      gain.gain.setValueAtTime(0.06, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.25);
      osc.start(now);
      osc.stop(now + 0.26);
    } else if (kind === "warn") {
      osc.type = "triangle";
      osc.frequency.setValueAtTime(440, now);
      osc.frequency.setValueAtTime(392, now + 0.12);
      gain.gain.setValueAtTime(0.07, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.3);
      osc.start(now);
      osc.stop(now + 0.32);
    } else {
      osc.type = "sine";
      osc.frequency.setValueAtTime(720, now);
      gain.gain.setValueAtTime(0.03, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.06);
      osc.start(now);
      osc.stop(now + 0.07);
    }
  } catch (_) {}
}

// Mobile Drawer Controls
function toggleMobileNav() {
  const sidebar = document.getElementById("bridge-sidebar");
  const backdrop = document.getElementById("mobile-nav-backdrop");
  if (!sidebar || !backdrop) return;
  const isClosed = sidebar.classList.contains("-translate-x-full");
  if (isClosed) {
    sidebar.classList.remove("-translate-x-full");
    backdrop.classList.remove("hidden");
  } else {
    closeMobileNav();
  }
}

function closeMobileNav() {
  const sidebar = document.getElementById("bridge-sidebar");
  const backdrop = document.getElementById("mobile-nav-backdrop");
  if (sidebar) sidebar.classList.add("-translate-x-full");
  if (backdrop) backdrop.classList.add("hidden");
}

// Floating Reference Palette Drawer
function openRefPalette() {
  const modal = document.getElementById("ref-palette-modal");
  if (modal) modal.classList.remove("hidden");
  playBridgeSound("click");
}
function closeRefPalette() {
  const modal = document.getElementById("ref-palette-modal");
  if (modal) modal.classList.add("hidden");
}
function switchRefTab(tabId) {
  document.querySelectorAll(".ref-tab-panel").forEach(el => el.classList.add("hidden"));
  document.querySelectorAll(".ref-tab-btn").forEach(btn => {
    btn.className = "ref-tab-btn px-3 py-1.5 rounded-lg border border-slate-700 text-slate-300 text-xs font-semibold hover:bg-slate-800";
  });
  const panel = document.getElementById(`ref-panel-${tabId}`);
  const activeBtn = document.getElementById(`ref-btn-${tabId}`);
  if (panel) panel.classList.remove("hidden");
  if (activeBtn) {
    activeBtn.className = "ref-tab-btn px-3 py-1.5 rounded-lg bg-sky-500 text-slate-950 text-xs font-bold";
  }
}

document.addEventListener("keydown", (e) => {
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
    e.preventDefault();
    const modal = document.getElementById("ref-palette-modal");
    if (modal && modal.classList.contains("hidden")) openRefPalette();
    else closeRefPalette();
  } else if (e.key === "Escape") {
    closeRefPalette();
    closeApiKeyModal();
  }
});

function openApiKeyModal() {
  const m = document.getElementById("api-key-modal");
  if (m) m.classList.remove("hidden");
}

function closeApiKeyModal() {
  const m = document.getElementById("api-key-modal");
  if (m) m.classList.add("hidden");
}

async function saveApiKeyModal() {
  const key = (document.getElementById("modal-api-key")?.value || "").trim();
  const model = document.getElementById("modal-api-model")?.value;
  if (key.length < 10) {
    showToast("Please enter a valid Google AI Studio API key.", "warning");
    return;
  }
  try {
    await apiFetch("/api/settings/api-key", {
      method: "POST",
      body: JSON.stringify({ gemini_api_key: key, gemini_model: model }),
    });
    closeApiKeyModal();
    showToast("Google AI Studio key saved! AI features unlocked.", "success");
    playBridgeSound("pass");
    refreshApiUsageBadge();
    if (typeof initPIStats === "function") initPIStats();
  } catch (err) {
    showToast(err.message, "error");
  }
}

async function refreshApiUsageBadge() {
  const badge = document.getElementById("api-usage-badge");
  if (!badge) return;
  try {
    const u = await apiFetch("/api/usage");
    const statusDot = u.api_configured
      ? '<span class="inline-block w-2 h-2 rounded-full bg-emerald-400 mr-1.5"></span>'
      : '<span class="inline-block w-2 h-2 rounded-full bg-amber-400 mr-1.5"></span>';
    const warnClass = u.requests_count >= u.daily_limit ? "text-rose-400" : "text-sky-300";
    badge.innerHTML = `
      ${statusDot}
      <span class="text-xs text-slate-400 mr-1.5">${u.model}</span>
      <span class="text-xs font-semibold ${warnClass}">API Today: ${u.requests_count}/${u.daily_limit}</span>
      ${u.error_429_count > 0 ? `<span class="ml-1.5 text-[11px] px-1.5 py-0.5 rounded bg-rose-500/20 text-rose-300">429s: ${u.error_429_count}</span>` : ""}
    `;
    badge.title = u.api_configured
      ? `Google AI Studio connected | Generated today: ${u.questions_generated} Qs`
      : "Add GEMINI_API_KEY in .env to enable AI Batch Expansion & Superintendent Roleplay";
  } catch (_) {
    badge.textContent = "API Status Unavailable";
  }
}

function toggleTheme() {
  const html = document.documentElement;
  const isDark = html.classList.toggle("dark");
  localStorage.setItem("mariner_theme", isDark ? "dark" : "light");
}

function formatDuration(seconds) {
  const m = Math.floor(seconds / 60);
  const s = seconds % 60;
  return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
}

function escapeHtml(str) {
  if (str == null) return "";
  return String(str)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

document.addEventListener("DOMContentLoaded", () => {
  refreshApiUsageBadge();
  updateSoundBtn();
});
