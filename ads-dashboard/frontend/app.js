const API = "http://localhost:8000";

let state = {
  google: { campaigns: [], keywords: [], ads: [], audit: null },
  meta:   { campaigns: [], adsets:   [], ads: [], audit: null },
  googleConnected: false,
  metaConnected:   false,
};

let spendChart, convChart;

// ── Navigation ────────────────────────────────────────────────────────────────
document.querySelectorAll(".nav-item").forEach(item => {
  item.addEventListener("click", e => {
    e.preventDefault();
    const view = item.dataset.view;
    document.querySelectorAll(".nav-item").forEach(n => n.classList.remove("active"));
    document.querySelectorAll(".view").forEach(v => v.classList.remove("active"));
    item.classList.add("active");
    document.getElementById(`view-${view}`).classList.add("active");
    document.getElementById("view-title").textContent =
      { overview: "Overview", google: "Google Ads", meta: "Meta Ads", audit: "Audit Report" }[view];
  });
});

// ── Helpers ───────────────────────────────────────────────────────────────────
const fmt = {
  currency: v => "$" + Number(v).toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 }),
  number:   v => Number(v).toLocaleString("en-US"),
  pct:      v => Number(v).toFixed(2) + "%",
};

async function apiFetch(path) {
  try {
    const r = await fetch(API + path);
    if (!r.ok) throw new Error(`${r.status}`);
    return r.json();
  } catch (err) {
    console.warn(`Failed: ${path}`, err.message);
    return null;
  }
}

// ── Status Checks ─────────────────────────────────────────────────────────────
async function checkStatus() {
  const [g, m] = await Promise.all([
    apiFetch("/google/status"),
    apiFetch("/meta/status"),
  ]);

  state.googleConnected = g?.connected ?? false;
  state.metaConnected   = m?.connected ?? false;

  const gDot = document.querySelector("#google-status .dot");
  const mDot = document.querySelector("#meta-status .dot");
  gDot.className = "dot " + (state.googleConnected ? "connected" : "disconnected");
  mDot.className = "dot " + (state.metaConnected   ? "connected" : "disconnected");
}

// ── Load All Data ─────────────────────────────────────────────────────────────
async function loadAll() {
  document.getElementById("refresh-btn").textContent = "↻ Loading…";
  await checkStatus();

  const tasks = [];
  if (state.googleConnected) tasks.push(loadGoogleData());
  if (state.metaConnected)   tasks.push(loadMetaData());
  await Promise.all(tasks);

  if (state.google.campaigns.length > 0 || state.meta.campaigns.length > 0) {
    await runAudits();
  }

  renderOverview();
  renderGoogleTables();
  renderMetaTables();
  renderAudit();
  document.getElementById("refresh-btn").textContent = "↻ Refresh";
}

async function loadGoogleData() {
  const [camps, kws, ads] = await Promise.all([
    apiFetch("/google/campaigns"),
    apiFetch("/google/keywords"),
    apiFetch("/google/ads"),
  ]);
  state.google.campaigns = camps?.campaigns ?? [];
  state.google.keywords  = kws?.keywords   ?? [];
  state.google.ads       = ads?.ads        ?? [];
}

async function loadMetaData() {
  const [camps, adsets, ads] = await Promise.all([
    apiFetch("/meta/campaigns"),
    apiFetch("/meta/adsets"),
    apiFetch("/meta/ads"),
  ]);
  state.meta.campaigns = camps?.campaigns ?? [];
  state.meta.adsets    = adsets?.adsets   ?? [];
  state.meta.ads       = ads?.ads         ?? [];
}

async function runAudits() {
  const tasks = [];
  if (state.google.campaigns.length > 0) {
    tasks.push(
      fetch(`${API}/audit/google`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ campaigns: state.google.campaigns, keywords: state.google.keywords, ads: state.google.ads }),
      }).then(r => r.json()).then(d => { state.google.audit = d; })
    );
  }
  if (state.meta.campaigns.length > 0) {
    tasks.push(
      fetch(`${API}/audit/meta`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ campaigns: state.meta.campaigns, adsets: state.meta.adsets, ads: state.meta.ads }),
      }).then(r => r.json()).then(d => { state.meta.audit = d; })
    );
  }
  await Promise.all(tasks);
}

// ── Overview ──────────────────────────────────────────────────────────────────
function renderOverview() {
  const gc = state.google.campaigns;
  const mc = state.meta.campaigns;

  const totalSpend       = gc.reduce((s, c) => s + c.spend, 0)       + mc.reduce((s, c) => s + c.spend, 0);
  const totalClicks      = gc.reduce((s, c) => s + c.clicks, 0)      + mc.reduce((s, c) => s + c.clicks, 0);
  const totalImpressions = gc.reduce((s, c) => s + c.impressions, 0) + mc.reduce((s, c) => s + c.impressions, 0);
  const totalConversions = gc.reduce((s, c) => s + c.conversions, 0) + mc.reduce((s, c) => s + c.conversions, 0);

  document.getElementById("kpi-spend").textContent       = fmt.currency(totalSpend);
  document.getElementById("kpi-clicks").textContent      = fmt.number(totalClicks);
  document.getElementById("kpi-impressions").textContent = fmt.number(totalImpressions);
  document.getElementById("kpi-conversions").textContent = fmt.number(totalConversions);

  const ga = state.google.audit;
  const ma = state.meta.audit;
  document.getElementById("kpi-g-score").textContent = ga ? `${ga.score}/100` : state.googleConnected ? "—" : "Not connected";
  document.getElementById("kpi-m-score").textContent = ma ? `${ma.score}/100` : state.metaConnected   ? "—" : "Not connected";

  document.querySelectorAll(".kpi-card").forEach(c => c.classList.remove("loading"));

  renderCharts(gc, mc);
}

function renderCharts(gc, mc) {
  const gSpend = gc.reduce((s, c) => s + c.spend, 0);
  const mSpend = mc.reduce((s, c) => s + c.spend, 0);
  const gConv  = gc.reduce((s, c) => s + c.conversions, 0);
  const mConv  = mc.reduce((s, c) => s + c.conversions, 0);

  const chartDefaults = {
    plugins: { legend: { labels: { color: "#8b90a7" } } },
  };

  if (spendChart) spendChart.destroy();
  spendChart = new Chart(document.getElementById("spend-chart"), {
    type: "doughnut",
    data: {
      labels: ["Google Ads", "Meta Ads"],
      datasets: [{ data: [gSpend, mSpend], backgroundColor: ["#4285f4", "#0866ff"], borderWidth: 0 }],
    },
    options: { ...chartDefaults, cutout: "65%" },
  });

  if (convChart) convChart.destroy();
  convChart = new Chart(document.getElementById("conv-chart"), {
    type: "doughnut",
    data: {
      labels: ["Google Ads", "Meta Ads"],
      datasets: [{ data: [gConv, mConv], backgroundColor: ["#4285f4", "#0866ff"], borderWidth: 0 }],
    },
    options: { ...chartDefaults, cutout: "65%" },
  });
}

// ── Tables ────────────────────────────────────────────────────────────────────
function makeTable(cols, rows, emptyMsg = "No data") {
  if (!rows.length) return `<p class="loading-msg">${emptyMsg}</p>`;
  return `<table>
    <thead><tr>${cols.map(c => `<th>${c.label}</th>`).join("")}</tr></thead>
    <tbody>${rows.map(row => `<tr>${cols.map(c => `<td>${c.render(row)}</td>`).join("")}</tr>`).join("")}</tbody>
  </table>`;
}

function statusBadge(status) {
  const cls = status === "ENABLED" || status === "ACTIVE" ? "badge-enabled" :
              status === "PAUSED" ? "badge-paused" : "badge-active";
  return `<span class="badge ${cls}">${status}</span>`;
}

function renderGoogleTables() {
  const campCols = [
    { label: "Campaign",       render: r => r.name },
    { label: "Status",         render: r => statusBadge(r.status) },
    { label: "Type",           render: r => r.type },
    { label: "Spend",          render: r => fmt.currency(r.spend) },
    { label: "Clicks",         render: r => fmt.number(r.clicks) },
    { label: "CTR",            render: r => fmt.pct(r.ctr) },
    { label: "Avg CPC",        render: r => fmt.currency(r.avg_cpc) },
    { label: "Conversions",    render: r => r.conversions },
    { label: "Conv Rate",      render: r => fmt.pct(r.conversion_rate) },
    { label: "Cost/Conv",      render: r => r.cost_per_conversion > 0 ? fmt.currency(r.cost_per_conversion) : "—" },
  ];
  document.getElementById("google-campaigns-table").innerHTML =
    state.googleConnected ? makeTable(campCols, state.google.campaigns, "No campaigns found") : "<p class='loading-msg'>Google Ads not connected — see setup guide.</p>";

  const kwCols = [
    { label: "Keyword",     render: r => r.keyword },
    { label: "Match Type",  render: r => r.match_type },
    { label: "QS",          render: r => r.quality_score ?? "—" },
    { label: "Campaign",    render: r => r.campaign },
    { label: "Spend",       render: r => fmt.currency(r.spend) },
    { label: "Clicks",      render: r => fmt.number(r.clicks) },
    { label: "CTR",         render: r => fmt.pct(r.ctr) },
    { label: "Avg CPC",     render: r => fmt.currency(r.avg_cpc) },
    { label: "Conversions", render: r => r.conversions },
  ];
  document.getElementById("google-keywords-table").innerHTML =
    state.googleConnected ? makeTable(kwCols, state.google.keywords, "No keyword data") : "<p class='loading-msg'>Google Ads not connected.</p>";
}

function renderMetaTables() {
  const campCols = [
    { label: "Campaign",    render: r => r.name },
    { label: "Status",      render: r => statusBadge(r.status) },
    { label: "Objective",   render: r => r.objective },
    { label: "Spend",       render: r => fmt.currency(r.spend) },
    { label: "Reach",       render: r => fmt.number(r.reach) },
    { label: "Impressions", render: r => fmt.number(r.impressions) },
    { label: "Clicks",      render: r => fmt.number(r.clicks) },
    { label: "CTR",         render: r => fmt.pct(r.ctr) },
    { label: "CPC",         render: r => fmt.currency(r.cpc) },
    { label: "Frequency",   render: r => Number(r.frequency).toFixed(2) },
    { label: "Conversions", render: r => r.conversions },
  ];
  document.getElementById("meta-campaigns-table").innerHTML =
    state.metaConnected ? makeTable(campCols, state.meta.campaigns, "No campaigns found") : "<p class='loading-msg'>Meta Ads not connected — see setup guide.</p>";

  const adsetCols = [
    { label: "Ad Set",       render: r => r.name },
    { label: "Status",       render: r => statusBadge(r.status) },
    { label: "Optimization", render: r => r.optimization_goal },
    { label: "Daily Budget", render: r => r.daily_budget > 0 ? fmt.currency(r.daily_budget) : "—" },
    { label: "Spend",        render: r => fmt.currency(r.spend) },
    { label: "Reach",        render: r => fmt.number(r.reach) },
    { label: "Frequency",    render: r => Number(r.frequency).toFixed(2) },
    { label: "CTR",          render: r => fmt.pct(r.ctr) },
    { label: "CPC",          render: r => fmt.currency(r.cpc) },
  ];
  document.getElementById("meta-adsets-table").innerHTML =
    state.metaConnected ? makeTable(adsetCols, state.meta.adsets, "No ad set data") : "<p class='loading-msg'>Meta Ads not connected.</p>";
}

// ── Audit Report ──────────────────────────────────────────────────────────────
function renderAudit() {
  renderPlatformAudit("google", state.google.audit);
  renderPlatformAudit("meta",   state.meta.audit);
}

function renderPlatformAudit(platform, audit) {
  const circle = document.getElementById(`${platform}-score-circle`);
  const grade  = document.getElementById(`${platform}-grade`);
  const issues = document.getElementById(`${platform}-issues`);
  const recs   = document.getElementById(`${platform}-recs`);
  const breakdown = document.getElementById(`${platform}-breakdown`);
  const connected = platform === "google" ? state.googleConnected : state.metaConnected;

  if (!connected) {
    circle.textContent = "—";
    grade.textContent  = "Not connected";
    issues.innerHTML   = "<li>Connect your account to see audit results.</li>";
    recs.innerHTML     = "";
    return;
  }

  if (!audit) {
    circle.textContent = "—";
    grade.textContent  = "Loading...";
    return;
  }

  circle.textContent = audit.score;
  circle.className   = `score-circle grade-${audit.grade.toLowerCase()}`;
  grade.textContent  = `Grade: ${audit.grade}`;

  issues.innerHTML = audit.issues.length
    ? audit.issues.map(i => `<li>${i}</li>`).join("")
    : "<li>No issues found 🎉</li>";

  recs.innerHTML = audit.recommendations.length
    ? audit.recommendations.map(r => `<li>${r}</li>`).join("")
    : "";

  if (audit.breakdown) {
    const bd = audit.breakdown;
    breakdown.innerHTML = Object.entries(bd).map(([k, v]) =>
      `<div class="bd-item">${k.replace(/_/g, " ")}<span>${typeof v === "number" && k.includes("spend") ? fmt.currency(v) : fmt.number(v)}</span></div>`
    ).join("");
  }
}

// ── Boot ──────────────────────────────────────────────────────────────────────
loadAll();
