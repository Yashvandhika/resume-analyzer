pdfjsLib.GlobalWorkerOptions.workerSrc = "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js";
const $ = id => document.getElementById(id);
let SKILLS = [];
fetch("skills.json").then(r => r.json()).then(d => SKILLS = d);

const esc = s => s.replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const rx = a => a.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");

function findSkills(text) {
  text = text.toLowerCase().replace(/\s+/g, " ");
  const found = new Set();
  for (const s of SKILLS)
    for (const a of s.aliases)
      if (new RegExp("(?<![a-z0-9+#])" + rx(a) + "(?![a-z0-9+#])").test(text)) { found.add(s.name); break; }
  return found;
}

async function pdfToText(file) {
  const pdf = await pdfjsLib.getDocument({ data: await file.arrayBuffer() }).promise;
  let out = "";
  for (let i = 1; i <= pdf.numPages; i++) {
    const page = await pdf.getPage(i);
    out += (await page.getTextContent()).items.map(t => t.str).join(" ") + "\n";
  }
  return out;
}

function show(msg) { $("error").textContent = msg; $("error").hidden = !msg; }

$("go").onclick = async () => {
  show(""); $("results").innerHTML = "";
  let resume = $("resume").value.trim(); const jd = $("jd").value.trim();
  try { const f = $("pdf").files[0]; if (f) resume = await pdfToText(f); }
  catch { return show("Sorry, I couldn't read that PDF. Try pasting the text instead."); }
  if (!resume || !jd) return show("Please give me both a resume and a job description.");

  const have = findSkills(resume), need = findSkills(jd);
  const matched = [...need].filter(s => have.has(s)).sort();
  const missing = SKILLS.filter(s => need.has(s.name) && !have.has(s.name));
  const extra = [...have].filter(s => !need.has(s)).sort();
  const score = need.size ? Math.round(100 * matched.length / need.size) : 0;

  $("results").innerHTML = `
  <div class="card"><div class="score">${score}%</div><div class="bar"><div style="width:${score}%"></div></div>
    <p>You match ${matched.length} of ${need.size} skills found in the job description.</p></div>
  <div class="card"><h3>✅ Matching skills</h3>${matched.map(s => `<span class="chip ok">${esc(s)}</span>`).join("") || "<p>None found yet.</p>"}</div>
  <div class="card"><h3>❌ Missing skills & how to learn them</h3>${
    missing.map(m => `<div class="res"><div><b>${esc(m.name)}</b><br><small>${esc(m.category)}</small></div><a href="${m.url}" target="_blank" rel="noopener">Learn it →</a></div>`).join("")
    || "<p>🎉 Nothing missing. You match everything!</p>"}</div>
  ${extra.length ? `<div class="card"><h3>➕ Bonus skills you have</h3>${extra.map(s => `<span class="chip extra">${esc(s)}</span>`).join("")}</div>` : ""}`;
  $("results").scrollIntoView({ behavior: "smooth" });
};
