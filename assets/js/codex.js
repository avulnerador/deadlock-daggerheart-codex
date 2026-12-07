/* ==========================================================================
   Codex Interactive Logic (Index Filtering, HP/Stress Tracker, GM Notes)
   ========================================================================== */

(function () {
  "use strict";

  function initIndexPage() {
    const grid = document.getElementById("heroesGrid");
    if (!grid) return;

    const cards = Array.from(grid.querySelectorAll(".hero-card"));
    const searchInput = document.getElementById("filterSearch");
    const tierSelect = document.getElementById("filterTier");
    const typeSelect = document.getElementById("filterType");
    const roleSelect = document.getElementById("filterRole");
    const factionSelect = document.getElementById("filterFaction");
    const resetBtn = document.getElementById("filterReset");
    const countEl = document.getElementById("filterCount");
    const emptyEl = document.getElementById("emptyState");

    function applyFilters() {
      const q = (searchInput?.value || "").trim().toLowerCase();
      const tier = tierSelect?.value || "all";
      const type = typeSelect?.value || "all";
      const role = roleSelect?.value || "all";
      const faction = factionSelect?.value || "all";

      const visible = [];
      cards.forEach((card) => {
        const hay = (card.dataset.search || "").toLowerCase();
        const matchQ = !q || hay.includes(q);
        const matchTier = tier === "all" || card.dataset.tier === tier;
        const matchType = type === "all" || card.dataset.type === type;
        const matchRole = role === "all" || card.dataset.role === role;
        const matchFaction = faction === "all" || card.dataset.faction === faction;

        const show = matchQ && matchTier && matchType && matchRole && matchFaction;
        card.style.display = show ? "" : "none";
        if (show) visible.push(card);
      });

      if (countEl) {
        countEl.textContent = String(visible.length);
      }
      if (emptyEl) {
        emptyEl.style.display = visible.length === 0 ? "block" : "none";
      }
      if (window.CodexMotion) {
        window.CodexMotion.pulseCards(visible.slice(0, 18));
        window.CodexMotion.refreshScroll();
      }
    }

    [searchInput, tierSelect, typeSelect, roleSelect, factionSelect].forEach((el) => {
      if (!el) return;
      const evt = el.tagName === "INPUT" ? "input" : "change";
      el.addEventListener(evt, applyFilters);
    });

    if (resetBtn) {
      resetBtn.addEventListener("click", () => {
        if (searchInput) searchInput.value = "";
        if (tierSelect) tierSelect.value = "all";
        if (typeSelect) typeSelect.value = "all";
        if (roleSelect) roleSelect.value = "all";
        if (factionSelect) factionSelect.value = "all";
        applyFilters();
      });
    }

    // Export all GM notes saved across characters
    const exportAllBtn = document.getElementById("exportAllNotesBtn");
    if (exportAllBtn) {
      exportAllBtn.addEventListener("click", () => {
        const heroes = window.CODEX_HEROES || [];
        const lines = ["# Códice da Maçã Maldita — Notas de Campanha do Mestre\n"];
        let found = 0;
        heroes.forEach((h) => {
          const note = localStorage.getItem("dh_notes_" + h.slug);
          if (note && note.trim()) {
            found++;
            lines.push(`## ${h.name} (${h.medieval_title}) — Tier ${h.tier} ${h.type}`);
            lines.push(note.trim() + "\n");
          }
        });
        if (found === 0) {
          alert("Nenhuma anotação pessoal salva ainda. Abra qualquer personagem e escreva na seção Observações!");
          return;
        }
        downloadText("notas_campanha_deadlock_daggerheart.md", lines.join("\n"));
      });
    }
  }

  function initCharacterPage() {
    const card = document.querySelector(".dh-card[data-slug]");
    if (!card) return;

    const slug = card.dataset.slug;
    const trackerKey = "dh_tracker_" + slug;
    const notesKey = "dh_notes_" + slug;

    // 1. HP & Stress Pip Checkboxes
    const pips = Array.from(card.querySelectorAll(".dh-pip"));
    let savedState = { hp: 0, stress: 0 };
    try {
      const raw = localStorage.getItem(trackerKey);
      if (raw) savedState = JSON.parse(raw);
    } catch (_) {}

    function renderPips() {
      let hpIdx = 0;
      let stIdx = 0;
      pips.forEach((pip) => {
        const kind = pip.dataset.kind;
        if (kind === "hp") {
          hpIdx++;
          pip.classList.toggle("is-checked", hpIdx <= (savedState.hp || 0));
          pip.setAttribute("aria-pressed", hpIdx <= (savedState.hp || 0) ? "true" : "false");
        } else {
          stIdx++;
          pip.classList.toggle("is-checked", stIdx <= (savedState.stress || 0));
          pip.setAttribute("aria-pressed", stIdx <= (savedState.stress || 0) ? "true" : "false");
        }
      });
    }

    pips.forEach((pip) => {
      pip.addEventListener("click", () => {
        const kind = pip.dataset.kind;
        const idx = Number(pip.dataset.index || "1");
        const current = savedState[kind] || 0;
        savedState[kind] = current === idx ? idx - 1 : idx;
        try {
          localStorage.setItem(trackerKey, JSON.stringify(savedState));
        } catch (_) {}
        renderPips();
      });
    });

    const resetTrackerBtn = document.getElementById("resetTrackerBtn");
    if (resetTrackerBtn) {
      resetTrackerBtn.addEventListener("click", () => {
        savedState = { hp: 0, stress: 0 };
        try {
          localStorage.removeItem(trackerKey);
        } catch (_) {}
        renderPips();
      });
    }

    renderPips();

    // 2. Toggle Deadlock Origin Badges
    const sourceToggle = document.getElementById("toggleDeadlockSource");
    if (sourceToggle) {
      sourceToggle.addEventListener("change", () => {
        card.classList.toggle("hide-source", !sourceToggle.checked);
      });
    }

    // 3. Print Stat Block
    const printBtn = document.getElementById("printSheetBtn");
    if (printBtn) {
      printBtn.addEventListener("click", () => window.print());
    }

    // 4. GM Campaign Notes Auto-Save + Single Export
    const notesArea = document.getElementById("gmNotesTextarea");
    const statusEl = document.getElementById("gmNotesStatus");
    const exportCharBtn = document.getElementById("exportCharNotesBtn");

    if (notesArea) {
      try {
        const existing = localStorage.getItem(notesKey);
        if (existing) notesArea.value = existing;
      } catch (_) {}

      let timer = null;
      notesArea.addEventListener("input", () => {
        if (statusEl) statusEl.textContent = "Salvando...";
        clearTimeout(timer);
        timer = setTimeout(() => {
          try {
            localStorage.setItem(notesKey, notesArea.value);
            if (statusEl) statusEl.textContent = "Salvo localmente no navegador";
          } catch (_) {
            if (statusEl) statusEl.textContent = "Erro ao salvar";
          }
        }, 220);
      });
    }

    if (exportCharBtn && notesArea) {
      exportCharBtn.addEventListener("click", () => {
        const title = document.querySelector(".char-header h1")?.textContent || slug;
        const body = `# ${title} — Anotações da Campanha\n\n${notesArea.value || "(Sem anotações ainda)"}\n`;
        downloadText(`notas_${slug}.md`, body);
      });
    }

    // 5. Keyboard Prev/Next Character Navigation
    const prevLink = document.getElementById("prevCharLink");
    const nextLink = document.getElementById("nextCharLink");
    document.addEventListener("keydown", (e) => {
      const tag = (document.activeElement && document.activeElement.tagName) || "";
      if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT") return;
      if (e.key === "ArrowLeft" && prevLink) prevLink.click();
      if (e.key === "ArrowRight" && nextLink) nextLink.click();
    });
  }

  function downloadText(filename, content) {
    const blob = new Blob([content], { type: "text/markdown;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    a.remove();
    URL.revokeObjectURL(url);
  }

  document.addEventListener("DOMContentLoaded", () => {
    initIndexPage();
    initCharacterPage();
  });
})();
