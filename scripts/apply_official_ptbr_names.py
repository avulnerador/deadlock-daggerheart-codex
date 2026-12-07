#!/usr/bin/env python3
"""
Update data_part1..4.py so every hero's Daggerheart features use the EXACT official
Deadlock PT-BR ability names from data/official_ptbr_abilities.json, and split
any previously combined abilities into 4 distinct features per hero.
"""

from __future__ import annotations

import json
import pprint
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

from data_part1 import HEROES_PART_1
from data_part2 import HEROES_PART_2
from data_part3 import HEROES_PART_3
from data_part4 import HEROES_PART_4

OFFICIAL = json.loads((ROOT / "data" / "official_ptbr_abilities.json").read_text(encoding="utf-8"))

# Replacements for merged features -> clean split features (preserving exact official PT-BR names)
SPLIT_OVERRIDES = {
    "drifter": [
        {
            "name": "Implacável (2)",
            "kind": "Passiva",
            "cost": "",
            "source_ability": "",
            "text": "Drifter pode receber foco até 2 vezes por turno do Mestre ao gastar Medo normalmente.",
        },
        {
            "name": "Lacerar",
            "kind": "Ação",
            "cost": "",
            "source_ability": "Rend",
            "text": "Golpeia em cone Corpo a Corpo causando 3d8+4 de dano mágico cortante. Alvos em contato direto sofrem +1d8 de dano extra.",
        },
        {
            "name": "Marca do Perseguidor",
            "kind": "Ação",
            "cost": "1 Estresse",
            "source_ability": "Stalker's Mark",
            "text": "Lança uma marca sangrenta em alcance Distante causando 2d6+3 de dano e permitindo que Drifter reative a habilidade para surgir imediatamente atrás do alvo marcado.",
        },
        {
            "name": "Cheiro de Sangue",
            "kind": "Passiva",
            "cost": "",
            "source_ability": "Bloodscent",
            "text": "Inimigos abaixo da metade dos PV deixam rastros rubros visíveis até atrás de paredes; Drifter causa +1d8 de dano extra contra alvos feridos e isolados.",
        },
        {
            "name": "Noite Eterna",
            "kind": "Ação",
            "cost": "1 Medo",
            "source_ability": "Eternal Night",
            "text": "Apaga todas as fontes de luz em alcance Distante por 3 turnos. Os PJs só enxergam em alcance Muito Próximo, enquanto Drifter vê cada batimento cardíaco e ataca com vantagem.",
        },
    ],
    "lady-geist": [
        {
            "name": "Implacável (3)",
            "kind": "Passiva",
            "cost": "",
            "source_ability": "",
            "text": "Lady Geist pode receber foco até 3 vezes por turno do Mestre ao gastar Medo normalmente.",
        },
        {
            "name": "Bomba de Essência",
            "kind": "Ação",
            "cost": "",
            "source_ability": "Essence Bomb",
            "text": "Marca 1 PV em si mesma para lançar um orbe verde-ácido em alcance Distante. Detona após um instante causando 4d10+10 de dano mágico na área.",
        },
        {
            "name": "Drenagem de Vida",
            "kind": "Ação",
            "cost": "1 Estresse",
            "source_ability": "Life Drain",
            "text": "Liga um fio espectral a um alvo em alcance Próximo drenando sua essência por 4d6+8 de dano mágico contínuo enquanto recupera 2 PV em si mesma.",
        },
        {
            "name": "Malícia",
            "kind": "Ação",
            "cost": "",
            "source_ability": "Malice",
            "text": "Sacrifica 1 Estresse para disparar cacos de sangue amaldiçoado em alcance Distante (3d8+8 mágico); alvos atingidos ficam lentos e sofrem +1d6 de dano de qualquer fonte até o fim da rodada.",
        },
        {
            "name": "Permuta Anímica",
            "kind": "Ação",
            "cost": "2 Medo",
            "source_ability": "Soul Exchange",
            "text": "Quando Lady Geist estiver com 4 PV ou menos, toca ou fita um PJ em alcance Próximo (Teste Presença 20): em falha, ela troca seus PV restantes com os PV atuais da vítima!",
        },
    ],
    "paradox": [
        {
            "name": "Implacável (2)",
            "kind": "Passiva",
            "cost": "",
            "source_ability": "",
            "text": "Paradox pode receber foco até 2 vezes por turno do Mestre ao gastar Medo normalmente.",
        },
        {
            "name": "Granada Pulsante",
            "kind": "Ação",
            "cost": "1 Estresse",
            "source_ability": "Pulse Grenade",
            "text": "Lança uma ampulheta em alcance Distante que emite 3 pulsos expansivos: cada pulso causa 2d8 de dano mágico, retarda os alvos e aumenta em +1d4 o dano recebido por eles.",
        },
        {
            "name": "Parede Temporal",
            "kind": "Reação",
            "cost": "1 Estresse",
            "source_ability": "Time Wall",
            "text": "Quando atacada à distância, ergue uma cortina temporal translúcida que suspende todos os projéteis inimigos no ar (anulando o ataque) até o fim da rodada.",
        },
        {
            "name": "Carabina Cinética",
            "kind": "Ação",
            "cost": "",
            "source_ability": "Kinetic Carbine",
            "text": "Carrega o disparo cronomântico enquanto avança velozmente e dispara até alcance Muito Distante causando 3d10+5 de dano mágico e congelando o alvo no tempo brevemente.",
        },
        {
            "name": "Troca Paradoxal",
            "kind": "Ação",
            "cost": "1 Medo",
            "source_ability": "Paradoxical Swap",
            "text": "Dispara um feixe rápido em alcance Distante: ao acertar um PJ, ambos trocam instantaneamente de posição no espaço, deixando o PJ dentro da Granada Pulsante ou atrás da Parede Temporal e causando 3d10+4 de dano mágico.",
        },
    ],
    "seven": [
        {
            "name": "Implacável (3)",
            "kind": "Passiva",
            "cost": "",
            "source_ability": "",
            "text": "Seven pode receber foco até 3 vezes por turno do Mestre ao gastar Medo normalmente.",
        },
        {
            "name": "Raio Globular",
            "kind": "Ação",
            "cost": "",
            "source_ability": "Lightning Ball",
            "text": "Lança uma esfera elétrica que percorre o campo em linha reta causando 4d8+10 de dano mágico por turno e retardando quem ficar na trajetória.",
        },
        {
            "name": "Carga Elétrica",
            "kind": "Ação",
            "cost": "1 Estresse",
            "source_ability": "Static Charge",
            "text": "Marca um PJ em alcance Distante com Contagem Regressiva (2): ao zerar, um trovão explode causando 4d10+12 de dano mágico e Atordoando todos em alcance Muito Próximo.",
        },
        {
            "name": "Surto de Energia",
            "kind": "Ação",
            "cost": "1 Estresse",
            "source_ability": "Power Surge",
            "text": "Carrega os disparos de Seven por 2 rodadas: cada ataque básico acertado faz raios saltarem para até dois aliados próximos causando 3d8+6 de dano mágico em cadeia.",
        },
        {
            "name": "Nuvem Tempestuosa",
            "kind": "Ação",
            "cost": "2 Medo",
            "source_ability": "Storm Cloud",
            "text": "Levita no centro da sala gerando uma tempestade massiva em alcance Distante por 2 rodadas: toda criatura em linha de visão sofre 4d12+12 de dano mágico no início de sua ação — exigindo cobertura sólida!",
        },
    ],
    "sinclair": [
        {
            "name": "Raio Atormentador",
            "kind": "Ação",
            "cost": "",
            "source_ability": "Vexing Bolt",
            "text": "Dispara um projétil arcano curvo em alcance Distante (2d8+3 mágico; ganha +1d6 se o alvo estiver em alcance Distante). Sempre que ativo, o Assistente Espectral dispara outro raio simultâneo.",
        },
        {
            "name": "Assistente Espectral",
            "kind": "Ação",
            "cost": "1 Estresse",
            "source_ability": "Spectral Assistant",
            "text": "Invoca um espectro de cartola em alcance Próximo que repete ataques à distância; como Reação (1 Estresse), Sinclair pode trocar instantaneamente de posição com o Assistente.",
        },
        {
            "name": "Feitiço Lagomórfico",
            "kind": "Ação",
            "cost": "1 Estresse",
            "source_ability": "Rabbit Hex",
            "text": "Transforma até dois alvos em alcance Próximo em coelhos fofos e frágeis até o fim da próxima ação deles (não podem atacar nem lançar magias; Teste Instinto 14 evita).",
        },
        {
            "name": "Participação do Público",
            "kind": "Ação",
            "cost": "1 Medo",
            "source_ability": "Audience Participation",
            "text": "Rouba e conjura imediatamente uma versão mágica do último ataque ou poder especial usado por um PJ ou inimigo na cena, com dano total de 2d10+4.",
        },
    ],
    "venator": [
        {
            "name": "Implacável (2)",
            "kind": "Passiva",
            "cost": "",
            "source_ability": "",
            "text": "Venator pode receber foco até 2 vezes por turno do Mestre ao gastar Medo normalmente.",
        },
        {
            "name": "Granada da Consagração",
            "kind": "Ação",
            "cost": "",
            "source_ability": "Consecrating Grenade",
            "text": "Lança frasco de óleo bento que ricocheteia e explode em fogo branco em alcance Distante (3d8+3 mágico). Alvos queimando irradiam dano sagrado para aliados adjacentes.",
        },
        {
            "name": "Tiro de Escopeta",
            "kind": "Ação",
            "cost": "1 Estresse",
            "source_ability": "Gutshot",
            "text": "Dispara tiro pesado à queima-roupa em alcance Muito Próximo empurrando o alvo (3d8+4 de dano físico); se colidir contra parede ou pilar, sofre +1d8 extra e fica Atordoado.",
        },
        {
            "name": "Armadilha Santa",
            "kind": "Ação",
            "cost": "1 Estresse",
            "source_ability": "Hex-Lined Snap Trap",
            "text": "Arma no chão em alcance Próximo um cepo consagrado com runas invisíveis: o primeiro inimigo que pisar sofre 3d8+2 de dano mágico e fica Imobilizado.",
        },
        {
            "name": "Ira Domini",
            "kind": "Ação",
            "cost": "2 Medo",
            "source_ability": "Ira Domini",
            "text": "Carrega três estacas abençoadas e dispara em sequência até alcance Distante: as duas primeiras causam 3d8+4 cada; a terceira estaca sagrada ignora armaduras e causa 4d10 de dano puro (executa alvos com 2 PV ou menos).",
        },
    ],
    "warden": [
        {
            "name": "Implacável (3)",
            "kind": "Passiva",
            "cost": "",
            "source_ability": "",
            "text": "Warden pode receber foco até 3 vezes por turno do Mestre ao gastar Medo normalmente.",
        },
        {
            "name": "Frasco Alquímico",
            "kind": "Ação",
            "cost": "",
            "source_ability": "Alchemical Flask",
            "text": "Arremessa frasco de ácido pesado em alcance Distante causando 4d6+10 de dano mágico em área e reduzindo dano e velocidade dos afetados por 1 turno.",
        },
        {
            "name": "Força de Vontade",
            "kind": "Reação",
            "cost": "1 Estresse",
            "source_ability": "Willpower",
            "text": "Ao sofrer ataque ou efeito de controle, ergue uma barreira espiritual (+4 na Dificuldade até sofrer golpe) e avança rapidamente em alcance Próximo.",
        },
        {
            "name": "Palavra Amarrada",
            "kind": "Ação",
            "cost": "1 Estresse",
            "source_ability": "Binding Word",
            "text": "Profere um édito rúnico em alcance Próximo com Contagem Regressiva (1): se o alvo não sair do círculo antes de zerar, sofre 4d10+10 de dano mágico e fica Imobilizado.",
        },
        {
            "name": "Agora ou Nunca",
            "kind": "Ação",
            "cost": "2 Medo",
            "source_ability": "Last Stand",
            "text": "Finca os pés por um instante e irradia ondas sagradas em alcance Próximo durante 2 turnos, causando 4d12+12 de dano mágico em área e curando 2 PV por pulso.",
        },
    ],
    "yamato": [
        {
            "name": "Implacável (2)",
            "kind": "Passiva",
            "cost": "",
            "source_ability": "",
            "text": "Yamato pode receber foco até 2 vezes por turno do Mestre ao gastar Medo normalmente.",
        },
        {
            "name": "Corte Poderoso",
            "kind": "Ação",
            "cost": "1 Estresse",
            "source_ability": "Power Slash",
            "text": "Concentra lâmina e espírito por um instante e dispara onda cortante em linha até alcance Próximo causando 3d12+4 de dano mágico.",
        },
        {
            "name": "Voo Cortante",
            "kind": "Ação",
            "cost": "1 Estresse",
            "source_ability": "Flying Slash",
            "text": "Lança gancho espiritual até um alvo em alcance Distante, puxando-se pelos ares até Corpo a Corpo por 3d8+3 de dano físico e lentidão.",
        },
        {
            "name": "Corte Carmesim",
            "kind": "Ação",
            "cost": "",
            "source_ability": "Crimson Slash",
            "text": "Desfere um arco frontal amplo em Corpo a Corpo causando 3d8+4 de dano físico, reduzindo a cadência dos atingidos e curando 1 PV em si mesma por herói atingido.",
        },
        {
            "name": "Transformação Sombria",
            "kind": "Ação",
            "cost": "2 Medo",
            "source_ability": "Shadow Transformation",
            "text": "Assume forma espiritual negra por 1 rodada inteira: torna-se imune a Atordoamento/controle, ganha resistência total a dano e pode usar Corte Poderoso duas vezes em sequência!",
        },
    ],
}

# Clean up internal prose references so ability names in text & encounter_tip match official PT-BR
TEXT_REPLACEMENTS = [
    ("Investida de Ombro", "Investida Escapular"),
    ("Hiper-Feixe da Fornalha", "Hiper-Raio"),
    ("Bomba Adesiva", "Bomba Pegajosa"),
    ("Gancho Ascendente", "Soco Explosivo"),
    ("Gancho -> Bomba Pegajosa -> Soco Explosivo", "Garra -> Bomba Pegajosa -> Soco Explosivo"),
    ("Asas Quimera", "Quimera V1"),
    ("Hóspede da Baronesa", "Hóspede do Hotel"),
    ("Decreto Emprestado", "Decreto Emprestado"),
    ("Adaga do Sono", "Adaga Tranquilizante"),
    ("Combustão Concussiva", "Combustão Contusiva"),
    ("Entrega Aérea", "Entrega Aérea"),
    ("Abrigo Congelado", "Abrigo Gélido"),
    ("Troca de Almas", "Permuta Anímica"),
    ("Gancho -> Golpe do Teto", "Arpéu -> Ataque Terrestre"),
    ("Muralha Espectral", "Parede Espectral"),
    ("Retirada Sanguínea", "Debandada Sanguínea"),
    ("Viajante das Dunas", "Viajante"),
    ("Terapia de Sanguessugas", "Hirudoterapia"),
    ("Armadura de Enredo", "Proteção Narrativa"),
    ("Muralha do Tempo", "Parede Temporal"),
    ("Granada de Pulso", "Granada Pulsante"),
    ("Maleta do Encantador", "Maleta Encantada"),
    ("Manto Voador", "Capa Voadora"),
    ("Reina, Ratânia!", "Por Ratânia!"),
    ("Nuvem de Tempestade", "Nuvem Tempestuosa"),
    ("Boleadeira Enredadora", "Boleadeira"),
    ("Feitiço do Coelho", "Feitiço Lagomórfico"),
    ("Armadilha Hex", "Armadilha Santa"),
    ("Gutshot", "Tiro de Escopeta"),
    ("Reanimação Chocante", "Reanimação Chocante"),
    ("O Cubo", "O Cubo"),
    ("Boleadeira Petrificante", "Bola Petrificante"),
    ("Palavra Aprisionadora", "Palavra Amarrada"),
]


def apply_text_fixes(s: str) -> str:
    for old, new in TEXT_REPLACEMENTS:
        s = s.replace(old, new)
    return s


def process_hero(h: dict) -> dict:
    slug = h["slug"]
    off = OFFICIAL[slug]
    en_to_pt = {a["en"].lower(): a["pt_br"] for a in off["abilities"]}

    if slug in SPLIT_OVERRIDES:
        h["daggerheart"]["features"] = SPLIT_OVERRIDES[slug]
    else:
        for feat in h["daggerheart"]["features"]:
            src = feat.get("source_ability", "").strip()
            if src == "Solo":
                feat["source_ability"] = ""
            elif src:
                pt_name = en_to_pt.get(src.lower())
                if not pt_name:
                    raise KeyError(f"[{slug}] Could not match source_ability={src!r} in {list(en_to_pt.keys())}")
                feat["name"] = pt_name
            feat["text"] = apply_text_fixes(feat["text"])

    h["daggerheart"]["motives_tactics"] = apply_text_fixes(h["daggerheart"]["motives_tactics"])
    h["gm_observations"]["encounter_tip"] = apply_text_fixes(h["gm_observations"]["encounter_tip"])
    h["gm_observations"]["non_combat_use"] = apply_text_fixes(h["gm_observations"]["non_combat_use"])
    return h


def write_part_file(path: Path, var_name: str, header_comment: str, heroes: list[dict]) -> None:
    formatted = pprint.pformat(heroes, width=120, sort_dicts=False)
    content = f"{header_comment}\n\n{var_name} = {formatted}\n"
    path.write_text(content, encoding="utf-8")


def main() -> None:
    parts = [
        ("data_part1.py", "HEROES_PART_1", "# Part 1 of 4: Heroes 1-11", HEROES_PART_1),
        ("data_part2.py", "HEROES_PART_2", "# Part 2 of 4: Heroes 12-22", HEROES_PART_2),
        ("data_part3.py", "HEROES_PART_3", "# Part 3 of 4: Heroes 23-33", HEROES_PART_3),
        ("data_part4.py", "HEROES_PART_4", "# Part 4 of 4: Heroes 34-44", HEROES_PART_4),
    ]
    for fname, var_name, hdr, hlist in parts:
        updated = [process_hero(h) for h in hlist]
        write_part_file(SCRIPTS_DIR / fname, var_name, hdr, updated)
        print(f"Updated {fname} ({len(updated)} heroes)")


if __name__ == "__main__":
    main()
