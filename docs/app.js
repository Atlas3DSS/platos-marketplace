/* Plato's Marketplace Interactive Playground — Zero External Dependencies */
(function () {
  "use strict";

  const TLPQ_DIALS = {
    POCKET_R1: { rank: 1, bits: "00", size_kb: 66.02, fit_s: 9.47, gain: 0.03182, note: "Ultra-light mobile/WebGPU voice pack" },
    BALANCED_KNEE_R2: { rank: 2, bits: "01", size_kb: 92.03, fit_s: 9.21, gain: 0.04440, note: "Default sweet spot: 36/36 wins across 3 labs, smaller than 1 JPEG" },
    HIGH_FIDELITY_R4: { rank: 4, bits: "10", size_kb: 144.06, fit_s: 9.25, gain: 0.07249, note: "Studio narration & dense literary cadence" }
  };

  // Measured enwik8 instantaneous Shannon-entropy gate H(P_flea) <= tau (monkey-fleas; RTX 3090, 3,600 steps, 65,536 held-out bytes)
  // Note: tau=0.5..2.0 are measured on enwik8; tau=2.5 is extrapolated.
  const GATE_TABLE = {
    "0.5": { solo: 15.7, wake: 84.3, delta_bpb: "+0.00039" },
    "1":   { solo: 23.0, wake: 77.0, delta_bpb: "+0.00497" },
    "1.5": { solo: 31.4, wake: 68.6, delta_bpb: "+0.01546" },
    "2":   { solo: 41.3, wake: 58.7, delta_bpb: "+0.02943" },
    "2.5": { solo: 52.0, wake: 48.0, delta_bpb: "+0.05200 (extrap)" }
  };

  // SYNTHETIC / ILLUSTRATIVE DEMO ENTROPIES ONLY (not measured enwik8 model outputs).
  // Kept separate from GATE_TABLE so the interactive widget illustrates threshold flipping without conflating demo numbers with empirical logits.
  const GATE_SAMPLE_TOKENS_SYNTHETIC_DEMO = [
    ["The", 0.42], ["130-year-old", 2.15], ["fish", 0.85], ["swam", 1.12], ["quietly", 1.38],
    ["beneath", 0.74], ["the", 0.18], ["Upper", 1.88], ["Missouri", 0.55], ["dams", 1.42],
    ["while", 0.48], ["cryogenic", 2.34], ["LOXSAT", 2.61], ["oxygen", 0.92], ["waited", 1.24],
    ["in", 0.21], ["low", 0.65], ["Earth", 0.31], ["orbit.", 0.29]
  ];

  const BRIDGE_DATA = {
    q4l3: "PASS (att-6ff712f3 & att-dae0adc1): k=64 INT4 core = 2.125 KB -> 97.92% (141/144) zero-shot transfer; Exp 10 norm-conserved live logit steering closed CB4 (0/12 -> 7/12 beat base, 83x smaller shock).",
    g4q4: "PASS (att-dae0adc1, X10_G4a): k=128 INT4 core = 8.25 KB -> net-negative live steering in BOTH directions across 5:1 sliding Gemma-4-E4B <-> GatedDeltaNet Qwen3.5-4B (-0.00066 & -0.00630 vs CB4 +0.055/+0.526).",
    dead: "FALSIFIED (att-cd293667): Naive 1.41 MB global Wikipedia Ridge collar capped cosine at 0.22-0.38 and beat frozen Llama-3-3B base 0/12 times. Never ship a single global flat collar."
  };

  let DATA = null;
  let currentStoryId = null;
  let activeDial = "BALANCED_KNEE_R2";

  function el(tag, cls, txt) {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (txt !== undefined) n.textContent = txt;
    return n;
  }

  function renderStories() {
    const tabs = document.getElementById("story-tabs");
    tabs.innerHTML = "";
    DATA.stories.forEach((st) => {
      const b = el("button", "story-btn" + (st.id === currentStoryId ? " active" : ""));
      b.appendChild(el("div", "s-meta", `${st.date} · ${st.tag}`));
      b.appendChild(el("div", "s-head", st.headline));
      b.onclick = () => { currentStoryId = st.id; renderStories(); renderVoices(); };
      tabs.appendChild(b);
    });
    const cur = DATA.stories.find((s) => s.id === currentStoryId);
    document.getElementById("story-brief").innerHTML =
      `<strong>Neutral NO_MASK Prompt Fed Identically to Base &amp; All 8 Laces (${cur.date}):</strong> ${cur.summary}`;
  }

  function audioFor(clipId) {
    const found = (DATA.audio_clips || []).find((c) => c.clip_id === clipId);
    return found ? found.audio_relpath : null;
  }

  function renderVoices() {
    const baseBox = document.getElementById("base-box");
    const baseTxt = (DATA.base_reactions || {})[currentStoryId] || "";
    const baseAudio = audioFor(`base__${currentStoryId}`);
    baseBox.innerHTML = "";
    const bt = el("div", "voice-top");
    bt.appendChild(el("div", "voice-name", "Frozen Base Model — Flat Average (0 KB Lace)"));
    bt.appendChild(el("span", "region-badge", "0 KB · No Lace · Neutral Baseline"));
    baseBox.appendChild(bt);
    baseBox.appendChild(el("div", "quote-text", baseTxt));
    if (baseAudio) {
      const ar = el("div", "audio-row");
      const au = document.createElement("audio");
      au.controls = true; au.preload = "none"; au.src = baseAudio;
      ar.appendChild(au);
      baseBox.appendChild(ar);
    }

    const grid = document.getElementById("voice-grid");
    grid.innerHTML = "";
    DATA.voices.forEach((v) => {
      const c = el("div", "voice-card");
      c.style.borderTop = `3px solid ${v.color || "#A44CA3"}`;

      const top = el("div", "voice-top");
      const left = el("div");
      left.appendChild(el("div", "voice-name", `${v.name} (${v.years})`));
      left.appendChild(el("div", "muted", `${v.country} · ${v.work}`));
      top.appendChild(left);
      top.appendChild(el("span", "region-badge", v.region));
      c.appendChild(top);

      const q = el("div", "quote-text", (v.reactions || {})[currentStoryId] || "");
      q.style.borderLeftColor = v.color || "#A44CA3";
      c.appendChild(q);

      const ap = audioFor(`${v.key}__${currentStoryId}`);
      if (ap) {
        const ar = el("div", "audio-row");
        const au = document.createElement("audio");
        au.controls = true; au.preload = "none"; au.src = ap;
        ar.appendChild(au);
        c.appendChild(ar);
      }

      const meta = el("div", "chip-row");
      meta.appendChild(el("span", "chip size", `${v.lace_kb} KB INT4 Lace (87,000× smaller)`));
      meta.appendChild(el("span", "chip size", `Own NLL ${v.own_nll_gain >= 0 ? "+" : ""}${v.own_nll_gain.toFixed(3)} nats`));
      c.appendChild(meta);

      if (v.pop_and_lift) {
        const pr = el("div", "chip-row");
        pr.appendChild(el("span", "muted", "Popped:"));
        (v.pop_and_lift.popped_tokens || []).slice(0, 4).forEach((t) => {
          pr.appendChild(el("span", "chip pop", `-${t.token}`));
        });
        c.appendChild(pr);

        const lr = el("div", "chip-row");
        lr.appendChild(el("span", "muted", "Lifted:"));
        (v.pop_and_lift.lifted_tokens || []).slice(0, 4).forEach((t) => {
          lr.appendChild(el("span", "chip lift", `+${t.token}`));
        });
        c.appendChild(lr);
      }

      grid.appendChild(c);
    });

    const bgrid = document.getElementById("blend-grid");
    bgrid.innerHTML = "";
    (DATA.blends || []).forEach((bl) => {
      const c = el("div", "voice-card");
      c.style.borderTop = "3px solid #AFE168";
      const top = el("div", "voice-top");
      top.appendChild(el("div", "voice-name", bl.name));
      top.appendChild(el("span", "region-badge", bl.region));
      c.appendChild(top);
      const st = DATA.stories.find((s) => s.id === bl.story_id);
      c.appendChild(el("div", "muted", `Reacting to: ${st ? st.headline : bl.story_id}`));
      c.appendChild(el("div", "quote-text", bl.reaction));
      const ap = audioFor(`${bl.key}__${bl.story_id}`);
      if (ap) {
        const au = document.createElement("audio");
        au.controls = true; au.preload = "none"; au.src = ap;
        c.appendChild(au);
      }
      const mr = el("div", "chip-row");
      mr.appendChild(el("span", "chip size", `${bl.total_lace_kb} KB Dual-Lace (0 retraining)`));
      c.appendChild(mr);
      bgrid.appendChild(c);
    });
  }

  function renderTLPQ() {
    const d = TLPQ_DIALS[activeDial];
    const count = parseInt(document.getElementById("pack-count").value, 10);
    document.getElementById("pack-count-val").textContent = String(count);
    const totalMb = (d.size_kb * count) / 1024;
    const baseGb = 8.0;
    const pct = Math.min(100, Math.max(2, (totalMb / 100) * 100));
    document.getElementById("tlpq-kpis").innerHTML = `
      <div class="kpi"><div class="k-label">2-Bit Dial</div><div class="k-val">${d.bits} (r=${d.rank})</div></div>
      <div class="kpi"><div class="k-label">Per Voice Pack</div><div class="k-val">${d.size_kb} KB</div></div>
      <div class="kpi"><div class="k-label">${count} Voices Total</div><div class="k-val">${totalMb.toFixed(2)} MB</div></div>
      <div class="kpi"><div class="k-label">Measured NLL Gain</div><div class="k-val">+${d.gain.toFixed(4)}</div></div>
    `;
    document.getElementById("tlpq-note").textContent =
      `${d.note} · ${count} full global voice packs = ${totalMb.toFixed(2)} MB vs ${(baseGb * count).toFixed(0)} GB for ${count} full fine-tuned 4B models.`;
    document.getElementById("tlpq-bar").style.width = `${pct}%`;
  }

  function renderGate() {
    const tau = parseFloat(document.getElementById("tau-slider").value);
    document.getElementById("tau-val").textContent = tau.toFixed(1);
    const key = String(tau);
    const row = GATE_TABLE[key] || GATE_TABLE["1.5"];
    document.getElementById("gate-kpis").innerHTML = `
      <div class="kpi"><div class="k-label">Flea Solo ($0)</div><div class="k-val" style="color:var(--pass)">${row.solo}%</div></div>
      <div class="kpi"><div class="k-label">Wake Big Model</div><div class="k-val" style="color:var(--k-rose)">${row.wake}%</div></div>
      <div class="kpi"><div class="k-label">Measured Δ bpb</div><div class="k-val">${row.delta_bpb}</div></div>
    `;
    const st = document.getElementById("gate-stream");
    st.innerHTML = "";
    st.appendChild(el("span", "muted", "Synthetic/illustrative demo entropies (not measured enwik8 logits): "));
    GATE_SAMPLE_TOKENS_SYNTHETIC_DEMO.forEach(([w, h]) => {
      const wake = h > tau;
      const p = el("span", "tok-pill " + (wake ? "wake" : "cruise"), `${w} (${h.toFixed(1)}b·${wake ? "1" : "0"})`);
      st.appendChild(p);
    });
  }

  function renderFuzz() {
    const n = parseInt(document.getElementById("fuzz-slider").value, 10);
    const dCont = Math.max(0, Math.log2(Math.max(1, n / 12.5)));
    const dSafe = Math.floor(dCont);
    const facets = Math.pow(2, Math.min(dSafe, 16));
    const minFuzzPct = Math.max(3.5, (12.5 / Math.max(n, 12.5)) * 100);
    let verdict = "";
    if (dSafe < 2) {
      verdict = "TOO SPARSE — ALL ECHOES: Cannot map an individual voice cleanly (like a 2,000-year-old figure). Use multi-witness Kaleidoscope averaging only.";
    } else if (dSafe <= 6) {
      verdict = "LOSSY PROJECTION WITHIN FUZZ: Clean enough for a consenting personal-diary inner voice or survey facet — always lagged, biased by what you last chose to poke it with, >=3.5% minimum fuzz. Never call it a 'digital twin'.";
    } else {
      verdict = "HIGH-RESOLUTION ATLAS: Supports rich regional/stylistic charts — still strictly lossy (>=3.5% irreducible fuzz floor) and requires Verified Ledger for exact facts.";
    }
    document.getElementById("fuzz-kpis").innerHTML = `
      <div class="kpi"><div class="k-label">Dataset Size N</div><div class="k-val">${n.toLocaleString()}</div></div>
      <div class="kpi"><div class="k-label">Safe Splits d*</div><div class="k-val">${dSafe} bits</div></div>
      <div class="kpi"><div class="k-label">Max Reliable Facets</div><div class="k-val">${facets.toLocaleString()}</div></div>
      <div class="kpi"><div class="k-label">Min Irreducible Fuzz</div><div class="k-val">&gt;=${minFuzzPct.toFixed(1)}%</div></div>
    `;
    document.getElementById("fuzz-verdict").textContent = verdict;
  }

  function renderTokenizer() {
    const txt = document.getElementById("tok-input").value || "";
    const words = txt.match(/<[^>]+>|[A-Za-z]+|[0-9]+|[^\sA-Za-z0-9]/g) || [];
    const flatSet = new Set(words);
    const quotSet = new Set();
    const prev = document.getElementById("tok-preview");
    prev.innerHTML = "";
    words.slice(0, 32).forEach((w) => {
      let root = w, cls = "0", isL0 = false;
      if (w.startsWith("<") && w.endsWith(">")) { root = `L0:${w}`; cls = "tag"; isL0 = true; }
      else if (/[A-Za-z]/.test(w)) {
        root = w.toLowerCase();
        if (w === root) cls = "0:lo";
        else if (w[0] === w[0].toUpperCase() && w.slice(1) === w.slice(1).toLowerCase()) cls = "1:Ti";
        else if (w === w.toUpperCase()) cls = "2:UP";
        else cls = "3:mx";
      }
      quotSet.add(root);
      const pill = el("span", "tok-pill " + (isL0 ? "wake" : "cruise"), `${root} [${cls}]`);
      prev.appendChild(pill);
    });
    const dedup = flatSet.size ? ((1 - quotSet.size / flatSet.size) * 100).toFixed(1) : "0.0";
    document.getElementById("tok-kpis").innerHTML = `
      <div class="kpi"><div class="k-label">Flat Unique Types</div><div class="k-val">${flatSet.size}</div></div>
      <div class="kpi"><div class="k-label">Quotient Roots</div><div class="k-val" style="color:var(--pass)">${quotSet.size}</div></div>
      <div class="kpi"><div class="k-label">Vocab Dedup Saved</div><div class="k-val">${dedup}%</div></div>
    `;
  }

  function renderGuardrails() {
    const g = document.getElementById("guardrail-grid");
    g.innerHTML = "";
    (DATA.guardrails || []).forEach((gr) => {
      const c = el("div", "guard-card");
      c.appendChild(el("h4", "", `${gr.id}: ${gr.title}`));
      c.appendChild(el("div", "muted", `Receipt: ${gr.receipt} · ${gr.what_broke}`));
      const fix = el("div", "guard-fix");
      fix.innerHTML = `<strong>Product Guardrail:</strong> ${gr.designer_rule} · <a href="${gr.repo}" target="_blank" rel="noopener">Evidence Repo →</a>`;
      c.appendChild(fix);
      g.appendChild(c);
    });
  }

  function wireControls() {
    document.querySelectorAll("#tlpq-btns button").forEach((b) => {
      b.onclick = () => {
        document.querySelectorAll("#tlpq-btns button").forEach((x) => x.classList.remove("active"));
        b.classList.add("active");
        activeDial = b.dataset.dial;
        renderTLPQ();
      };
    });
    document.getElementById("pack-count").oninput = renderTLPQ;
    document.getElementById("tau-slider").oninput = renderGate;
    document.getElementById("fuzz-slider").oninput = renderFuzz;
    document.querySelectorAll("#fuzz-presets button").forEach((b) => {
      b.onclick = () => {
        document.querySelectorAll("#fuzz-presets button").forEach((x) => x.classList.remove("active"));
        b.classList.add("active");
        document.getElementById("fuzz-slider").value = b.dataset.n;
        renderFuzz();
      };
    });
    document.getElementById("tok-input").oninput = renderTokenizer;

    document.querySelectorAll("#bridge-btns button").forEach((b) => {
      b.onclick = () => {
        document.querySelectorAll("#bridge-btns button").forEach((x) => x.classList.remove("active"));
        b.classList.add("active");
        document.getElementById("bridge-readout").textContent = BRIDGE_DATA[b.dataset.pair];
      };
    });
    document.getElementById("bridge-readout").textContent = BRIDGE_DATA.q4l3;

    const vlOut = document.getElementById("vl-readout");
    const setVL = (locked) => {
      document.getElementById("vl-lock-btn").classList.toggle("active", locked);
      document.getElementById("vl-prompt-btn").classList.toggle("active", !locked);
      if (locked) {
        vlOut.style.color = "var(--pass)";
        vlOut.textContent = "ExecVL LOCKED: 0.0% wrong-nudge flips (Qwen3.5-4B & Gemma-4-E4B), 24/24 tamper-rejected SHA-256 SQLite ledger. Exact dates & diary facts never drift.";
      } else {
        vlOut.style.color = "var(--flop)";
        vlOut.textContent = "PROMPT-ONLY LEAKY: 55.5%–96.9% wrong-nudge sycophantic flips across 4 model families (att-atlas-anthro-bench). Never rely on prompt text for exact facts.";
      }
    };
    document.getElementById("vl-lock-btn").onclick = () => setVL(true);
    document.getElementById("vl-prompt-btn").onclick = () => setVL(false);
    setVL(true);
  }

  async function init() {
    wireControls();
    renderTLPQ();
    renderGate();
    renderFuzz();
    renderTokenizer();
    const resp = await fetch("marketplace_data.json");
    DATA = await resp.json();
    currentStoryId = DATA.stories[0].id;
    renderStories();
    renderVoices();
    renderGuardrails();
  }

  init().catch((err) => {
    document.getElementById("voice-grid").textContent = "Failed to load marketplace_data.json: " + err;
  });
})();
