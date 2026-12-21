const tokenKey = "erica_session_token";
const byId = (id) => document.getElementById(id);
let token = sessionStorage.getItem(tokenKey);

function showSession(active) {
  byId("login-panel").hidden = active;
  byId("session-panel").hidden = !active;
}
function message(text) { byId("message").textContent = text; }

async function api(path, options = {}) {
  const headers = { ...(options.headers || {}) };
  if (token) headers.Authorization = `Bearer ${token}`;
  if (options.body) headers["Content-Type"] = "application/json";
  const response = await fetch(path, { ...options, headers, cache: "no-store" });
  if (response.status === 401 && token) {
    sessionStorage.removeItem(tokenKey); token = null; showSession(false);
  }
  if (!response.ok) {
    let detail = "Request failed.";
    try { detail = (await response.json()).detail || detail; } catch {}
    throw new Error(detail);
  }
  return response.status === 204 ? null : response.json();
}

async function refreshSession() {
  if (!token) { showSession(false); return; }
  try {
    const state = await api("/v1/session");
    showSession(true);
    byId("session-status").textContent = `Private memory unlocked. Session expires in about ${Math.ceil(state.expires_in / 60)} minutes.`;
    await loadMemories();
  } catch (error) { message(error.message); }
}

async function loadMemories() {
  const data = await api("/v1/memory?limit=30");
  const list = byId("memories");
  list.replaceChildren();
  for (const item of data.items) {
    const li = document.createElement("li");
    const content = document.createElement("p");
    content.textContent = item.content;
    const meta = document.createElement("small");
    meta.textContent = `${item.category} · ${new Date(item.created_at).toLocaleString()}`;
    li.append(content, meta); list.append(li);
  }
  if (!data.items.length) {
    const li = document.createElement("li"); li.textContent = "No saved memories yet."; list.append(li);
  }
}

byId("login-form").addEventListener("submit", async (event) => {
  event.preventDefault(); message("Authenticating…");
  const password = byId("password").value;
  try {
    const result = await api("/v1/session", { method: "POST", body: JSON.stringify({ password }) });
    token = result.access_token; sessionStorage.setItem(tokenKey, token);
    byId("password").value = ""; message("Authenticated."); await refreshSession();
  } catch (error) { message(error.message); }
  finally { byId("password").value = ""; }
});

byId("memory-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  try {
    await api("/v1/memory", { method: "POST", body: JSON.stringify({
      content: byId("memory").value, category: byId("category").value
    }) });
    byId("memory").value = ""; message("Memory saved."); await loadMemories();
  } catch (error) { message(error.message); }
});

byId("refresh").addEventListener("click", () => loadMemories().catch((error) => message(error.message)));
byId("logout").addEventListener("click", async () => {
  try { await api("/v1/session", { method: "DELETE" }); } catch {}
  sessionStorage.removeItem(tokenKey); token = null; showSession(false); message("Session locked.");
});

refreshSession();
