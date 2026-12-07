#!/usr/bin/env python3
"""
Generate index.html, assets/js/hero-data.js, and 44 personagens/<slug>.html
from data/heroes_codex.json.
Uses relative links everywhere so both file:// and HTTP servers work cleanly.
"""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "heroes_codex.json"
OUT_HEROES_DIR = ROOT / "personagens"

GSAP_CDN = "https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"
SCROLLTRIGGER_CDN = "https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/ScrollTrigger.min.js"
FONTS_LINK = (
    "https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700"
    "&family=Cinzel:wght@600;700;800"
    "&family=Crimson+Pro:ital,wght@0,400;0,600;1,400"
    "&family=Inter:wght@400;500;600&display=swap"
)


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def role_class(role: str) -> str:
    r = role.lower()
    if "boss" in r:
        return "chip-role-boss"
    if "inimigo" in r:
        return "chip-role-inimigo"
    if "aliado" in r:
        return "chip-role-aliado"
    return "chip-role-social"


def highlight_dh_keywords(text: str) -> str:
    escaped = esc(text)
    keywords = [
        r"(gaste \d+ Medo|gastar \d+ Medo|\d+ Medo|Medo)",
        r"(marque \d+ Estresse|marcar \d+ Estresse|\d+ Estresse|Estresse)",
        r"(Contagem Regressiva \(\d+\)|Contagem Regressiva)",
        r"(Implacável \(\d+\))",
        r"(Vulnerável|Contido|Atordoado|Oculto|Envenenado|Em Chamas)",
    ]
    for pat in keywords:
        escaped = re.sub(pat, r"<strong>\1</strong>", escaped)
    return escaped


def format_paragraphs(text: str) -> str:
    parts = [p.strip() for p in re.split(r"\n\s*\n|\n", text.strip()) if p.strip()]
    return "\n".join(f"<p>{esc(p)}</p>" for p in parts)


def render_pips(count: int, kind: str) -> str:
    label = "Ponto de Vida" if kind == "hp" else "Estresse"
    buttons = []
    for i in range(1, count + 1):
        buttons.append(
            f'<button type="button" class="dh-pip" data-kind="{kind}" data-index="{i}" '
            f'aria-label="Marcar {i}º {label}" aria-pressed="false"></button>'
        )
    return "".join(buttons)


def build_index(heroes: list[dict]) -> str:
    factions = sorted({h["faction"] for h in heroes})
    types = sorted({h["daggerheart"]["type"] for h in heroes})
    roles = ["Boss", "Inimigo", "Aliado", "NPC Social"]

    faction_opts = "\n".join(f'<option value="{esc(f)}">{esc(f)}</option>' for f in factions)
    type_opts = "\n".join(f'<option value="{esc(t)}">{esc(t)}</option>' for t in types)
    role_opts = "\n".join(f'<option value="{esc(r)}">{esc(r)}</option>' for r in roles)

    cards_html = []
    for h in heroes:
        dh = h["daggerheart"]
        search_blob = " ".join(
            [
                h["name"],
                h["medieval_title"],
                h["faction"],
                h["campaign_role"],
                dh["type"],
                f"tier {dh['tier']}",
                " ".join(h["deadlock_tags"]),
                h["lore_medieval"],
                " ".join(f["name"] for f in dh["features"]),
            ]
        )
        cards_html.append(
            f'''<a class="hero-card" href="personagens/{esc(h['slug'])}.html"
   data-slug="{esc(h['slug'])}"
   data-tier="{dh['tier']}"
   data-type="{esc(dh['type'])}"
   data-role="{esc(h['campaign_role'])}"
   data-faction="{esc(h['faction'])}"
   data-search="{esc(search_blob)}">
  <div class="hero-card-media">
    <img src="{esc(h['image'])}" alt="Retrato de {esc(h['name'])}" loading="lazy">
    <div class="hero-card-vignette"></div>
    <div class="hero-card-badges">
      <span class="chip chip-tier">Tier {dh['tier']}</span>
      <span class="chip {role_class(h['campaign_role'])}">{esc(h['campaign_role'])}</span>
    </div>
    <div class="hero-card-caption">
      <h2 class="hero-card-name">{esc(h['name'])}</h2>
      <p class="hero-card-title">{esc(h['medieval_title'])}</p>
    </div>
  </div>
  <div class="hero-card-footer">
    <span class="hero-card-type">{esc(dh['type'])}</span>
    <span>PV {dh['hp']} • Dif {dh['difficulty']}</span>
  </div>
</a>'''
        )

    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Códice da Maçã Maldita × Daggerheart — 44 Personagens</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="{FONTS_LINK}" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/theme.css">
</head>
<body>
  <div class="codex-backdrop" aria-hidden="true"></div>
  <div class="codex-shell">
    <header class="topbar">
      <div class="topbar-inner">
        <a class="brand" href="index.html">
          <div class="brand-sigil">DH</div>
          <div class="brand-text">
            <span class="brand-title">Códice da Maçã Maldita</span>
            <span class="brand-sub">Deadlock × Daggerheart — Fantasia Medieval</span>
          </div>
        </a>
        <div class="topbar-actions">
          <button type="button" id="exportAllNotesBtn" class="btn btn-soul">Exportar Notas (.md)</button>
        </div>
      </div>
    </header>

    <main class="container">
      <section class="hero-banner">
        <div>
          <p class="hero-eyebrow">Grimório do Mestre • Campanha Medieval Ocultista</p>
          <h1>44 Figuras de Deadlock Adaptadas para Daggerheart</h1>
          <p class="hero-lead">
            Cada verbete traz a história original, a adaptação completa para um mundo de fantasia medieval,
            teia de ligações clicáveis, observações de cena fora de combate e uma ficha oficial de Ameaça
            de Daggerheart pronta para usar na mesa.
          </p>
        </div>
        <div class="hero-stats">
          <div class="stat-pill">
            <strong>{len(heroes)}</strong>
            <span>Personagens</span>
          </div>
          <div class="stat-pill">
            <strong>{len(factions)}</strong>
            <span>Facções</span>
          </div>
          <div class="stat-pill">
            <strong>1–4</strong>
            <span>Tiers SRD</span>
          </div>
        </div>
      </section>

      <section class="filter-panel" aria-label="Filtros de personagens">
        <div class="filter-row">
          <div class="filter-field">
            <label for="filterSearch">Buscar nome, título, lore ou poder</label>
            <input id="filterSearch" class="filter-input" type="search" placeholder="Ex.: vampiro, pacto, Abrams, relâmpago...">
          </div>
          <div class="filter-field">
            <label for="filterTier">Tier (Nível)</label>
            <select id="filterTier" class="filter-select">
              <option value="all">Todos os Tiers</option>
              <option value="1">Tier 1 (Nível 1)</option>
              <option value="2">Tier 2 (Níveis 2–4)</option>
              <option value="3">Tier 3 (Níveis 5–7)</option>
              <option value="4">Tier 4 (Níveis 8–10)</option>
            </select>
          </div>
          <div class="filter-field">
            <label for="filterType">Tipo Daggerheart</label>
            <select id="filterType" class="filter-select">
              <option value="all">Todos os Tipos</option>
              {type_opts}
            </select>
          </div>
          <div class="filter-field">
            <label for="filterRole">Papel na Mesa</label>
            <select id="filterRole" class="filter-select">
              <option value="all">Todos os Papéis</option>
              {role_opts}
            </select>
          </div>
          <div class="filter-field">
            <label for="filterFaction">Facção Medieval</label>
            <select id="filterFaction" class="filter-select">
              <option value="all">Todas as Facções</option>
              {faction_opts}
            </select>
          </div>
          <button type="button" id="filterReset" class="btn btn-ghost">Limpar</button>
        </div>
        <div class="filter-meta">
          <div class="filter-count">Exibindo <strong id="filterCount">{len(heroes)}</strong> de {len(heroes)} personagens</div>
          <div>Dica: dentro de cada ficha você pode marcar PV/Estresse, imprimir só o bloco de Daggerheart e salvar notas no navegador.</div>
        </div>
      </section>

      <section id="heroesGrid" class="heroes-grid" aria-label="Grade de personagens">
        {"".join(cards_html)}
      </section>

      <div id="emptyState" class="empty-state">
        Nenhum personagem corresponde aos filtros atuais. Tente limpar os filtros acima.
      </div>
    </main>

    <footer class="site-footer">
      <div class="footer-inner">
        <span>Códice da Maçã Maldita × Daggerheart — Protótipo local de campanha em Português (PT-BR).</span>
        <span>Retratos e referência base: The Deadlock Wiki • Sistema: Daggerheart SRD.</span>
      </div>
    </footer>
  </div>

  <script src="{GSAP_CDN}"></script>
  <script src="{SCROLLTRIGGER_CDN}"></script>
  <script src="assets/js/hero-data.js"></script>
  <script src="assets/js/motion.js"></script>
  <script src="assets/js/codex.js"></script>
</body>
</html>
'''


def build_character_page(h: dict, prev_h: dict, next_h: dict, by_slug: dict[str, dict]) -> str:
    dh = h["daggerheart"]
    obs = h["gm_observations"]

    tags_html = "".join(f'<span class="tag-item">{esc(t)}</span>' for t in h["deadlock_tags"])

    conn_cards = []
    for c in h["connections"]:
        target = by_slug[c["target_slug"]]
        conn_cards.append(
            f'''<a class="connection-card" href="{esc(target['slug'])}.html">
  <img class="connection-thumb" src="../{esc(target['image'])}" alt="{esc(target['name'])}" loading="lazy">
  <div class="connection-body">
    <h4>{esc(target['name'])}</h4>
    <span class="connection-rel">{esc(c['relation_type'])}</span>
    <p>{esc(c['description'])}</p>
  </div>
</a>'''
        )

    exp_html = ", ".join(f"{esc(e['label'])} +{e['bonus']}" for e in dh["experiences"])

    features_html = []
    for feat in dh["features"]:
        cost_badge = f'<span class="dh-feature-cost">{esc(feat["cost"])}</span>' if feat.get("cost") else ""
        src_badge = (
            f'<span class="dh-source-badge">Deadlock: {esc(feat["source_ability"])}</span>'
            if feat.get("source_ability")
            else ""
        )
        features_html.append(
            f'''<div class="dh-feature">
  <span class="dh-feature-head">
    <span class="dh-feature-name">{esc(feat['name'])}</span> —
    <span class="dh-feature-kind">{esc(feat['kind'])}</span>:{cost_badge}{src_badge}
  </span>
  {highlight_dh_keywords(feat['text'])}
</div>'''
        )

    hooks_html = "".join(f"<li>{esc(item)}</li>" for item in obs["world_hooks"])

    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(h['name'])} — {esc(h['medieval_title'])} | Códice Daggerheart</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="{FONTS_LINK}" rel="stylesheet">
  <link rel="stylesheet" href="../assets/css/theme.css">
  <link rel="stylesheet" href="../assets/css/daggerheart-card.css">
</head>
<body>
  <div class="codex-backdrop" aria-hidden="true"></div>
  <div class="codex-shell">
    <header class="topbar">
      <div class="topbar-inner">
        <a class="brand" href="../index.html">
          <div class="brand-sigil">DH</div>
          <div class="brand-text">
            <span class="brand-title">Códice da Maçã Maldita</span>
            <span class="brand-sub">Deadlock × Daggerheart — Fantasia Medieval</span>
          </div>
        </a>
        <div class="topbar-actions">
          <a href="../index.html" class="btn">← Todos os 44 Personagens</a>
          <button type="button" id="printSheetBtn" class="btn btn-soul">Imprimir Ficha</button>
        </div>
      </div>
    </header>

    <main class="container">
      <nav class="breadcrumb-bar" aria-label="Navegação do personagem">
        <div class="breadcrumb-links">
          <a href="../index.html">Início</a>
          <span>/</span>
          <span>{esc(h['faction'])}</span>
          <span>/</span>
          <strong>{esc(h['name'])}</strong>
        </div>
        <div class="char-nav-arrows">
          <a id="prevCharLink" class="btn btn-ghost" href="{esc(prev_h['slug'])}.html" title="Seta Esquerda">← {esc(prev_h['name'])}</a>
          <a id="nextCharLink" class="btn btn-ghost" href="{esc(next_h['slug'])}.html" title="Seta Direita">{esc(next_h['name'])} →</a>
        </div>
      </nav>

      <div class="dossier-grid">
        <aside class="dossier-sidebar">
          <div class="portrait-frame">
            <div class="portrait-frame-img">
              <img src="../{esc(h['image'])}" alt="Retrato de {esc(h['name'])}">
            </div>
            <div class="portrait-meta">
              <dl>
                <dt>Papel na Mesa</dt>
                <dd>{esc(h['campaign_role'])}</dd>
                <dt>Tier / Tipo</dt>
                <dd>Tier {dh['tier']} • {esc(dh['type'])}</dd>
                <dt>Facção Medieval</dt>
                <dd>{esc(h['faction'])}</dd>
                <dt>Dificuldade / PV</dt>
                <dd>{dh['difficulty']} / {dh['hp']} PV</dd>
              </dl>
              <div class="tag-cloud">
                {tags_html}
              </div>
            </div>
          </div>

          <div class="toc-box">
            <h3>Seções do Verbete</h3>
            <ul class="toc-list">
              <li><a href="#sec-lore">1. História &amp; Adaptação Medieval</a></li>
              <li><a href="#sec-conexoes">2. Ligações &amp; Relações</a></li>
              <li><a href="#sec-ficha">3. Ficha Oficial Daggerheart</a></li>
              <li><a href="#sec-observacoes">4. Observações &amp; Notas do Mestre</a></li>
            </ul>
          </div>
        </aside>

        <div class="dossier-main">
          <section class="char-header">
            <div class="char-header-badges">
              <span class="chip chip-tier">Tier {dh['tier']}</span>
              <span class="chip {role_class(h['campaign_role'])}">{esc(h['campaign_role'])}</span>
              <span class="chip chip-tier">{esc(dh['type'])}</span>
            </div>
            <h1>{esc(h['name'])}</h1>
            <p class="char-subtitle">{esc(h['medieval_title'])} — {esc(h['faction'])}</p>
            <blockquote class="char-quote">“{esc(h['quote'])}”</blockquote>
          </section>

          <section id="sec-lore" class="section-panel">
            <div class="section-head">
              <h2>História &amp; Adaptação de Mundo</h2>
              <span class="section-tag">Original vs. Campanha Medieval</span>
            </div>
            <div class="lore-columns">
              <article class="lore-block">
                <h3>Raiz no Deadlock (Referência)</h3>
                {format_paragraphs(h['lore_original'])}
              </article>
              <article class="lore-block lore-medieval">
                <h3>Versão Fantasia Medieval (Seu Mundo)</h3>
                {format_paragraphs(h['lore_medieval'])}
              </article>
            </div>
          </section>

          <section id="sec-conexoes" class="section-panel">
            <div class="section-head">
              <h2>Ligações &amp; Trama Cruzada</h2>
              <span class="section-tag">{len(h['connections'])} Conexões Diretas</span>
            </div>
            <div class="connections-grid">
              {"".join(conn_cards)}
            </div>
          </section>

          <section id="sec-ficha" class="section-panel">
            <div class="section-head">
              <h2>Ficha de Ameaça — Daggerheart</h2>
              <span class="section-tag">Template Oficial de Adversário</span>
            </div>

            <div class="dh-toolbar">
              <div class="dh-toolbar-group">
                <label class="dh-toggle-label">
                  <input type="checkbox" id="toggleDeadlockSource" checked>
                  Mostrar habilidade original do Deadlock
                </label>
              </div>
              <div class="dh-toolbar-group">
                <button type="button" id="resetTrackerBtn" class="btn btn-ghost">Zerar PV e Estresse</button>
              </div>
            </div>

            <article class="dh-card" data-slug="{esc(h['slug'])}">
              <header class="dh-header">
                <h3 class="dh-name">{esc(h['name'])}</h3>
                <span class="dh-tier-type">Tier {dh['tier']} • {esc(dh['type'])}</span>
              </header>

              <p class="dh-desc">{esc(dh['description'])}</p>
              <p class="dh-motives"><strong>Motivações e Táticas:</strong> {esc(dh['motives_tactics'])}</p>

              <div class="dh-stats-box">
                <div class="dh-stat-row">
                  <div class="dh-stat-item">
                    <span class="dh-stat-label">Dificuldade:</span>
                    <span class="dh-stat-val">{dh['difficulty']}</span>
                  </div>
                  <div class="dh-stat-item">
                    <span class="dh-stat-label">Limiares:</span>
                    <span class="dh-stat-val">{dh['threshold_major']} / {dh['threshold_severe']}</span>
                  </div>
                  <div class="dh-stat-item">
                    <span class="dh-stat-label">PV ({dh['hp']}):</span>
                    <span class="dh-boxes">{render_pips(dh['hp'], 'hp')}</span>
                  </div>
                  <div class="dh-stat-item">
                    <span class="dh-stat-label">Estresse ({dh['stress']}):</span>
                    <span class="dh-boxes">{render_pips(dh['stress'], 'stress')}</span>
                  </div>
                </div>

                <div class="dh-stat-row">
                  <div class="dh-stat-item">
                    <span class="dh-stat-label">ATQ:</span>
                    <span class="dh-stat-val">+{dh['atk_bonus']}</span>
                  </div>
                  <div class="dh-stat-item">
                    <span class="dh-stat-label">{esc(dh['weapon_name'])}:</span>
                    <span>{esc(dh['weapon_range'])}</span>
                    <span>|</span>
                    <span class="dh-stat-val">{esc(dh['weapon_damage'])}</span>
                  </div>
                </div>

                <div class="dh-stat-row dh-exp-row">
                  <div><strong>Experiências:</strong> {exp_html}</div>
                </div>
              </div>

              <div class="dh-features-divider">
                <span>Habilidades</span>
              </div>

              <div class="dh-features-list">
                {"".join(features_html)}
              </div>

              <footer class="dh-card-footnote">
                <span>Daggerheart Adversary Stat Block • Tier {dh['tier']} ({'Nível 1' if dh['tier']==1 else 'Níveis 2–4' if dh['tier']==2 else 'Níveis 5–7' if dh['tier']==3 else 'Níveis 8–10'})</span>
                <span>Clique nos quadrados de PV e Estresse para rastrear em jogo</span>
              </footer>
            </article>
          </section>

          <section id="sec-observacoes" class="section-panel">
            <div class="section-head">
              <h2>Observações do Mestre &amp; Expansão de Mundo</h2>
              <span class="section-tag">Uso Social, Ganchos e Notas</span>
            </div>

            <div class="obs-grid">
              <div class="obs-box">
                <h3>Uso Fora de Combate (Nível 1 e Cenas Sociais)</h3>
                <p>{esc(obs['non_combat_use'])}</p>
              </div>
              <div class="obs-box">
                <h3>Ideias de Expansão &amp; Ganchos no Seu Mundo</h3>
                <ul>
                  {hooks_html}
                </ul>
              </div>
            </div>

            <div class="obs-tip">
              <strong>Dica de Cena / Tática de Mesa:</strong> {esc(obs['encounter_tip'])}
            </div>

            <div class="gm-notes-box">
              <div class="gm-notes-header">
                <label for="gmNotesTextarea">Anotações da Sua Campanha ({esc(h['name'])})</label>
                <div class="dh-toolbar-group">
                  <span id="gmNotesStatus" class="gm-notes-status">Salvo localmente no navegador</span>
                  <button type="button" id="exportCharNotesBtn" class="btn btn-ghost">Baixar .md</button>
                </div>
              </div>
              <textarea id="gmNotesTextarea" class="gm-notes-textarea" placeholder="Escreva aqui como {esc(h['name'])} entra na sua região, alianças novas, segredos trocados ou consequências da última sessão..."></textarea>
            </div>
          </section>
        </div>
      </div>
    </main>

    <footer class="site-footer">
      <div class="footer-inner">
        <span>Use as setas ← e → do teclado para navegar entre personagens.</span>
        <a href="../index.html">Voltar ao Índice do Grimório</a>
      </div>
    </footer>
  </div>

  <script src="{GSAP_CDN}"></script>
  <script src="{SCROLLTRIGGER_CDN}"></script>
  <script src="../assets/js/motion.js"></script>
  <script src="../assets/js/codex.js"></script>
</body>
</html>
'''


def main() -> None:
    heroes = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    by_slug = {h["slug"]: h for h in heroes}

    OUT_HEROES_DIR.mkdir(parents=True, exist_ok=True)
    (ROOT / "index.html").write_text(build_index(heroes), encoding="utf-8")

    compact = [
        {
            "slug": h["slug"],
            "name": h["name"],
            "medieval_title": h["medieval_title"],
            "tier": h["daggerheart"]["tier"],
            "type": h["daggerheart"]["type"],
            "role": h["campaign_role"],
            "faction": h["faction"],
        }
        for h in heroes
    ]
    (ROOT / "assets" / "js" / "hero-data.js").write_text(
        "window.CODEX_HEROES = " + json.dumps(compact, ensure_ascii=False, indent=2) + ";\n",
        encoding="utf-8",
    )

    total = len(heroes)
    for i, h in enumerate(heroes):
        prev_h = heroes[(i - 1) % total]
        next_h = heroes[(i + 1) % total]
        page_html = build_character_page(h, prev_h, next_h, by_slug)
        (OUT_HEROES_DIR / f"{h['slug']}.html").write_text(page_html, encoding="utf-8")

    print(f"Generated index.html + {total} character pages successfully.")


if __name__ == "__main__":
    main()
