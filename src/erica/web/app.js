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

async function loadClients() {
  const data = await api("/v1/clients");
  const list = byId("clients");
  list.replaceChildren();
  for (const client of data.clients) {
    const li = document.createElement("li");
    const label = document.createElement("span");
    label.textContent = `${client.client_label} · project: ${client.project_id}`;
    const revoke = document.createElement("button");
    revoke.className = "secondary";
    revoke.textContent = "Revoke";
    revoke.addEventListener("click", async () => {
      try {
        await api(`/v1/clients/${encodeURIComponent(client.session_id)}`, { method: "DELETE" });
        message("Client access revoked."); await loadClients();
      } catch (error) { message(error.message); }
    });
    li.append(label, revoke); list.append(li);
  }
  if (!data.clients.length) {
    const li = document.createElement("li"); li.textContent = "No paired clients."; list.append(li);
  }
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
    meta.textContent = `${item.category} · ${item.project_id || "unassigned"} · ${new Date(item.created_at).toLocaleString()}`;
    li.append(content, meta); list.append(li);
  }
  if (!data.items.length) {
    const li = document.createElement("li"); li.textContent = "No saved memories yet."; list.append(li);
  }
}

async function refreshSession() {
  if (!token) { showSession(false); return; }
  try {
    const state = await api("/v1/session");
    showSession(true);
    byId("session-status").textContent = `Owner session. Expires in about ${Math.ceil(state.expires_in / 60)} minutes.`;
    await loadMemories();
    await loadClients();
  } catch (error) { message(error.message); }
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

byId("pairing-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  try {
    const result = await api("/v1/pairings", {
      method: "POST",
      body: JSON.stringify({
        project_id: byId("project-id").value.trim(),
        client_label: byId("client-label").value.trim(),
      }),
    });
    byId("pairing-code").textContent = result.pairing_code;
    byId("pairing-result").hidden = false;
    byId("pairing-expiry").textContent = `One use · expires in ${Math.ceil(result.expires_in / 60)} minutes · project: ${result.project_id}`;
    message("One-time pairing code created. Give it only to the intended client.");
  } catch (error) { message(error.message); }
});

byId("memory-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  try {
    await api("/v1/memory", { method: "POST", body: JSON.stringify({
      content: byId("memory").value, category: byId("category").value,
      project_id: byId("memory-project").value.trim() || null,
    }) });
    byId("memory").value = ""; message("Memory saved."); await loadMemories();
  } catch (error) { message(error.message); }
});

byId("refresh").addEventListener("click", () => {
  Promise.all([loadMemories(), loadClients()]).catch((error) => message(error.message));
});
byId("logout").addEventListener("click", async () => {
  try { await api("/v1/session", { method: "DELETE" }); } catch {}
  sessionStorage.removeItem(tokenKey); token = null; showSession(false); message("Session locked.");
  byId("pairing-result").hidden = true;
});

refreshSession();
