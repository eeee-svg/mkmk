# -*- coding: utf-8 -*-
"""Builds the self-contained interactive study app index.html."""

import json
import random
from pathlib import Path
from data_tests import TESTS
from data_cards import CARDS, CATEGORIES


def validate_and_balance_tests(tests):
    rng = random.Random(20261221)
    out = {}
    for key, level in tests.items():
        qs = level["questions"]
        assert len(qs) == 20, f"{key}: expected 20 questions, got {len(qs)}"
        # Create balanced target indices: five of each 0,1,2,3
        targets = [0]*5 + [1]*5 + [2]*5 + [3]*5
        rng.shuffle(targets)
        seen_q = set()
        balanced_qs = []
        for idx, q in enumerate(qs):
            qt = q["q"].strip()
            assert qt not in seen_q, f"Duplicate question in {key}: {qt}"
            seen_q.add(qt)
            opts = q["options"]
            assert len(opts) == 4, f"{key} Q{idx+1}: expected 4 options"
            assert len(set(opts)) == 4, f"{key} Q{idx+1}: duplicate options"
            ans = q["answer"]
            assert 0 <= ans < 4, f"{key} Q{idx+1}: invalid answer index"
            assert q["exp"].strip(), f"{key} Q{idx+1}: empty explanation"

            correct_text = opts[ans]
            wrong_texts = [o for i, o in enumerate(opts) if i != ans]
            rng.shuffle(wrong_texts)
            target_pos = targets[idx]
            new_opts = wrong_texts[:target_pos] + [correct_text] + wrong_texts[target_pos:]
            balanced_qs.append({
                "id": f"{key}-{idx+1}",
                "num": idx + 1,
                "q": qt,
                "topic": q["topic"],
                "options": new_opts,
                "answer": target_pos,
                "exp": q["exp"].strip(),
            })
        counts = [sum(1 for q in balanced_qs if q["answer"] == i) for i in range(4)]
        assert counts == [5, 5, 5, 5], f"{key} unbalanced: {counts}"
        out[key] = {
            "key": key,
            "title": level["title"],
            "subtitle": level["subtitle"],
            "color": level["color"],
            "questions": balanced_qs,
        }
    return out


def validate_cards(cards, categories):
    valid_cats = {c["id"] for c in categories if c["id"] != "all"}
    for i, c in enumerate(cards):
        assert c["cat"] in valid_cats, f"Card {i}: bad cat {c['cat']}"
        assert c["lvl"] in {"base", "adv"}, f"Card {i}: bad lvl {c['lvl']}"
        assert c["front"].strip() and c["back"].strip(), f"Card {i}: empty text"
    return [{"id": f"c{i+1}", **c} for i, c in enumerate(cards)]


# ---------- INLINE SVG DIAGRAMS ----------

SVG_CHLOROPLAST = """
<svg viewBox="-48 0 834 294" class="diagram-svg" role="img" aria-label="Строение хлоропласта и локализация фаз фотосинтеза">
  <defs>
    <linearGradient id="chloroOuter" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#2D6A4F"/>
      <stop offset="100%" stop-color="#1B4332"/>
    </linearGradient>
    <linearGradient id="stromaGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#E6F4EC"/>
      <stop offset="100%" stop-color="#C9E6D5"/>
    </linearGradient>
  </defs>
  <!-- Outer membrane -->
  <ellipse cx="388" cy="145" rx="332" ry="118" fill="url(#chloroOuter)" stroke="#143326" stroke-width="2.5"/>
  <!-- Inner membrane & stroma -->
  <ellipse cx="388" cy="145" rx="316" ry="104" fill="url(#stromaGrad)" stroke="#40916C" stroke-width="2"/>
  <!-- Lamellae connecting grana -->
  <rect x="200" y="122" width="110" height="8" rx="4" fill="#2D8A5B"/>
  <rect x="200" y="162" width="110" height="8" rx="4" fill="#2D8A5B"/>
  <rect x="370" y="142" width="105" height="8" rx="4" fill="#2D8A5B"/>
  <rect x="370" y="182" width="105" height="8" rx="4" fill="#2D8A5B"/>
  <rect x="526" y="128" width="56" height="8" rx="4" fill="#2D8A5B"/>
  <!-- Grana stacks (thylakoids) -->
  <g transform="translate(154,90)">
    <rect x="0" y="0" width="70" height="14" rx="7" fill="#1F7A4C" stroke="#134E30" stroke-width="1.2"/>
    <rect x="0" y="18" width="70" height="14" rx="7" fill="#26915B" stroke="#134E30" stroke-width="1.2"/>
    <rect x="0" y="36" width="70" height="14" rx="7" fill="#1F7A4C" stroke="#134E30" stroke-width="1.2"/>
    <rect x="0" y="54" width="70" height="14" rx="7" fill="#26915B" stroke="#134E30" stroke-width="1.2"/>
    <rect x="0" y="72" width="70" height="14" rx="7" fill="#1F7A4C" stroke="#134E30" stroke-width="1.2"/>
    <rect x="0" y="90" width="70" height="14" rx="7" fill="#26915B" stroke="#134E30" stroke-width="1.2"/>
  </g>
  <g transform="translate(304,104)">
    <rect x="0" y="0" width="74" height="14" rx="7" fill="#1F7A4C" stroke="#134E30" stroke-width="1.2"/>
    <rect x="0" y="18" width="74" height="14" rx="7" fill="#26915B" stroke="#134E30" stroke-width="1.2"/>
    <rect x="0" y="36" width="74" height="14" rx="7" fill="#1F7A4C" stroke="#134E30" stroke-width="1.2"/>
    <rect x="0" y="54" width="74" height="14" rx="7" fill="#26915B" stroke="#134E30" stroke-width="1.2"/>
    <rect x="0" y="72" width="74" height="14" rx="7" fill="#1F7A4C" stroke="#134E30" stroke-width="1.2"/>
  </g>
  <g transform="translate(464,96)">
    <rect x="0" y="0" width="72" height="14" rx="7" fill="#1F7A4C" stroke="#134E30" stroke-width="1.2"/>
    <rect x="0" y="18" width="72" height="14" rx="7" fill="#26915B" stroke="#134E30" stroke-width="1.2"/>
    <rect x="0" y="36" width="72" height="14" rx="7" fill="#1F7A4C" stroke="#134E30" stroke-width="1.2"/>
    <rect x="0" y="54" width="72" height="14" rx="7" fill="#26915B" stroke="#134E30" stroke-width="1.2"/>
    <rect x="0" y="72" width="72" height="14" rx="7" fill="#1F7A4C" stroke="#134E30" stroke-width="1.2"/>
    <rect x="0" y="90" width="72" height="14" rx="7" fill="#26915B" stroke="#134E30" stroke-width="1.2"/>
  </g>
  <!-- Circular DNA -->
  <ellipse cx="604" cy="176" rx="28" ry="15" fill="none" stroke="#6D4C93" stroke-width="2.5" stroke-dasharray="4 2"/>
  <ellipse cx="604" cy="176" rx="18" ry="8" fill="none" stroke="#6D4C93" stroke-width="1.5"/>
  <!-- 70S Ribosomes -->
  <circle cx="574" cy="100" r="4" fill="#B5651D"/>
  <circle cx="589" cy="92" r="4" fill="#B5651D"/>
  <circle cx="604" cy="105" r="4" fill="#B5651D"/>
  <circle cx="268" cy="206" r="4" fill="#B5651D"/>
  <circle cx="282" cy="214" r="4" fill="#B5651D"/>
  <!-- Starch grain -->
  <ellipse cx="424" cy="92" rx="22" ry="11" fill="#F6E58D" stroke="#C59B27" stroke-width="1.2"/>
  <!-- Phase badges inside chloroplast -->
  <rect x="128" y="205" width="108" height="26" rx="13" fill="#FFF4E0" stroke="#D9822B" stroke-width="1.5"/>
  <text x="182" y="222" text-anchor="middle" font-size="11.5" font-weight="700" fill="#9A530B">Световая фаза</text>

  <rect x="318" y="210" width="120" height="26" rx="13" fill="#EFEBF8" stroke="#6D4C93" stroke-width="1.5"/>
  <text x="378" y="227" text-anchor="middle" font-size="11.5" font-weight="700" fill="#4E3270">Темновая фаза</text>

  <!-- Callouts outside/edges -->
  <g font-size="11.5" fill="var(--ink)" font-weight="600">
    <!-- Outer/inner membranes -->
    <line x1="210" y1="53" x2="178" y2="23" stroke="#1B4332" stroke-width="1.3"/>
    <circle cx="210" cy="53" r="3" fill="#1B4332"/>
    <text x="172" y="20" text-anchor="end">Наружная и внутренняя</text>
    <text x="172" y="34" text-anchor="end" font-weight="400" fill="var(--muted)">мембраны (двумембранный)</text>

    <!-- Starch -->
    <line x1="424" y1="81" x2="424" y2="26" stroke="#A67C00" stroke-width="1.3"/>
    <circle cx="424" cy="81" r="3" fill="#A67C00"/>
    <text x="424" y="19" text-anchor="middle">Зерно крахмала</text>

    <!-- Ribosomes -->
    <line x1="589" y1="88" x2="629" y2="28" stroke="#B5651D" stroke-width="1.3"/>
    <circle cx="589" cy="88" r="3" fill="#B5651D"/>
    <text x="635" y="25" text-anchor="start">Рибосомы 70S</text>
    <text x="635" y="39" text-anchor="start" font-weight="400" fill="var(--muted)">(синтез части белков)</text>

    <!-- DNA -->
    <line x1="632" y1="176" x2="690" y2="256" stroke="#6D4C93" stroke-width="1.3"/>
    <circle cx="632" cy="176" r="3" fill="#6D4C93"/>
    <text x="694" y="272" text-anchor="middle">Кольцевая ДНК</text>

    <!-- Thylakoid & Grana -->
    <line x1="154" y1="133" x2="42" y2="145" stroke="#134E30" stroke-width="1.3"/>
    <circle cx="154" cy="133" r="3" fill="#134E30"/>
    <text x="36" y="140" text-anchor="end">Тилакоиды</text>
    <text x="36" y="155" text-anchor="end" font-weight="400" fill="var(--muted)">в гране</text>

    <!-- Lamella -->
    <line x1="250" y1="126" x2="250" y2="269" stroke="#2D8A5B" stroke-width="1.3" stroke-dasharray="3 2"/>
    <circle cx="250" cy="126" r="3" fill="#2D8A5B"/>
    <text x="250" y="284" text-anchor="middle">Ламелла (соединяет граны)</text>

    <!-- Stroma -->
    <line x1="452" y1="205" x2="495" y2="269" stroke="#1B4332" stroke-width="1.3"/>
    <circle cx="452" cy="205" r="3" fill="#1B4332"/>
    <text x="502" y="283" text-anchor="start">Строма (жидкий матрикс)</text>
  </g>
</svg>
"""

SVG_SPECTRUM = """
<svg viewBox="0 0 760 270" class="diagram-svg" role="img" aria-label="Спектры поглощения фотосинтетических пигментов">
  <defs>
    <linearGradient id="visRainbow" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#6B21A8"/>
      <stop offset="16%" stop-color="#2563EB"/>
      <stop offset="33%" stop-color="#06B6D4"/>
      <stop offset="50%" stop-color="#22C55E"/>
      <stop offset="67%" stop-color="#EAB308"/>
      <stop offset="82%" stop-color="#F97316"/>
      <stop offset="100%" stop-color="#DC2626"/>
    </linearGradient>
  </defs>
  <!-- Grid -->
  <rect x="70" y="30" width="640" height="170" fill="var(--card-alt)" stroke="var(--border)" rx="6"/>
  <g stroke="var(--border)" stroke-width="1" stroke-dasharray="3 3">
    <line x1="70" y1="72" x2="710" y2="72"/>
    <line x1="70" y1="115" x2="710" y2="115"/>
    <line x1="70" y1="158" x2="710" y2="158"/>
  </g>
  <!-- Green gap highlight -->
  <rect x="330" y="30" width="160" height="170" fill="#22C55E" opacity="0.08"/>
  <text x="410" y="48" text-anchor="middle" font-size="10.5" fill="#15803D" font-weight="600">«Зелёное окно»</text>
  <text x="410" y="61" text-anchor="middle" font-size="9.5" fill="#15803D">(отражается хлорофиллом)</text>

  <!-- Curves (400..700 nm mapped to x=70..710, scale 640/300 = 2.133 px/nm) -->
  <!-- Chlorophyll a (peaks ~430nm x=134, ~662nm x=629) -->
  <path d="M 70,195 C 95,180 112,42 134,42 C 155,42 175,165 220,188 C 280,196 470,196 540,188 C 585,180 612,56 629,56 C 646,56 668,180 710,197"
        fill="none" stroke="#15803D" stroke-width="3"/>
  <!-- Chlorophyll b (peaks ~455nm x=187, ~642nm x=586) -->
  <path d="M 70,197 C 110,192 158,46 187,46 C 215,46 235,155 270,188 C 340,197 450,197 510,188 C 550,175 568,78 586,78 C 605,78 632,188 710,198"
        fill="none" stroke="#84CC16" stroke-width="2.6" stroke-dasharray="6 3"/>
  <!-- Carotenoids (peaks ~450-480nm x=176..240) -->
  <path d="M 70,194 C 110,165 145,88 180,82 C 205,78 228,72 248,80 C 272,92 292,180 340,196 C 430,198 600,198 710,198"
        fill="none" stroke="#D9822B" stroke-width="2.6"/>
  <!-- Phycoerythrin/Phycocyanin (540-620nm x=368..540) -->
  <path d="M 270,198 C 315,194 345,105 385,102 C 420,99 445,120 480,108 C 515,96 540,140 575,195"
        fill="none" stroke="#C2414B" stroke-width="2.3" stroke-dasharray="3 3"/>

  <!-- Rainbow bar -->
  <rect x="70" y="206" width="640" height="14" rx="4" fill="url(#visRainbow)"/>
  <!-- X-axis labels -->
  <g font-size="11" fill="var(--muted)" text-anchor="middle">
    <text x="70" y="236">400 нм</text>
    <text x="177" y="236">450</text>
    <text x="283" y="236">500</text>
    <text x="390" y="236">550</text>
    <text x="497" y="236">600</text>
    <text x="603" y="236">650</text>
    <text x="710" y="236">700 нм</text>
  </g>
  <!-- Y-axis label -->
  <text x="28" y="116" text-anchor="middle" font-size="11.5" fill="var(--muted)" transform="rotate(-90 28 116)">Поглощение света</text>
  <!-- Legend -->
  <g font-size="11.2" font-weight="600" fill="var(--ink)">
    <line x1="72" y1="256" x2="96" y2="256" stroke="#15803D" stroke-width="3"/>
    <text x="102" y="260">Хлорофилл a</text>
    <line x1="196" y1="256" x2="220" y2="256" stroke="#84CC16" stroke-width="2.6" stroke-dasharray="6 3"/>
    <text x="226" y="260">Хлорофилл b</text>
    <line x1="320" y1="256" x2="344" y2="256" stroke="#D9822B" stroke-width="2.6"/>
    <text x="350" y="260">Каротиноиды</text>
    <line x1="452" y1="256" x2="476" y2="256" stroke="#C2414B" stroke-width="2.3" stroke-dasharray="3 3"/>
    <text x="482" y="260">Фикобилины (кр. вод., цианобакт.)</text>
  </g>
</svg>
"""

SVG_LIGHT_PHASE = """
<svg viewBox="0 0 780 315" class="diagram-svg" role="img" aria-label="Схема световой фазы фотосинтеза на мембране тилакоида">
  <defs>
    <marker id="arrDark" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1F2937"/>
    </marker>
    <marker id="arrBlue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1B7F9E"/>
    </marker>
    <marker id="arrAmber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#D9822B"/>
    </marker>
    <marker id="arrPlum" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#6D4C93"/>
    </marker>
  </defs>

  <!-- Regions -->
  <rect x="10" y="10" width="760" height="96" rx="10" fill="#EBF6F0" opacity="0.7"/>
  <text x="26" y="32" font-size="12" font-weight="700" fill="#1F5F3F">СТРОМА ХЛОРОПЛАСТА (внешняя сторона тилакоида — сюда идут АТФ и НАДФ·Н+Н⁺)</text>

  <!-- Thylakoid membrane bilayer -->
  <rect x="10" y="106" width="760" height="90" fill="#D8E8DC" stroke="#4D8A66" stroke-width="2"/>
  <text x="554" y="156" text-anchor="middle" font-size="11" font-weight="700" fill="#2A5B40">Мембрана тилакоида</text>

  <!-- Lumen -->
  <rect x="10" y="196" width="760" height="108" rx="10" fill="#E3F1F7" opacity="0.85"/>
  <text x="26" y="294" font-size="12" font-weight="700" fill="#155E75">ПОЛОСТЬ ТИЛАКОИДА / ЛЮМЕН (накопление протонов H⁺ → электрохимический потенциал)</text>

  <!-- Sunlight arrows -->
  <path d="M 110,48 L 136,102" stroke="#D9822B" stroke-width="3" marker-end="url(#arrAmber)"/>
  <text x="108" y="68" text-anchor="end" font-size="11.5" font-weight="700" fill="#B45309">Свет</text>
  <text x="108" y="81" text-anchor="end" font-size="10" fill="#B45309">680 нм</text>

  <path d="M 358,48 L 384,102" stroke="#D9822B" stroke-width="3" marker-end="url(#arrAmber)"/>
  <text x="356" y="68" text-anchor="end" font-size="11.5" font-weight="700" fill="#B45309">Свет</text>
  <text x="356" y="81" text-anchor="end" font-size="10" fill="#B45309">700 нм</text>

  <!-- PS II complex -->
  <rect x="112" y="96" width="102" height="110" rx="16" fill="#1F7A4C" stroke="#134E30" stroke-width="2"/>
  <text x="163" y="138" text-anchor="middle" font-size="14" font-weight="800" fill="#FFFFFF">ФС II</text>
  <text x="163" y="157" text-anchor="middle" font-size="11.5" font-weight="700" fill="#D1FAE5">P₆₈₀</text>
  <text x="163" y="176" text-anchor="middle" font-size="9.5" fill="#ECFDF5">фотолиз воды</text>
  <text x="163" y="190" text-anchor="middle" font-size="9.5" fill="#FDE68A">(Mn, Ca)</text>

  <!-- Photolysis in lumen -->
  <rect x="52" y="220" width="178" height="48" rx="8" fill="#FFFFFF" stroke="#1B7F9E" stroke-width="1.6"/>
  <text x="141" y="240" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0F4C5C">2H₂O → O₂↑ + 4e⁻ + 4H⁺</text>
  <text x="141" y="257" text-anchor="middle" font-size="10" fill="#475569">O₂ выходит наружу · H⁺ в люмене</text>
  <path d="M 163,220 L 163,206" stroke="#1F2937" stroke-width="1.8" marker-end="url(#arrDark)"/>
  <text x="171" y="217" font-size="10" font-weight="700" fill="#1F2937">e⁻</text>

  <!-- ETC chain between PSII and PSI -->
  <rect x="242" y="128" width="90" height="46" rx="10" fill="#3B82A6" stroke="#1E4E68" stroke-width="1.8"/>
  <text x="287" y="148" text-anchor="middle" font-size="11.5" font-weight="700" fill="#FFFFFF">ЭТЦ</text>
  <text x="287" y="164" text-anchor="middle" font-size="9.5" fill="#E0F2FE">цитохромы</text>

  <!-- e- flow PS II -> ETC -> PS I -->
  <path d="M 214,148 L 240,148" stroke="#1F2937" stroke-width="2.2" marker-end="url(#arrDark)"/>
  <text x="227" y="140" text-anchor="middle" font-size="10" font-weight="700" fill="#1F2937">e⁻</text>
  <path d="M 332,148 L 358,148" stroke="#1F2937" stroke-width="2.2" marker-end="url(#arrDark)"/>
  <text x="345" y="140" text-anchor="middle" font-size="10" font-weight="700" fill="#1F2937">e⁻</text>

  <!-- H+ pumping arrow -->
  <path d="M 287,94 L 287,226" stroke="#1B7F9E" stroke-width="2" stroke-dasharray="4 3" marker-end="url(#arrBlue)"/>
  <circle cx="287" cy="240" r="11" fill="#1B7F9E"/>
  <text x="287" y="244" text-anchor="middle" font-size="10.5" font-weight="700" fill="#FFFFFF">H⁺</text>

  <!-- PS I complex -->
  <rect x="360" y="96" width="102" height="110" rx="16" fill="#2A9D65" stroke="#134E30" stroke-width="2"/>
  <text x="411" y="140" text-anchor="middle" font-size="14" font-weight="800" fill="#FFFFFF">ФС I</text>
  <text x="411" y="159" text-anchor="middle" font-size="11.5" font-weight="700" fill="#D1FAE5">P₇₀₀</text>
  <text x="411" y="179" text-anchor="middle" font-size="9.5" fill="#ECFDF5">передача e⁻</text>

  <!-- Electron PS I -> NADP+ -->
  <path d="M 462,126 L 494,82" stroke="#1F2937" stroke-width="2.2" marker-end="url(#arrDark)"/>
  <text x="466" y="96" font-size="10" font-weight="700" fill="#1F2937">e⁻</text>

  <rect x="462" y="42" width="176" height="44" rx="10" fill="#FFFFFF" stroke="#1B7F9E" stroke-width="1.8"/>
  <text x="550" y="61" text-anchor="middle" font-size="11" font-weight="700" fill="#0F4C5C">НАДФ⁺ + 2e⁻ + 2H⁺</text>
  <text x="550" y="77" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1B7F9E">→ НАДФ·Н + Н⁺</text>

  <!-- Extra H+ pool symbols -->
  <g fill="#1B7F9E" font-size="10" font-weight="700">
    <circle cx="350" cy="246" r="10"/><text x="350" y="250" text-anchor="middle" fill="#FFF">H⁺</text>
    <circle cx="420" cy="238" r="10"/><text x="420" y="242" text-anchor="middle" fill="#FFF">H⁺</text>
    <circle cx="496" cy="252" r="10"/><text x="496" y="256" text-anchor="middle" fill="#FFF">H⁺</text>
    <circle cx="570" cy="240" r="10"/><text x="570" y="244" text-anchor="middle" fill="#FFF">H⁺</text>
  </g>
  <path d="M 588,242 L 664,242" stroke="#1B7F9E" stroke-width="2" marker-end="url(#arrBlue)"/>

  <!-- ATP synthase -->
  <rect x="646" y="94" width="66" height="114" rx="12" fill="#6D4C93" stroke="#4C1D95" stroke-width="2"/>
  <text x="679" y="140" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">АТФ-</text>
  <text x="679" y="154" text-anchor="middle" font-size="10.5" font-weight="700" fill="#EDE9FE">синте-</text>
  <text x="679" y="168" text-anchor="middle" font-size="10.5" font-weight="700" fill="#EDE9FE">таза</text>
  <!-- H+ exit flow through ATP synthase -->
  <path d="M 679,254 L 679,208" stroke="#1B7F9E" stroke-width="2.6" marker-end="url(#arrBlue)"/>
  <path d="M 679,94 L 679,79" stroke="#6D4C93" stroke-width="2.6" marker-end="url(#arrPlum)"/>
  <text x="692" y="238" font-size="10.5" font-weight="700" fill="#0F4C5C">поток H⁺</text>

  <!-- ATP synthesis pill -->
  <rect x="646" y="42" width="114" height="36" rx="10" fill="#FFF4E0" stroke="#D9822B" stroke-width="1.8"/>
  <text x="703" y="57" text-anchor="middle" font-size="10.5" font-weight="700" fill="#9A530B">АДФ + H₃PO₄</text>
  <text x="703" y="71" text-anchor="middle" font-size="11.5" font-weight="800" fill="#B45309">→ АТФ</text>
</svg>
"""

SVG_CALVIN = """
<svg viewBox="0 0 800 282" class="diagram-svg" role="img" aria-label="Цикл Кальвина — С3-путь темновой фазы в расчёте на 1 молекулу глюкозы">
  <defs>
    <marker id="arrC" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1F7A4C"/>
    </marker>
    <marker id="arrCA" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#D9822B"/>
    </marker>
    <marker id="arrCR" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#C2414B"/>
    </marker>
  </defs>

  <!-- Title badge -->
  <rect x="285" y="106" width="210" height="68" rx="34" fill="#EFEBF8" stroke="#6D4C93" stroke-width="2"/>
  <text x="390" y="133" text-anchor="middle" font-size="13.5" font-weight="800" fill="#4E3270">ЦИКЛ КАЛЬВИНА (С₃)</text>
  <text x="390" y="151" text-anchor="middle" font-size="11" font-weight="600" fill="#6D4C93">6 оборотов → 1 глюкоза</text>
  <text x="390" y="165" text-anchor="middle" font-size="10" fill="#5B4B75">строма хлоропласта</text>

  <!-- Step 1: Fixation (Top) -->
  <rect x="218" y="12" width="344" height="58" rx="12" fill="#E6F4EC" stroke="#1F7A4C" stroke-width="2"/>
  <text x="390" y="32" text-anchor="middle" font-size="11.8" font-weight="800" fill="#14532D">1. Фиксация CO₂ (фермент РДФ-карбоксилаза)</text>
  <text x="390" y="49" text-anchor="middle" font-size="11" font-weight="600" fill="#1F2937">6 CO₂ + 6 РДФ (C₅) → 12 ФГК (C₃)</text>
  <text x="390" y="63" text-anchor="middle" font-size="9.5" fill="#4F6457">(&gt;50% белков хлоропласта — самый частый белок Земли)</text>

  <!-- CO2 input -->
  <rect x="52" y="22" width="112" height="36" rx="18" fill="#FEE2E2" stroke="#C2414B" stroke-width="1.6"/>
  <text x="108" y="44" text-anchor="middle" font-size="12" font-weight="800" fill="#991B1B">6 CO₂ (вход)</text>
  <path d="M 164,40 L 214,40" stroke="#C2414B" stroke-width="2" marker-end="url(#arrCR)"/>

  <!-- Arrow 1 -> 2 (Right) -->
  <path d="M 562,45 Q 646,52 646,102" fill="none" stroke="#1F7A4C" stroke-width="2.6" marker-end="url(#arrC)"/>

  <!-- Step 2: Reduction (Right) -->
  <rect x="532" y="106" width="244" height="68" rx="12" fill="#E3F1F7" stroke="#1B7F9E" stroke-width="2"/>
  <text x="654" y="126" text-anchor="middle" font-size="12" font-weight="800" fill="#0F4C5C">2. Восстановление ФГК</text>
  <text x="654" y="144" text-anchor="middle" font-size="11" font-weight="700" fill="#1F2937">12 ФГК → 12 ФГА (C₃)</text>
  <text x="654" y="162" text-anchor="middle" font-size="10.2" font-weight="700" fill="#B45309">−12 АТФ  ·  −12 НАДФ·Н+Н⁺</text>

  <!-- Arrow 2 -> 3 (Bottom) -->
  <path d="M 646,174 Q 646,214 522,226" fill="none" stroke="#1F7A4C" stroke-width="2.6" marker-end="url(#arrC)"/>

  <!-- Step 3: Glucose & Regeneration (Bottom) -->
  <rect x="260" y="202" width="260" height="64" rx="12" fill="#FFF4E0" stroke="#D9822B" stroke-width="2"/>
  <text x="390" y="222" text-anchor="middle" font-size="12" font-weight="800" fill="#9A530B">3. Превращение ФГА</text>
  <text x="390" y="240" text-anchor="middle" font-size="10.8" font-weight="600" fill="#1F2937">• 2 ФГА → 1 Глюкоза (C₆H₁₂O₆) + др.</text>
  <text x="390" y="256" text-anchor="middle" font-size="10.8" font-weight="600" fill="#1F2937">• 10 ФГА → регенерация 6 РДФ</text>

  <!-- Glucose output -->
  <rect x="558" y="228" width="224" height="42" rx="13" fill="#DCFCE7" stroke="#15803D" stroke-width="1.8"/>
  <text x="670" y="245" text-anchor="middle" font-size="11.5" font-weight="800" fill="#14532D">Выход: C₆H₁₂O₆</text>
  <text x="670" y="261" text-anchor="middle" font-size="9.5" fill="#166534">(крахмал, целлюлоза, аминокислоты…)</text>
  <path d="M 520,247 L 554,247" stroke="#15803D" stroke-width="2" marker-end="url(#arrC)"/>

  <!-- Arrow 3 -> 1 (Left, regeneration) -->
  <path d="M 260,234 Q 130,234 130,176" fill="none" stroke="#D9822B" stroke-width="2.6" marker-end="url(#arrCA)"/>
  <path d="M 130,108 Q 130,62 214,55" fill="none" stroke="#D9822B" stroke-width="2.6" marker-end="url(#arrCA)"/>

  <!-- Regeneration box -->
  <rect x="16" y="110" width="232" height="62" rx="12" fill="#FEF3C7" stroke="#D9822B" stroke-width="1.8"/>
  <text x="132" y="131" text-anchor="middle" font-size="11.5" font-weight="800" fill="#92400E">Регенерация акцептора РДФ</text>
  <text x="132" y="148" text-anchor="middle" font-size="10.8" font-weight="600" fill="#1F2937">10 ФГА (C₃) → 6 РДФ (C₅)</text>
  <text x="132" y="164" text-anchor="middle" font-size="10.2" font-weight="700" fill="#B45309">−6 АТФ  (всего: 12 + 6 = 18 АТФ)</text>
</svg>
"""

SVG_C3_C4_CAM = """
<svg viewBox="0 0 760 220" class="diagram-svg" role="img" aria-label="Сравнение С3, С4 и САМ-путей фиксации CO2">
  <!-- Panel 1: C3 -->
  <rect x="12" y="12" width="234" height="196" rx="12" fill="#E6F4EC" stroke="#1F7A4C" stroke-width="1.8"/>
  <text x="129" y="36" text-anchor="middle" font-size="13.5" font-weight="800" fill="#14532D">C₃-путь (цикл Кальвина)</text>
  <text x="129" y="52" text-anchor="middle" font-size="10" fill="#4F6457">Большинство растений и водорослей</text>
  <rect x="42" y="70" width="174" height="92" rx="10" fill="#FFFFFF" stroke="#40916C" stroke-width="1.4"/>
  <text x="129" y="92" text-anchor="middle" font-size="11" font-weight="700" fill="#14532D">1 тип клеток (строма)</text>
  <text x="129" y="114" text-anchor="middle" font-size="10.8" fill="#1F2937">CO₂ + РДФ (C₅)</text>
  <text x="129" y="131" text-anchor="middle" font-size="10.8" fill="#1F2937">↓ РДФ-карбоксилаза</text>
  <text x="129" y="149" text-anchor="middle" font-size="11" font-weight="700" fill="#1F7A4C">2 ФГК (C₃) → Глюкоза</text>
  <text x="129" y="186" text-anchor="middle" font-size="10.5" font-weight="700" fill="#14532D">Всё в одном месте и днём</text>

  <!-- Panel 2: C4 -->
  <rect x="263" y="12" width="234" height="196" rx="12" fill="#FFF4E0" stroke="#D9822B" stroke-width="1.8"/>
  <text x="380" y="36" text-anchor="middle" font-size="13.5" font-weight="800" fill="#9A530B">C₄-путь (Хэтч–Слэк)</text>
  <text x="380" y="52" text-anchor="middle" font-size="10" fill="#7C5A34">Кукуруза, сорго, просо, тростник</text>
  <rect x="278" y="68" width="94" height="96" rx="8" fill="#FFFFFF" stroke="#D9822B" stroke-width="1.4"/>
  <text x="325" y="86" text-anchor="middle" font-size="9.8" font-weight="700" fill="#9A530B">Мезофилл</text>
  <text x="325" y="106" text-anchor="middle" font-size="9.8" fill="#1F2937">CO₂ + ФЕП</text>
  <text x="325" y="122" text-anchor="middle" font-size="9.5" fill="#7C5A34">↓ ФЕП-карб.</text>
  <text x="325" y="138" text-anchor="middle" font-size="9.8" font-weight="700" fill="#D9822B">ЩУК (C₄)</text>
  <text x="325" y="153" text-anchor="middle" font-size="9.2" fill="#475569">→ малат</text>

  <text x="380" y="114" text-anchor="middle" font-size="13" font-weight="800" fill="#B45309">⇄</text>

  <rect x="388" y="68" width="94" height="96" rx="8" fill="#FFFFFF" stroke="#1F7A4C" stroke-width="1.4"/>
  <text x="435" y="86" text-anchor="middle" font-size="9.8" font-weight="700" fill="#14532D">Обкладка</text>
  <text x="435" y="104" text-anchor="middle" font-size="9.3" fill="#1F2937">малат → ПВК</text>
  <text x="435" y="119" text-anchor="middle" font-size="9.8" font-weight="700" fill="#C2414B">+ CO₂</text>
  <text x="435" y="138" text-anchor="middle" font-size="9.6" font-weight="700" fill="#1F7A4C">Цикл</text>
  <text x="435" y="151" text-anchor="middle" font-size="9.6" font-weight="700" fill="#1F7A4C">Кальвина</text>
  <text x="380" y="186" text-anchor="middle" font-size="10.5" font-weight="700" fill="#9A530B">Разделение В ПРОСТРАНСТВЕ</text>

  <!-- Panel 3: CAM -->
  <rect x="514" y="12" width="234" height="196" rx="12" fill="#EFEBF8" stroke="#6D4C93" stroke-width="1.8"/>
  <text x="631" y="36" text-anchor="middle" font-size="13.5" font-weight="800" fill="#4E3270">CAM-фотосинтез</text>
  <text x="631" y="52" text-anchor="middle" font-size="10" fill="#5B4B75">Кактусы, толстянки, каланхоэ</text>
  <rect x="529" y="68" width="94" height="96" rx="8" fill="#1E1B4B" stroke="#4C1D95" stroke-width="1.4"/>
  <text x="576" y="86" text-anchor="middle" font-size="9.8" font-weight="700" fill="#FDE68A">НОЧЬ</text>
  <text x="576" y="104" text-anchor="middle" font-size="9.2" fill="#E0E7FF">устьица</text>
  <text x="576" y="116" text-anchor="middle" font-size="9.2" fill="#86EFAC">открыты</text>
  <text x="576" y="135" text-anchor="middle" font-size="9.3" fill="#FFFFFF">CO₂ → ябл.</text>
  <text x="576" y="149" text-anchor="middle" font-size="9.3" fill="#FDE68A">к-та (вакуоль)</text>

  <text x="631" y="118" text-anchor="middle" font-size="13" font-weight="800" fill="#6D4C93">→</text>

  <rect x="639" y="68" width="94" height="96" rx="8" fill="#FFFFFF" stroke="#6D4C93" stroke-width="1.4"/>
  <text x="686" y="86" text-anchor="middle" font-size="9.8" font-weight="700" fill="#B45309">ДЕНЬ</text>
  <text x="686" y="104" text-anchor="middle" font-size="9.2" fill="#475569">устьица</text>
  <text x="686" y="116" text-anchor="middle" font-size="9.2" fill="#C2414B">закрыты</text>
  <text x="686" y="135" text-anchor="middle" font-size="9.4" fill="#1F2937">CO₂ в строму</text>
  <text x="686" y="149" text-anchor="middle" font-size="9.5" font-weight="700" fill="#1F7A4C">Кальвин</text>
  <text x="631" y="186" text-anchor="middle" font-size="10.5" font-weight="700" fill="#4E3270">Разделение ВО ВРЕМЕНИ</text>
</svg>
"""


def build():
    tests_clean = validate_and_balance_tests(TESTS)
    cards_clean = validate_cards(CARDS, CATEGORIES)
    tests_json = json.dumps(tests_clean, ensure_ascii=False)
    cards_json = json.dumps(cards_clean, ensure_ascii=False)
    cats_json = json.dumps(CATEGORIES, ensure_ascii=False)

    html = f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>§ 22. Фотосинтез — Конспект, Тесты (80), Карточки (52) | Биология 11 кл.</title>
<style>
  :root {{
    --bg: #FBFBF7;
    --card: #FFFFFF;
    --card-alt: #F3F7F4;
    --ink: #162A1F;
    --muted: #52675B;
    --border: #D9E4DC;
    --border-strong: #B8CABE;
    --primary: #1F7A4C;
    --primary-soft: #E6F4EC;
    --primary-ink: #124A2E;
    --amber: #D9822B;
    --amber-soft: #FFF4E0;
    --amber-ink: #8C4A0A;
    --teal: #1B7F9E;
    --teal-soft: #E3F2F7;
    --teal-ink: #0F4F63;
    --plum: #6D4C93;
    --plum-soft: #EFEBF8;
    --plum-ink: #472D66;
    --red: #C2414B;
    --red-soft: #FCEBEC;
    --shadow: 0 2px 10px rgba(22, 42, 31, 0.05);
    --shadow-lg: 0 10px 30px rgba(22, 42, 31, 0.10);
    --radius: 14px;
    --radius-sm: 9px;
    --mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  }}

  html.dark {{
    --bg: #101A15;
    --card: #16241D;
    --card-alt: #1C2E25;
    --ink: #E6F0EA;
    --muted: #9CB4A6;
    --border: #273D32;
    --border-strong: #385546;
    --primary: #34B374;
    --primary-soft: #173526;
    --primary-ink: #7FE2AF;
    --amber: #E99D47;
    --amber-soft: #332515;
    --amber-ink: #F8C582;
    --teal: #4BB0D1;
    --teal-soft: #162E37;
    --teal-ink: #8ED7EE;
    --plum: #A585CE;
    --plum-soft: #271E36;
    --plum-ink: #D2BEEE;
    --red: #E46973;
    --red-soft: #351A1E;
    --shadow: 0 2px 12px rgba(0, 0, 0, 0.3);
    --shadow-lg: 0 12px 32px rgba(0, 0, 0, 0.45);
  }}

  * {{ box-sizing: border-box; }}
  html {{ scroll-behavior: smooth; }}
  body {{
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    background: var(--bg);
    color: var(--ink);
    line-height: 1.58;
    font-size: 15.5px;
    -webkit-font-smoothing: antialiased;
  }}

  /* Header */
  .topbar {{
    position: sticky;
    top: 0;
    z-index: 50;
    background: var(--card);
    border-bottom: 1px solid var(--border);
    backdrop-filter: blur(8px);
  }}
  .topbar-inner {{
    max-width: 1200px;
    margin: 0 auto;
    padding: 11px 20px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    flex-wrap: wrap;
  }}
  .brand {{
    display: flex;
    align-items: center;
    gap: 11px;
    min-width: 0;
  }}
  .brand-icon {{
    width: 38px;
    height: 38px;
    border-radius: 10px;
    background: linear-gradient(135deg, #1F7A4C, #2A9D65);
    display: grid;
    place-items: center;
    color: #fff;
    flex-shrink: 0;
    box-shadow: 0 3px 10px rgba(31,122,76,.28);
  }}
  .brand-title {{
    font-weight: 800;
    font-size: 16px;
    letter-spacing: -0.015em;
    line-height: 1.15;
  }}
  .brand-sub {{
    font-size: 11.5px;
    color: var(--muted);
    margin-top: 1px;
  }}
  .nav-tabs {{
    display: flex;
    gap: 6px;
    background: var(--card-alt);
    padding: 4px;
    border-radius: 11px;
    border: 1px solid var(--border);
  }}
  .nav-tab {{
    border: 0;
    background: transparent;
    color: var(--muted);
    padding: 7px 14px;
    border-radius: 8px;
    font-weight: 700;
    font-size: 13.5px;
    cursor: pointer;
    transition: all .18s ease;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    white-space: nowrap;
  }}
  .nav-tab:hover {{ color: var(--ink); }}
  .nav-tab.active {{
    background: var(--card);
    color: var(--primary-ink);
    box-shadow: var(--shadow);
  }}
  .tab-pill {{
    font-size: 11px;
    padding: 1px 6px;
    border-radius: 99px;
    background: var(--primary-soft);
    color: var(--primary-ink);
    font-weight: 700;
  }}
  .top-actions {{
    display: flex;
    align-items: center;
    gap: 8px;
  }}
  .progress-chip {{
    font-size: 12px;
    font-weight: 700;
    color: var(--primary-ink);
    background: var(--primary-soft);
    padding: 6px 11px;
    border-radius: 99px;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    border: 1px solid var(--border);
  }}
  .icon-btn {{
    width: 34px;
    height: 34px;
    border-radius: 9px;
    border: 1px solid var(--border);
    background: var(--card-alt);
    color: var(--ink);
    display: grid;
    place-items: center;
    cursor: pointer;
    font-size: 15px;
    transition: background .15s;
  }}
  .icon-btn:hover {{ background: var(--primary-soft); }}

  /* Profile textbook toggle switch */
  .profile-toggle {{
    display: inline-flex;
    align-items: center;
    gap: 8px;
    cursor: pointer;
    user-select: none;
    padding: 5px 11px 5px 7px;
    border-radius: 99px;
    border: 1px solid var(--border);
    background: var(--card-alt);
    color: var(--muted);
    font-size: 12.2px;
    font-weight: 700;
    white-space: nowrap;
    transition: all .18s ease;
  }}
  .profile-toggle:hover {{ border-color: var(--border-strong); color: var(--ink); }}
  .profile-toggle input {{
    position: absolute;
    opacity: 0;
    width: 1px;
    height: 1px;
    pointer-events: none;
  }}
  .profile-toggle:focus-within {{
    outline: 2px solid var(--plum);
    outline-offset: 2px;
  }}
  .pt-track {{
    width: 32px;
    height: 18px;
    border-radius: 99px;
    background: var(--border-strong);
    position: relative;
    transition: background .18s ease;
    flex-shrink: 0;
  }}
  .pt-thumb {{
    position: absolute;
    top: 2px;
    left: 2px;
    width: 14px;
    height: 14px;
    border-radius: 50%;
    background: #fff;
    box-shadow: 0 1px 3px rgba(0,0,0,.25);
    transition: transform .18s cubic-bezier(.34,1.35,.55,1);
  }}
  .profile-toggle.on {{
    background: var(--plum-soft);
    border-color: color-mix(in srgb, var(--plum) 40%, var(--border));
    color: var(--plum-ink);
  }}
  .profile-toggle.on .pt-track {{ background: var(--plum); }}
  .profile-toggle.on .pt-thumb {{ transform: translateX(14px); }}
  .pt-short {{ display: none; }}
  .pt-long {{ display: inline; }}

  .profile-callout {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    flex-wrap: wrap;
    background: var(--plum-soft);
    border: 1.5px dashed color-mix(in srgb, var(--plum) 45%, var(--border));
    border-radius: var(--radius);
    padding: 13px 16px;
    margin-bottom: 16px;
    font-size: 13.5px;
    color: var(--plum-ink);
  }}
  .profile-callout b {{ font-weight: 800; }}
  .lvl-lock-card {{
    text-align: left;
    background: var(--plum-soft);
    border: 1.5px dashed color-mix(in srgb, var(--plum) 45%, var(--border));
    border-radius: var(--radius);
    padding: 14px 16px;
    cursor: pointer;
    color: var(--plum-ink);
    font-family: inherit;
    transition: transform .15s, border-color .15s;
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 5px;
  }}
  .lvl-lock-card:hover {{ transform: translateY(-2px); border-color: var(--plum); }}
  .mode-chip {{
    display: inline-flex;
    align-items: center;
    gap: 5px;
    font-size: 11.5px;
    font-weight: 800;
    padding: 3px 9px;
    border-radius: 99px;
    margin-left: 0;
    vertical-align: middle;
    text-transform: none;
    letter-spacing: 0;
    white-space: nowrap;
    flex-shrink: 0;
  }}
  .mode-chip.is-prof {{ background: var(--plum-soft); color: var(--plum-ink); border: 1px solid color-mix(in srgb, var(--plum) 35%, var(--border)); }}
  .mode-chip.is-base {{ background: var(--primary-soft); color: var(--primary-ink); border: 1px solid var(--border); }}

  /* Main Container */
  .container {{
    max-width: 1080px;
    margin: 0 auto;
    padding: 24px 20px 64px;
  }}
  .view {{ display: none; animation: fadeIn .22s ease; }}
  .view.active {{ display: block; }}
  @keyframes fadeIn {{ from {{ opacity: 0; transform: translateY(4px); }} to {{ opacity: 1; transform: none; }} }}

  /* Hero card */
  .hero {{
    background: linear-gradient(135deg, var(--primary-soft) 0%, var(--card) 58%, var(--teal-soft) 100%);
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 26px 28px;
    margin-bottom: 20px;
    box-shadow: var(--shadow);
  }}
  .hero-kicker {{
    display: inline-flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 6px;
    font-size: 11.5px;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--primary-ink);
    background: var(--card);
    padding: 4px 10px;
    border-radius: 99px;
    border: 1px solid var(--border);
    margin-bottom: 10px;
  }}
  .hero h1 {{
    margin: 0 0 8px;
    font-size: clamp(24px, 3.2vw, 33px);
    letter-spacing: -0.025em;
    line-height: 1.15;
  }}
  .hero p {{
    margin: 0;
    color: var(--muted);
    max-width: 78ch;
    font-size: 14.5px;
  }}
  .hero-meta {{
    margin-top: 14px;
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    align-items: center;
    justify-content: space-between;
  }}
  .source-note {{
    font-size: 12px;
    color: var(--muted);
    background: var(--card);
    border: 1px dashed var(--border-strong);
    border-radius: 9px;
    padding: 8px 12px;
    margin-top: 14px;
  }}

  /* Segmented level toggle (Notes) */
  .seg-bar {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    margin-bottom: 18px;
  }}
  .seg-group {{
    display: inline-flex;
    background: var(--card);
    border: 1px solid var(--border);
    padding: 4px;
    border-radius: 10px;
    gap: 4px;
  }}
  .seg-btn {{
    border: 0;
    background: transparent;
    color: var(--muted);
    padding: 6px 13px;
    border-radius: 7px;
    font-weight: 700;
    font-size: 13px;
    cursor: pointer;
    transition: all .15s;
  }}
  .seg-btn.active {{
    background: var(--primary);
    color: #fff;
  }}
  .toc-pills {{
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin-bottom: 20px;
  }}
  .toc-pill {{
    font-size: 12.2px;
    font-weight: 600;
    text-decoration: none;
    color: var(--muted);
    background: var(--card);
    border: 1px solid var(--border);
    padding: 5px 11px;
    border-radius: 99px;
    transition: all .15s;
  }}
  .toc-pill:hover {{
    color: var(--primary-ink);
    border-color: var(--primary);
    background: var(--primary-soft);
  }}

  /* Section cards */
  .sec {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 22px 24px;
    margin-bottom: 18px;
    box-shadow: var(--shadow);
    scroll-margin-top: 84px;
  }}
  .sec-head {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    flex-wrap: wrap;
    margin-bottom: 14px;
    padding-bottom: 10px;
    border-bottom: 1px solid var(--border);
  }}
  .sec-title {{
    margin: 0;
    font-size: 19px;
    font-weight: 800;
    letter-spacing: -0.015em;
    display: flex;
    align-items: center;
    gap: 9px;
  }}
  .sec-num {{
    width: 28px;
    height: 28px;
    border-radius: 8px;
    background: var(--primary-soft);
    color: var(--primary-ink);
    font-size: 13px;
    font-weight: 800;
    display: grid;
    place-items: center;
    flex-shrink: 0;
  }}
  .badge {{
    display: inline-flex;
    align-items: center;
    font-size: 10.5px;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    padding: 2.5px 8px;
    border-radius: 99px;
    white-space: nowrap;
  }}
  .badge-base {{ background: var(--primary-soft); color: var(--primary-ink); }}
  .badge-adv {{ background: var(--plum-soft); color: var(--plum-ink); }}
  .badge-amber {{ background: var(--amber-soft); color: var(--amber-ink); }}
  .badge-teal {{ background: var(--teal-soft); color: var(--teal-ink); }}

  /* Hide elevated content when base-only is toggled */
  body.base-only .adv-only {{ display: none !important; }}

  .def-box {{
    background: var(--primary-soft);
    border-left: 4px solid var(--primary);
    padding: 13px 16px;
    border-radius: 0 10px 10px 0;
    margin: 12px 0;
    font-size: 15px;
  }}
  .callout {{
    background: var(--amber-soft);
    border-left: 4px solid var(--amber);
    padding: 12px 15px;
    border-radius: 0 10px 10px 0;
    margin: 12px 0;
    font-size: 14px;
    color: var(--ink);
  }}
  .callout-teal {{
    background: var(--teal-soft);
    border-left-color: var(--teal);
  }}
  .callout-plum {{
    background: var(--plum-soft);
    border-left-color: var(--plum);
  }}
  .eq-box {{
    font-family: var(--mono);
    font-size: 13.8px;
    font-weight: 700;
    background: var(--card-alt);
    border: 1px solid var(--border-strong);
    border-radius: 10px;
    padding: 11px 15px;
    margin: 10px 0;
    text-align: center;
    overflow-x: auto;
    color: var(--ink);
  }}
  .eq-label {{
    display: block;
    font-family: inherit;
    font-size: 11px;
    font-weight: 600;
    color: var(--muted);
    margin-bottom: 3px;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  }}

  /* Grids & Tables */
  .grid-2 {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 14px;
    margin: 12px 0;
  }}
  .grid-3 {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 12px;
    margin: 12px 0;
  }}
  .mini-card {{
    background: var(--card-alt);
    border: 1px solid var(--border);
    border-radius: 11px;
    padding: 13px 15px;
  }}
  .mini-card h4 {{
    margin: 0 0 6px;
    font-size: 14.5px;
    font-weight: 800;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 6px;
  }}
  .mini-card p, .mini-card ul {{
    margin: 0;
    font-size: 13.6px;
    color: var(--ink);
  }}
  .mini-card ul {{ padding-left: 18px; }}
  .mini-card li {{ margin: 3px 0; }}

  .tbl-wrap {{ overflow-x: auto; margin: 12px 0; }}
  table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 13.4px;
  }}
  th, td {{
    border: 1px solid var(--border);
    padding: 9px 11px;
    text-align: left;
    vertical-align: top;
  }}
  th {{
    background: var(--card-alt);
    font-weight: 800;
    color: var(--ink);
    font-size: 12.6px;
  }}
  .diagram-wrap {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 12px;
    margin: 14px 0;
    overflow-x: auto;
  }}
  .diagram-svg {{
    display: block;
    width: 100%;
    min-width: 580px;
    height: auto;
  }}
  .diagram-cap {{
    text-align: center;
    font-size: 12px;
    color: var(--muted);
    margin-top: 6px;
    font-weight: 600;
  }}

  /* Accordion for textbook Qs */
  details.qa {{
    border: 1px solid var(--border);
    border-radius: 10px;
    margin: 8px 0;
    background: var(--card-alt);
    overflow: hidden;
  }}
  details.qa summary {{
    cursor: pointer;
    padding: 11px 14px;
    font-weight: 700;
    font-size: 14px;
    list-style: none;
    display: flex;
    align-items: flex-start;
    gap: 9px;
  }}
  details.qa summary::-webkit-details-marker {{ display: none; }}
  details.qa summary::before {{
    content: "▸";
    color: var(--primary);
    font-weight: 900;
    transition: transform .15s;
    flex-shrink: 0;
  }}
  details.qa[open] summary::before {{ transform: rotate(90deg); }}
  details.qa .qa-body {{
    padding: 0 15px 13px 32px;
    font-size: 13.8px;
    color: var(--ink);
    border-top: 1px dashed var(--border);
    padding-top: 10px;
    background: var(--card);
  }}

  /* ---------- TESTS VIEW ---------- */
  .level-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(215px, 1fr));
    gap: 12px;
    margin-bottom: 18px;
  }}
  .lvl-card {{
    text-align: left;
    border: 2px solid var(--border);
    background: var(--card);
    border-radius: 14px;
    padding: 14px 16px;
    cursor: pointer;
    transition: all .18s ease;
    position: relative;
    overflow: hidden;
    color: var(--ink);
    box-shadow: var(--shadow);
  }}
  .lvl-card:hover {{ transform: translateY(-2px); box-shadow: var(--shadow-lg); }}
  .lvl-card.active {{ border-color: var(--lvl-color); background: color-mix(in srgb, var(--lvl-color) 7%, var(--card)); }}
  .lvl-top {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 4px;
  }}
  .lvl-name {{
    font-weight: 900;
    font-size: 17px;
    color: var(--lvl-color);
  }}
  .lvl-count {{
    font-size: 11.5px;
    font-weight: 800;
    padding: 2px 8px;
    border-radius: 99px;
    background: var(--card-alt);
    color: var(--muted);
  }}
  .lvl-sub {{
    font-size: 12px;
    color: var(--muted);
    line-height: 1.35;
    min-height: 33px;
  }}
  .mini-bar {{
    margin-top: 10px;
    height: 6px;
    background: var(--card-alt);
    border-radius: 99px;
    overflow: hidden;
  }}
  .mini-bar > span {{
    display: block;
    height: 100%;
    background: var(--lvl-color);
    border-radius: 99px;
    transition: width .25s ease;
  }}

  .quiz-hud {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 14px 18px;
    margin-bottom: 16px;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    box-shadow: var(--shadow);
  }}
  .hud-stats {{
    display: flex;
    flex-wrap: wrap;
    gap: 14px;
    align-items: center;
  }}
  .stat {{
    display: flex;
    flex-direction: column;
    line-height: 1.15;
  }}
  .stat b {{ font-size: 18px; font-weight: 900; }}
  .stat span {{ font-size: 11px; color: var(--muted); font-weight: 600; }}
  .hud-controls {{
    display: flex;
    flex-wrap: wrap;
    gap: 7px;
    align-items: center;
  }}
  .btn {{
    border: 1px solid var(--border-strong);
    background: var(--card);
    color: var(--ink);
    padding: 7px 13px;
    border-radius: 9px;
    font-weight: 700;
    font-size: 12.8px;
    cursor: pointer;
    transition: all .15s;
    display: inline-flex;
    align-items: center;
    gap: 5px;
  }}
  .btn:hover {{ background: var(--card-alt); border-color: var(--primary); }}
  .btn-primary {{
    background: var(--primary);
    color: #fff;
    border-color: var(--primary);
  }}
  .btn-primary:hover {{ filter: brightness(1.06); background: var(--primary); }}
  .btn-danger:hover {{ background: var(--red-soft); border-color: var(--red); color: var(--red); }}
  .btn.active-pill {{
    background: var(--primary-soft);
    border-color: var(--primary);
    color: var(--primary-ink);
  }}
  .btn:disabled {{ opacity: .45; cursor: not-allowed; }}

  /* Filter row */
  .filter-row {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    margin-bottom: 14px;
  }}
  .pill-group {{
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
  }}

  /* Question number dots (single-question mode) */
  .q-dots {{
    display: flex;
    flex-wrap: wrap;
    gap: 5px;
    margin-bottom: 14px;
  }}
  .q-dot {{
    width: 30px;
    height: 30px;
    border-radius: 8px;
    border: 1px solid var(--border);
    background: var(--card);
    color: var(--muted);
    font-size: 12px;
    font-weight: 700;
    cursor: pointer;
    transition: all .12s;
  }}
  .q-dot.current {{ outline: 2.5px solid var(--primary); outline-offset: 1px; color: var(--ink); }}
  .q-dot.ok {{ background: var(--primary); border-color: var(--primary); color: #fff; }}
  .q-dot.bad {{ background: var(--red); border-color: var(--red); color: #fff; }}

  /* Question Card */
  .q-card {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 20px 22px;
    margin-bottom: 14px;
    box-shadow: var(--shadow);
  }}
  .q-meta {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    margin-bottom: 10px;
    flex-wrap: wrap;
  }}
  .q-num-badge {{
    font-size: 12px;
    font-weight: 800;
    color: var(--muted);
  }}
  .q-text {{
    font-size: 16.5px;
    font-weight: 700;
    margin: 0 0 15px;
    line-height: 1.42;
  }}
  .opt-list {{
    display: grid;
    gap: 9px;
  }}
  .opt-btn {{
    display: flex;
    align-items: flex-start;
    gap: 11px;
    text-align: left;
    width: 100%;
    padding: 12px 14px;
    border-radius: 11px;
    border: 1.5px solid var(--border);
    background: var(--card-alt);
    color: var(--ink);
    font-size: 14.5px;
    line-height: 1.4;
    cursor: pointer;
    transition: all .14s ease;
    font-family: inherit;
  }}
  .opt-btn:hover:not(:disabled) {{
    border-color: var(--primary);
    background: var(--primary-soft);
  }}
  .opt-btn:disabled {{ cursor: default; }}
  .opt-letter {{
    width: 26px;
    height: 26px;
    border-radius: 7px;
    background: var(--card);
    border: 1px solid var(--border-strong);
    display: grid;
    place-items: center;
    font-size: 12.5px;
    font-weight: 800;
    flex-shrink: 0;
    color: var(--muted);
  }}
  .opt-btn.correct {{
    border-color: var(--primary);
    background: var(--primary-soft);
    color: var(--ink);
    font-weight: 600;
  }}
  .opt-btn.correct .opt-letter {{
    background: var(--primary);
    border-color: var(--primary);
    color: #fff;
  }}
  .opt-btn.wrong {{
    border-color: var(--red);
    background: var(--red-soft);
    color: var(--ink);
  }}
  .opt-btn.wrong .opt-letter {{
    background: var(--red);
    border-color: var(--red);
    color: #fff;
  }}
  .exp-box {{
    margin-top: 13px;
    padding: 12px 15px;
    border-radius: 10px;
    font-size: 13.8px;
    line-height: 1.48;
    border: 1px solid var(--border);
    animation: fadeIn .18s ease;
  }}
  .exp-box.ok {{ background: var(--primary-soft); border-color: var(--primary); }}
  .exp-box.bad {{ background: var(--red-soft); border-color: var(--red); }}
  .exp-head {{
    font-weight: 800;
    margin-bottom: 3px;
    display: flex;
    align-items: center;
    gap: 6px;
  }}
  .q-nav-row {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    margin-top: 16px;
    padding-top: 12px;
    border-top: 1px solid var(--border);
  }}

  /* Summary banner when level done */
  .summary-card {{
    background: linear-gradient(135deg, var(--primary-soft), var(--card));
    border: 2px solid var(--primary);
    border-radius: 16px;
    padding: 22px 24px;
    margin-bottom: 18px;
    box-shadow: var(--shadow-lg);
  }}
  .summary-card h3 {{ margin: 0 0 6px; font-size: 22px; }}
  .summary-score {{ font-size: 38px; font-weight: 900; color: var(--primary-ink); line-height: 1.1; }}

  /* ---------- FLASHCARDS VIEW ---------- */
  .fc-cats {{
    display: flex;
    flex-wrap: wrap;
    gap: 7px;
    margin-bottom: 14px;
  }}
  .cat-pill {{
    border: 1px solid var(--border);
    background: var(--card);
    color: var(--muted);
    padding: 6px 12px;
    border-radius: 99px;
    font-size: 12.6px;
    font-weight: 700;
    cursor: pointer;
    transition: all .15s;
  }}
  .cat-pill:hover {{ border-color: var(--primary); color: var(--ink); }}
  .cat-pill.active {{
    background: var(--primary);
    border-color: var(--primary);
    color: #fff;
  }}

  .fc-stage {{
    max-width: 680px;
    margin: 18px auto 14px;
    perspective: 1200px;
  }}
  .fc-card {{
    position: relative;
    width: 100%;
    min-height: 315px;
    transform-style: preserve-3d;
    transition: transform .5s cubic-bezier(.22,1,.36,1);
    cursor: pointer;
  }}
  .fc-card.flipped {{ transform: rotateY(180deg); }}
  .fc-face {{
    position: absolute;
    inset: 0;
    backface-visibility: hidden;
    -webkit-backface-visibility: hidden;
    border-radius: 18px;
    border: 1.5px solid var(--border-strong);
    box-shadow: var(--shadow-lg);
    padding: 22px 26px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    background: var(--card);
    overflow-y: auto;
  }}
  .fc-back {{
    transform: rotateY(180deg);
    background: linear-gradient(160deg, var(--primary-soft) 0%, var(--card) 55%);
    border-color: var(--primary);
  }}
  .fc-top {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    font-size: 12px;
    color: var(--muted);
    font-weight: 700;
  }}
  .fc-body {{
    text-align: center;
    margin: 14px 0;
    white-space: pre-line;
  }}
  .fc-front .fc-body {{
    font-size: clamp(20px, 2.8vw, 27px);
    font-weight: 800;
    letter-spacing: -0.015em;
    line-height: 1.25;
  }}
  .fc-back .fc-body {{
    font-size: 15.8px;
    font-weight: 600;
    line-height: 1.5;
    text-align: left;
  }}
  .fc-hint-text {{
    font-size: 12.8px;
    color: var(--amber-ink);
    background: var(--amber-soft);
    padding: 5px 12px;
    border-radius: 99px;
    display: inline-block;
    margin-top: 10px;
    font-weight: 600;
  }}
  .fc-note {{
    font-size: 12.8px;
    color: var(--muted);
    border-top: 1px dashed var(--border-strong);
    padding-top: 9px;
    line-height: 1.4;
  }}
  .fc-foot-prompt {{
    text-align: center;
    font-size: 12px;
    color: var(--muted);
  }}
  .fc-controls {{
    max-width: 680px;
    margin: 0 auto 26px;
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
  }}
  .fc-rate-group {{ display: flex; gap: 8px; }}
  .btn-know {{
    background: var(--primary);
    color: #fff;
    border-color: var(--primary);
  }}
  .btn-know:hover {{ filter: brightness(1.06); background: var(--primary); }}
  .btn-learn {{
    background: var(--amber-soft);
    color: var(--amber-ink);
    border-color: var(--amber);
  }}
  .btn-learn:hover {{ background: var(--amber); color: #fff; }}
  .kbd-tip {{
    max-width: 680px;
    margin: -14px auto 26px;
    text-align: center;
    font-size: 11.8px;
    color: var(--muted);
  }}
  kbd {{
    font-family: var(--mono);
    font-size: 11px;
    padding: 1.5px 5px;
    border-radius: 5px;
    border: 1px solid var(--border-strong);
    background: var(--card-alt);
    color: var(--ink);
  }}

  .cheatsheet {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 20px 22px;
    box-shadow: var(--shadow);
  }}
  .cheatsheet h3 {{
    margin: 0 0 12px;
    font-size: 18px;
    font-weight: 800;
    display: flex;
    align-items: center;
    gap: 8px;
  }}
  .num-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 10px;
    margin: 10px 0 16px;
  }}
  .num-tile {{
    background: var(--card-alt);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 11px 12px;
    text-align: center;
  }}
  .num-tile b {{
    display: block;
    font-size: 20px;
    font-weight: 900;
    color: var(--primary-ink);
    line-height: 1.15;
  }}
  .num-tile span {{
    font-size: 11.8px;
    color: var(--muted);
  }}

  @media (max-width: 1120px) {{
    .pt-long {{ display: none; }}
    .pt-short {{ display: inline; }}
  }}
  @media (max-width: 640px) {{
    .topbar-inner {{ padding: 10px 14px; gap: 10px; }}
    .top-actions {{ width: 100%; justify-content: space-between; }}
    .container {{ padding: 16px 14px 48px; }}
    .sec {{ padding: 16px 16px; }}
    .hero {{ padding: 18px 18px; }}
    .fc-card {{ min-height: 330px; }}
    .fc-face {{ padding: 18px 18px; }}
    .fc-controls {{ justify-content: center; }}
  }}
  @media print {{
    .topbar, .seg-bar, .toc-pills, .nav-tabs, #view-tests, #view-cards {{ display: none !important; }}
    #view-notes {{ display: block !important; }}
    .sec {{ box-shadow: none; break-inside: avoid; }}
  }}
</style>
</head>
<body>

<header class="topbar">
  <div class="topbar-inner">
    <div class="brand">
      <div class="brand-icon" aria-hidden="true">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/>
          <path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/>
        </svg>
      </div>
      <div>
        <div class="brand-title">§ 22. Фотосинтез</div>
        <div class="brand-sub">Биология · 11 кл. · Дашков, Песнякевич, Головач (2021)</div>
      </div>
    </div>

    <nav class="nav-tabs" role="tablist" aria-label="Разделы">
      <button class="nav-tab active" data-view="notes" role="tab" aria-selected="true">Конспект</button>
      <button class="nav-tab" data-view="tests" role="tab" aria-selected="false">Тесты <span class="tab-pill" id="navTestsPill">80</span></button>
      <button class="nav-tab" data-view="cards" role="tab" aria-selected="false">Карточки <span class="tab-pill" id="navCardsPill">{len(cards_clean)}</span></button>
    </nav>

    <div class="top-actions">
      <label class="profile-toggle on" id="profileToggleLabel" title="Показать или скрыть материал профильного учебника (profil.adu.by — § 22 и § 22-1)">
        <input type="checkbox" id="profileToggle" checked>
        <span class="pt-track" aria-hidden="true"><span class="pt-thumb"></span></span>
        <span><span class="pt-long">Профильный учебник</span><span class="pt-short">Профиль</span></span>
      </label>
      <div class="progress-chip" id="globalProgress" title="Общий прогресс по тестам и карточкам">✓ 0/80 · ★ 0/{len(cards_clean)}</div>
      <button class="icon-btn" id="themeBtn" title="Светлая / тёмная тема" aria-label="Переключить тему">🌙</button>
    </div>
  </div>
</header>

<main class="container">

  <!-- ==================== VIEW 1: КОНСПЕКТ ==================== -->
  <section id="view-notes" class="view active">
    <div class="hero">
      <div class="hero-kicker">Глава 3 · Обмен веществ и преобразование энергии · § 22 <span id="heroModeChip" class="mode-chip is-prof">Профиль вкл.</span></div>
      <h1>Фотосинтез — полный конспект</h1>
      <p>Структурированный разбор параграфа с наглядными схемами, уравнениями, ловушками экзаменов и готовыми ответами на все 7 вопросов учебника (с. 120). Помечено, что относится к <b>базовому уровню</b>, а что — к <b>профильному</b> (profil.adu.by).</p>
      <div class="source-note">
        <b>Об источнике:</b> прямая PDF-ссылка с <i>e-padruchnik.adu.by</i> недоступна для автоматического чтения, поэтому конспект, термины, опыты и повышенный материал точно сверены с официальным электронным приложением этих же авторов (<b>profil.adu.by</b> — § 22 и § 22-1, М. Л. Дашков, А. Г. Песнякевич, А. М. Головач, 2021) и всеми 7 заданиями на с. 120 учебника.
      </div>
    </div>

    <div class="seg-bar">
      <div class="seg-group" role="group" aria-label="Переключатель профильного учебника">
        <button class="seg-btn active" id="lvlAllBtn">Базовый + Профильный</button>
        <button class="seg-btn" id="lvlBaseBtn">Только базовый</button>
      </div>
      <div style="display:flex;gap:8px;flex-wrap:wrap">
        <button class="btn" onclick="switchView('tests')">Перейти к тестам →</button>
        <button class="btn" onclick="window.print()">Печать / PDF</button>
      </div>
    </div>

    <div class="toc-pills" aria-label="Оглавление конспекта">
      <a class="toc-pill" href="#s1">1. Понятие и автотрофы</a>
      <a class="toc-pill adv-only" href="#s2">2. История открытия</a>
      <a class="toc-pill" href="#s3">3. Хлоропласт</a>
      <a class="toc-pill" href="#s4">4. Пигменты и опыты</a>
      <a class="toc-pill" href="#s5">5. Фотосистемы I и II</a>
      <a class="toc-pill" href="#s6">6. Световая фаза</a>
      <a class="toc-pill" href="#s7">7. Темновая фаза (C₃)</a>
      <a class="toc-pill adv-only" href="#s8">8. C₄ и CAM</a>
      <a class="toc-pill" href="#s9">9. Сравнение, значение<span class="adv-only">, хемосинтез</span></a>
      <a class="toc-pill" href="#s10">10. Разбор 7 вопросов (с. 120)</a>
    </div>

    <!-- Section 1 -->
    <article class="sec" id="s1">
      <div class="sec-head">
        <h2 class="sec-title"><span class="sec-num">1</span> Понятие фотосинтеза и группы автотрофов</h2>
        <span class="badge badge-base">Базовый</span>
      </div>
      <div class="def-box">
        <b>Фотосинтез</b> — это процесс образования органических веществ из углекислого газа и воды, протекающий с поглощением энергии света при участии фотосинтетических пигментов.
      </div>
      <p>Фотосинтез относится к <b>пластическому обмену (анаболизму)</b>, так как из простых неорганических соединений синтезируются сложные органические с <b>поглощением</b> (запасанием) энергии. Энергия света преобразуется в энергию химических связей органических веществ.</p>
      <div class="grid-2">
        <div class="mini-card">
          <h4>Фотоавтотрофы <span class="badge badge-amber">свет</span></h4>
          <p>Используют для синтеза органики <b>энергию света</b>. Примеры: зелёные растения, водоросли, цианобактерии<span class="adv-only">, а также <i>зелёные и пурпурные серобактерии</i></span>.</p>
        </div>
        <div class="mini-card">
          <h4>Хемоавтотрофы <span class="badge badge-teal">окисление</span></h4>
          <p>Используют энергию <b>реакций окисления неорганических веществ</b>. Примеры: железобактерии, бесцветные серобактерии, нитрифицирующие и водородные бактерии.</p>
        </div>
      </div>
    </article>

    <!-- Section 2: History -->
    <article class="sec adv-only" id="s2">
      <div class="sec-head">
        <h2 class="sec-title"><span class="sec-num">2</span> История открытия фотосинтеза</h2>
        <span class="badge badge-adv">Повышенный</span>
      </div>
      <div class="tbl-wrap">
        <table>
          <thead><tr><th>Учёный</th><th>Год / век</th><th>Опыт / вклад</th><th>Важное уточнение</th></tr></thead>
          <tbody>
            <tr><td><b>Я. ван Гельмонт</b> (Нидерланды)</td><td>XVII в.</td><td>5 лет поливал ветвь ивы в горшке только водой: масса ивы <b>+≈75 кг</b>, почвы <b>−57 г</b>.</td><td>Ошибочный вывод: вещества образуются <i>только из воды</i> (не учёл CO₂).</td></tr>
            <tr><td><b>Дж. Пристли</b> (Великобритания)</td><td>1771, 1778</td><td>Веточка мяты «исправила воздух», испорченный горящей свечой. Открыл O₂ и доказал поглощение CO₂ и выделение O₂.</td><td><b>Открытие фотосинтеза принадлежит Пристли</b>, но он не учёл роль света.</td></tr>
            <tr><td><b>Я. Ингенхауз</b> (Нидерланды)</td><td>1796</td><td>Наблюдал пузырьки O₂ у ветви под водой на свету (в темноте — нет). Уравнение: CO₂ + вода = раст. ткани + O₂.</td><td>Доказал, что фотосинтез идёт <b>только на свету</b>.</td></tr>
            <tr><td><b>М. Кальвин</b> (США)</td><td>Ноб. пр. 1961</td><td>Исследовал C₃-цикл фиксации CO₂ (<b>цикл Кальвина</b>).</td><td>РДФ → ФГК → ФГА → глюкоза / регенерация РДФ.</td></tr>
            <tr><td><b>М. Д. Хэтч, Ч. Р. Слэк</b> (Австралия)</td><td>1960-е</td><td>Детально описали <b>C₄-путь</b> ассимиляции CO₂.</td><td>Характерен для кукурузы, сорго, проса, сахарного тростника.</td></tr>
            <tr><td><b>С. Н. Виноградский</b> (Россия)</td><td>конец XIX в. (1887)</td><td>Открыл <b>хемосинтез</b>.</td><td>Бактерии создают органику без света, окисляя неорганические вещества.</td></tr>
            <tr><td><b>Метод меченых атомов</b> (¹⁸O)</td><td>XX в.</td><td>H₂¹⁸O → выделяется <b>¹⁸O₂</b>; C¹⁸O₂ + H₂¹⁶O → выделяется <b>¹⁶O₂</b>.</td><td>Доказывает: источник O₂ — <b>вода</b>, а не углекислый газ!</td></tr>
          </tbody>
        </table>
      </div>
    </article>

    <!-- Section 3: Chloroplast -->
    <article class="sec" id="s3">
      <div class="sec-head">
        <h2 class="sec-title"><span class="sec-num">3</span> Хлоропласт и локализация процессов</h2>
        <span class="badge badge-base">Базовый</span>
      </div>
      <p>У растений и водорослей фотосинтез протекает в двумембранных пластидах — <b>хлоропластах</b> (имеют форму двояковыпуклой линзы). Внутреннее содержимое называется <b>стромой</b> (содержит кольцевую ДНК, РНК, рибосомы 70S и ферменты цикла Кальвина). Внутренняя мембрана образует уплощённые мешочки — <b>тилакоиды</b>, собранные в стопки (<b>граны</b>) и соединённые вытянутыми тилакоидами (<b>ламеллами</b>).</p>
      <div class="diagram-wrap">
        {SVG_CHLOROPLAST}
        <div class="diagram-cap">Рис. 1. Строение хлоропласта и разделение световой и темновой фаз</div>
      </div>
      <div class="callout callout-teal adv-only">
        <b>Важно про бактерии:</b> у фотосинтезирующих прокариот (цианобактерии, зелёные и пурпурные серобактерии) мембранных органоидов и <b>хлоропластов нет</b>! Фотосинтез идёт у них в цитоплазме на хорошо развитых мембранных структурах — <i>впячиваниях плазмалеммы</i>.
      </div>
    </article>

    <!-- Section 4: Pigments -->
    <article class="sec" id="s4">
      <div class="sec-head">
        <h2 class="sec-title"><span class="sec-num">4</span> Фотосинтетические пигменты и опыты с ними</h2>
        <span class="badge badge-base">Базовый + Повышенный</span>
      </div>
      <p><b>Фотосинтетические пигменты</b> — окрашенные органические соединения в мембранах тилакоидов. Окраска зависит от того, какие лучи пигмент <i>отражает</i> (остальные он поглощает). Выделяют <b>3 основные группы</b>:</p>
      <div class="tbl-wrap">
        <table>
          <thead><tr><th>Группа пигментов</th><th>Окраска и спектр поглощения</th><th>У кого встречаются</th><th class="adv-only">Особенности строения / роли</th></tr></thead>
          <tbody>
            <tr>
              <td><b>Хлорофиллы</b><br><span style="font-size:12px;color:var(--muted)">a, b, c, d, e</span></td>
              <td>Оттенки зелёного (<b>a</b> — сине-зелёный, <b>b</b> — жёлто-зелёный). Поглощают <b>сине-фиолетовый и красный</b> свет, отражают зелёный.</td>
              <td><b>a</b> — все растения, водоросли, цианобактерии.<br><b>b</b> — растения, зелёные и эвгленовые.<br><span class="adv-only"><b>c</b> — бурые водоросли; <b>d</b> — красные.</span></td>
              <td class="adv-only">Гидрофильное <b>порфириновое ядро</b> (4 N-кольца + <b>Mg²⁺</b>) на поверхности мембраны + гидрофобный хвост <b>фитола (C₂₀H₃₉OH)</b> как якорь. Сложный эфир хлорофиллиновой к-ты, <b>CH₃OH</b> и <b>C₂₀H₃₉OH</b>.</td>
            </tr>
            <tr class="adv-only">
              <td><b>Бактериохлорофиллы</b></td>
              <td>Поглощают более длинноволновый красный свет и даже <b>ИК-излучение</b>.</td>
              <td>Зелёные и пурпурные серобактерии (<b>НЕ</b> цианобактерии!).</td>
              <td>Сходны по структуре с хлорофиллами; осваивают спектр, недоступный растениям.</td>
            </tr>
            <tr>
              <td><b>Каротиноиды</b><br><span style="font-size:12px;color:var(--muted)">каротины и ксантофиллы</span></td>
              <td>Жёлтые, оранжевые, красные, бурые. Поглощают <b>сине-фиолетовый</b> свет.</td>
              <td>Растения, большинство водорослей (осенью видны при разрушении хлорофилла).</td>
              <td class="adv-only">Гидрофобные. <b>Каротины</b> — только C и H (<i>β-каротин</i> = провитамин A; <i>ликопин</i> — томаты, арбуз). <b>Ксантофиллы</b> — есть 2+ полярные O-группы. Защищают хлорофилл от избытка света и окисления O₂.</td>
            </tr>
            <tr>
              <td><b>Фикобилины</b><br><span style="font-size:12px;color:var(--muted)">фикоэритрин, фикоцианин</span></td>
              <td>Фикоэритрин — красный, фикоцианин — синий. Поглощают <b>оранжевый, жёлтый и зелёный</b> свет.</td>
              <td>Красные водоросли и цианобактерии.</td>
              <td class="adv-only"><b>Гидрофильные!</b> В комплексе с белками прикреплены к поверхности мембран тилакоидов. Позволяют красным водорослям жить на глубинах <b>до 200 м</b>.</td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="diagram-wrap">
        {SVG_SPECTRUM}
        <div class="diagram-cap">Рис. 2. Спектры поглощения пигментов (зелёную область хлорофилл отражает!)</div>
      </div>

      <div class="grid-2 adv-only">
        <div class="callout callout-plum" style="margin:0">
          <b>Хлорофилл vs Гем (ловушка ЦТ!):</b><br>
          Порфириновое ядро + <b>Mg²⁺</b> → основа <b>хлорофилла</b>.<br>
          Порфириновое ядро + <b>Fe²⁺</b> → основа <b>гема</b> (гемоглобин, миоглобин, каталаза, цитохромы).
        </div>
        <div class="callout" style="margin:0">
          <b>Опыты с пигментами (profil.adu.by):</b>
          <ul style="margin:5px 0 0;padding-left:18px;font-size:13.2px">
            <li><b>Метод Крауса</b> (вытяжка + бензин + капли воды): верхний (бензин, зелёный) = <i>хлорофиллы + каротины</i>; нижний (спирт, жёлтый) = <i>ксантофиллы</i>.</li>
            <li><b>+ Щёлочь (NaOH/KOH):</b> омыление хлорофилла → уходит в <i>нижний спиртовой</i> слой. Каротины и ксантофиллы не реагируют.</li>
            <li><b>+ Кислота (HCl):</b> Mg²⁺ → 2H⁺, образуется бурый <b>феофитин</b> (ацетат Cu/Zn возвращает зелёный, но токсичен!).</li>
          </ul>
        </div>
      </div>
    </article>

    <!-- Section 5: Photosystems -->
    <article class="sec" id="s5">
      <div class="sec-head">
        <h2 class="sec-title"><span class="sec-num">5</span> Фотосистемы I и II</h2>
        <span class="badge badge-base">Базовый + Повышенный</span>
      </div>
      <p><b>Фотосистемы</b> — сложные пигмент-белковые комплексы, пронизывающие мембрану тилакоида. Каждая фотосистема состоит из <b>3 частей</b>:</p>
      <div class="grid-3">
        <div class="mini-card"><h4>1. Светособирающая антенна</h4><p>Несколько сотен молекул пигментов; поглощают свет и передают всю энергию в реакционный центр.</p></div>
        <div class="mini-card"><h4>2. Реакционный центр</h4><p>Особая молекула хлорофилла <i>a</i> («молекула-ловушка»). Переходит в возбуждённое состояние и отдаёт электрон.</p></div>
        <div class="mini-card"><h4>3. Переносчики электронов</h4><p>Принимают возбуждённый электрон и передают его дальше по электрон-транспортной цепи (ЭТЦ).</p></div>
      </div>
      <div class="tbl-wrap">
        <table>
          <thead><tr><th>Признак</th><th>Фотосистема II (ФС II)</th><th>Фотосистема I (ФС I)</th></tr></thead>
          <tbody>
            <tr class="adv-only"><td><b>Реакционный центр</b></td><td>Хлорофилл <b>P₆₈₀</b> (максимум 680 нм)</td><td>Хлорофилл <b>P₇₀₀</b> (максимум 700 нм)</td></tr>
            <tr><td><b>Ферментный комплекс фотолиза воды</b></td><td><b>Есть!</b> <span class="adv-only">(с участием ионов <b>Mn</b> и <b>Ca</b>)</span></td><td>Отсутствует</td></tr>
            <tr><td><b>Источник электронов для восстановления</b></td><td>Вода (при фотолизе)</td><td>Электроны из ФС II (по ЭТЦ)</td></tr>
            <tr><td><b>Куда уходит возбуждённый e⁻</b></td><td>По ЭТЦ к ФС I</td><td>На внешнюю сторону тилакоида (к НАДФ⁺)</td></tr>
          </tbody>
        </table>
      </div>
    </article>

    <!-- Section 6: Light phase -->
    <article class="sec" id="s6">
      <div class="sec-head">
        <h2 class="sec-title"><span class="sec-num">6</span> Световая фаза фотосинтеза</h2>
        <span class="badge badge-base">Базовый</span>
      </div>
      <p>Протекает <b>на мембранах тилакоидов</b> и <b>только при наличии света</b>. <span class="adv-only">Мембрана тилакоидов сходна с внутренней мембраной митохондрий тем, что также содержит <b>ЭТЦ</b> и <b>АТФ-синтетазу</b> (но другие виды цитохромов и переносчиков).</span></p>
      <div class="diagram-wrap">
        {SVG_LIGHT_PHASE}
        <div class="diagram-cap">Рис. 3. Механизм световой фазы на мембране тилакоида</div>
      </div>
      <ol style="padding-left:20px;margin:10px 0">
        <li><b>Поглощение света и транспорт электронов:</b> пигменты обеих фотосистем поглощают кванты света → молекулы-ловушки возбуждаются и отдают электроны. e⁻ из ФС I идут на внешнюю сторону тилакоида; e⁻ из ФС II по ЭТЦ восстанавливают ФС I.</li>
        <li><b>Фотолиз воды (в ФС II<span class="adv-only">, ионы Mn и Ca</span>):</b> электроны воды восстанавливают ФС II, O₂ выделяется наружу как побочный продукт, а протоны (H⁺) накапливаются <b>внутри тилакоида (люмене)</b>.
          <div class="eq-box"><span class="eq-label">Фотолиз воды</span>2H₂O → O₂↑ + 4e⁻ + 4H⁺</div>
        </li>
        <li><b>Синтез АТФ:</b> накопление H⁺ создаёт на мембране тилакоида <i>электрохимический потенциал</i>. Выходя обратно в строму через каналы <b>АТФ-синтетазы</b>, протоны дают энергию для синтеза АТФ из АДФ и H₃PO₄.</li>
        <li><b>Восстановление кофермента НАДФ⁺ (на внешней стороне тилакоида):</b>
          <div class="eq-box"><span class="eq-label">Восстановление НАДФ⁺</span>НАДФ⁺ + 2e⁻ + 2H⁺ → НАДФ·Н + Н⁺</div>
        </li>
      </ol>
      <div class="callout callout-teal">
        <b>Лайфхак из учебника (как не путать коферменты):</b><br>
        Буква <b>Д</b> в НА<b>Д</b> и ФА<b>Д</b> → клеточное <b>Д</b>ыхание (и брожение). Буква <b>Ф</b> в НАД<b>Ф</b> → <b>Ф</b>отосинтез!
        <span class="adv-only">(Химически НАДФ отличается от НАД только дополнительным остатком фосфорной кислоты.)</span>
      </div>
      <div class="grid-2">
        <div class="mini-card">
          <h4>Итоги световой фазы</h4>
          <ul>
            <li><b>O₂</b> — побочный продукт, выделяется в среду.</li>
            <li><b>АТФ</b> — энергия для темновой фазы.</li>
            <li><b>НАДФ·Н+Н⁺</b> — водород для восстановления CO₂.</li>
          </ul>
        </div>
        <div class="mini-card adv-only">
          <h4>Оксигенный vs аноксигенный <span class="badge badge-adv">повыш.</span></h4>
          <ul>
            <li><b>Оксигенный</b> (O₂ выделяется, донор — H₂O): растения, водоросли, <b>цианобактерии</b>.</li>
            <li><b>Аноксигенный</b> (без O₂, доноры — H₂S, S, H₂ и др.): пурпурные и зелёные серобактерии.</li>
          </ul>
        </div>
      </div>
    </article>

    <!-- Section 7: Dark phase -->
    <article class="sec" id="s7">
      <div class="sec-head">
        <h2 class="sec-title"><span class="sec-num">7</span> Темновая фаза (C₃-путь / цикл Кальвина) и уравнения</h2>
        <span class="badge badge-base">Базовый + Повышенный</span>
      </div>
      <p>Протекает <b>в строме хлоропласта</b>. Непосредственно <b>не требует света</b>, однако невозможна без продуктов световой фазы — <b>АТФ</b> и <b>НАДФ·Н+Н⁺</b>. <span class="adv-only">Поэтому в природе идёт почти одновременно со световой фазой; после выключения света затухает, но если добавить в пробирку АТФ и НАДФ·Н+Н⁺, синтез глюкозы возобновится в темноте до их истощения!</span></p>

      <div class="diagram-wrap">
        {SVG_CALVIN}
        <div class="diagram-cap">Рис. 4. Цикл Кальвина (C₃-путь) — золотая формула «6 — 12 — 18»</div>
      </div>

      <div class="adv-only">
        <ol style="padding-left:20px;margin:10px 0">
          <li><b>Фиксация (связывание) CO₂:</b> акцептор <b>РДФ</b> (рибулозо-1,5-дифосфат, C₅) + CO₂ + H₂O → (фермент <b>РДФ-карбоксилаза / Рубиско</b>, &gt;50% белков хлоропласта, самый распространённый белок Земли) → неустойчивое C₆-соединение → 2 молекулы <b>ФГК</b> (фосфоглицериновая кислота, C₃ — первичный продукт фиксации, поэтому <b>C₃-путь</b>).</li>
          <li><b>Восстановление ФГК:</b> с участием АТФ и НАДФ·Н+Н⁺ ФГК восстанавливается до <b>ФГА</b> (фосфоглицериновый альдегид, C₃).</li>
          <li><b>Превращение ФГА:</b> меньшая часть идёт на синтез <b>глюкозы</b> (и др. моносахаридов, спиртов, карбоновых к-т, аминокислот → далее крахмал, целлюлоза, липиды, белки); бóльшая часть с затратой АТФ регенерирует <b>РДФ</b>.</li>
        </ol>
        <div class="callout callout-plum">
          <b>Формулировка учебника profil.adu.by (выучи точно!):</b> для синтеза 1 молекулы глюкозы требуется <b>6 «оборотов»</b> цикла Кальвина: <b>5 из них</b> необходимы для регенерации РДФ, а <b>1</b> идёт собственно на образование глюкозы. Расходуется <b>6 РДФ</b>, <b>12 НАДФ·Н+Н⁺</b> (нужны 24 e⁻ и 24 H⁺ → фотолиз <b>12 H₂O</b>) и <b>18 АТФ</b>!
        </div>
        <div class="eq-box"><span class="eq-label">Общее уравнение темновой фазы (на 1 глюкозу)</span>6CO₂ + 12НАДФ·Н+Н⁺ + 18АТФ → C₆H₁₂O₆ + 6H₂O + 12НАДФ⁺ + 18АДФ + 18H₃PO₄</div>
        <div class="eq-box"><span class="eq-label">Фотолиз воды на 1 глюкозу</span>12H₂O → 6O₂↑ + 24e⁻ + 24H⁺</div>
      </div>

      <div class="grid-2">
        <div class="eq-box" style="margin:6px 0"><span class="eq-label">Суммарное уравнение (сокращённое, базовое)</span>6CO₂ + 6H₂O → C₆H₁₂O₆ + 6O₂↑</div>
        <div class="eq-box" style="margin:6px 0"><span class="eq-label">Суммарное уравнение (расширенное, точное)</span>6CO₂ + 12H₂O → C₆H₁₂O₆ + 6O₂↑ + 6H₂O</div>
      </div>
      <p style="font-size:13px;color:var(--muted);margin:4px 0 0">Над стрелкой подразумеваются условия: <b>свет, хлорофилл (фотосинтетические пигменты)</b>. Расширенное уравнение показывает, что все 6 O₂ образуются из 12 H₂O фотолиза, а 6 H₂O справа возникают заново в темновой фазе.</p>
    </article>

    <!-- Section 8: C4 & CAM -->
    <article class="sec adv-only" id="s8">
      <div class="sec-head">
        <h2 class="sec-title"><span class="sec-num">8</span> Альтернативные пути фиксации CO₂: C₄ и CAM</h2>
        <span class="badge badge-adv">Повышенный</span>
      </div>
      <div class="diagram-wrap">
        {SVG_C3_C4_CAM}
        <div class="diagram-cap">Рис. 5. Три стратегии фиксации CO₂ у растений</div>
      </div>
      <div class="tbl-wrap">
        <table>
          <thead><tr><th>Признак</th><th>C₃-путь (цикл Кальвина)</th><th>C₄-путь (Хэтча–Слэка)</th><th>CAM-фотосинтез</th></tr></thead>
          <tbody>
            <tr><td><b>Примеры растений</b></td><td>Большинство растений и водорослей</td><td>Кукуруза, просо, сорго, сахарный тростник</td><td>Суккуленты: толстянки, кактусы, каланхоэ</td></tr>
            <tr><td><b>Первичный акцептор / фермент</b></td><td>РДФ (C₅) / РДФ-карбоксилаза</td><td><b>ФЕП</b> (C₃) / <b>ФЕП-карбоксилаза</b> (активнее связывает CO₂!)</td><td><b>ФЕП</b> (C₃) ночью / <b>РДФ</b> днём</td></tr>
            <tr><td><b>Первичный продукт</b></td><td><b>ФГК</b> (C₃)</td><td><b>ЩУК</b> (C₄) → яблочная (или аспарагиновая) к-та</td><td>ЩУК (C₄) → <b>яблочная кислота</b> (в вакуолях)</td></tr>
            <tr><td><b>Где/когда разделены C₄ и C₃?</b></td><td>Разделения нет</td><td><b>В пространстве</b>: C₄ — в гиалоплазме <i>мезофилла</i>; C₃ — в <i>обкладке проводящего пучка</i> (ПВК возвращается в мезофилл)</td><td><b>Во времени</b> (в одной клетке): <i>ночью</i> устьица открыты (запас в вакуоли); <i>днём</i> закрыты (выход CO₂ в цикл Кальвина)</td></tr>
            <tr><td><b>Адаптивный смысл</b></td><td>Быстрый при высокой конц. CO₂</td><td>Эффективен при низком CO₂; меньше открыты устьица → экономия воды</td><td>Строжайшая экономия воды в засухе</td></tr>
          </tbody>
        </table>
      </div>
    </article>

    <!-- Section 9: Comparison, Significance, Chemosynthesis -->
    <article class="sec" id="s9">
      <div class="sec-head">
        <h2 class="sec-title"><span class="sec-num">9</span> Сравнение с дыханием, значение и хемосинтез</h2>
        <span class="badge badge-base">Базовый + Повышенный</span>
      </div>
      <h3 style="margin:4px 0 8px;font-size:15.5px">Фотосинтез vs аэробное дыхание</h3>
      <p style="font-size:13.8px;margin:0 0 8px"><b>Общие черты (сходство):</b> 1) сложные многостадийные ферментативные процессы; 2) идут на мембранах двумембранных органелл (тилакоиды / кристы); 3) включают ЭТЦ; 4) синтезируют АТФ через протонный градиент и АТФ-синтетазу.</p>
      <div class="tbl-wrap">
        <table>
          <thead><tr><th>Признак сравнения</th><th>Фотосинтез</th><th>Аэробное дыхание</th></tr></thead>
          <tbody>
            <tr><td><b>Тип обмена</b></td><td>Пластический (анаболизм)</td><td>Энергетический (катаболизм)</td></tr>
            <tr><td><b>Место в клетке</b></td><td>Хлоропласты</td><td>Цитоплазма и митохондрии</td></tr>
            <tr><td><b>Исходные вещества</b></td><td>CO₂ и H₂O</td><td>Органические вещества (глюкоза) и O₂</td></tr>
            <tr><td><b>Конечные продукты</b></td><td>Глюкоза (органика) и O₂</td><td>CO₂, H₂O и АТФ</td></tr>
            <tr><td><b>Энергия и свет</b></td><td>Свет обязателен; энергия поглощается и запасается</td><td>Свет не нужен; энергия высвобождается</td></tr>
            <tr><td><b>Кто осуществляет</b></td><td>Фотоавтотрофы (растения, водоросли, часть бактерий)</td><td>Большинство живых организмов (аэробы, вкл. растения!)</td></tr>
          </tbody>
        </table>
      </div>

      <h3 style="margin:16px 0 8px;font-size:15.5px">Значение фотосинтеза</h3>
      <ul style="padding-left:20px;margin:0 0 14px;font-size:14.2px">
        <li>Преобразует энергию Солнца в химическую энергию для всего живого (кроме хемоавтотрофов); основа пищевых цепей и строительный материал.</li>
        <li>Ключевое звено <b>круговорота углерода</b>; регулирует баланс O₂ и CO₂, сдерживает <b>парниковый эффект</b>.</li>
        <li>Возник <b>более 3 млрд лет назад</b> → биогенный O₂ сделал возможной жизнь аэробов и создал <b>озоновый экран</b> (защита от коротковолнового УФ, выход жизни на сушу).</li>
        <li>Ископаемое топливо (каменный уголь, нефть, горючие сланцы) — «законсервированная» энергия древнего фотосинтеза.</li>
      </ul>

      <div class="adv-only">
        <h3 style="margin:16px 0 8px;font-size:15.5px">Хемосинтез <span class="badge badge-adv">повыш.</span></h3>
        <div class="def-box" style="background:var(--plum-soft);border-left-color:var(--plum)">
          <b>Хемосинтез</b> (открыл <b>С. Н. Виноградский</b> в конце XIX в.) — способ автотрофного питания, при котором для образования органики используется энергия, выделяющаяся при <b>окислении неорганических веществ</b> (сначала запасается в АТФ). Единственные автотрофы, напрямую <b>не зависящие от Солнца</b> (важные продуценты пещер и океанических глубин!).
        </div>
        <div class="tbl-wrap">
          <table>
            <thead><tr><th>Группа бактерий</th><th>Что окисляют (реакция)</th><th>Роль в природе и практике</th></tr></thead>
            <tbody>
              <tr><td><b>Железобактерии</b></td><td>Fe²⁺ → Fe³⁺<br><code>4FeCO₃ + O₂ + 6H₂O → 4Fe(OH)₃ + 4CO₂↑ + Q</code></td><td>Образование железных руд в болотах, морях и водоёмах.</td></tr>
              <tr><td><b>Бесцветные серобактерии</b></td><td><code>2H₂S + O₂ → 2H₂O + 2S + Q</code><br>при нехватке H₂S: <code>2S + 3O₂ + 2H₂O → 2H₂SO₄ + Q</code></td><td>Выветривание пород, повреждение сооружений; очистка сточных вод, выделение металлов из руд.</td></tr>
              <tr><td><b>Нитрифицирующие</b></td><td><code>2NH₃ + 3O₂ → 2HNO₂ + 2H₂O + Q</code><br><code>2HNO₂ + O₂ → 2HNO₃ + Q</code></td><td>Образуют нитриты и нитраты — доступный источник азота для растений.</td></tr>
              <tr><td><b>Водородные</b></td><td><code>2H₂ + O₂ → 2H₂O + Q</code></td><td>Быстро связывают CO₂ → получение кормового/пищевого белка, поглощение CO₂ на подлодках и космических кораблях.</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </article>

    <!-- Section 10: Textbook questions -->
    <article class="sec" id="s10">
      <div class="sec-head">
        <h2 class="sec-title"><span class="sec-num">10</span> Разбор всех 7 вопросов учебника (с. 120)</h2>
        <span class="badge badge-base">Домашка</span>
      </div>
      <details class="qa">
        <summary>1. Фотосинтез является процессом пластического или энергетического обмена? Почему?</summary>
        <div class="qa-body">Пластического обмена (анаболизма), потому что из простых неорганических веществ (CO₂ и H₂O) с поглощением энергии света синтезируются сложные органические вещества (углеводы).</div>
      </details>
      <details class="qa">
        <summary>2. В каких органоидах растительной клетки происходит фотосинтез? Что представляет собой фотосистема? Какую функцию она выполняет?</summary>
        <div class="qa-body">В <b>хлоропластах</b>. Фотосистема — пигмент-белковый комплекс в мембранах тилакоидов (состоит из светособирающей антенны, реакционного центра — хлорофилла <i>a</i> — и переносчиков электронов). Функция: поглощение квантов света и преобразование световой энергии в энергию химических связей в световой фазе.</div>
      </details>
      <details class="qa">
        <summary>3. Охарактеризуйте световую и темновую фазы по плану: 1) место; 2) исходные; 3) процессы; 4) продукты. Какие продукты световой используются в темновой?</summary>
        <div class="qa-body">
          <b>Световая:</b> 1) мембраны тилакоидов; 2) H₂O, АДФ, НАДФ⁺, свет; 3) фотолиз воды, синтез АТФ, восстановление НАДФ⁺; 4) O₂, АТФ, НАДФ·Н+Н⁺.<br>
          <b>Темновая:</b> 1) строма; 2) CO₂, АТФ, НАДФ·Н+Н⁺; 3) цикл Кальвина (фиксация CO₂, восстановление, синтез глюкозы); 4) глюкоза, АДФ, НАДФ⁺.<br>
          Из световой в темновую переходят <b>АТФ</b> и <b>НАДФ·Н+Н⁺</b>.
        </div>
      </details>
      <details class="qa">
        <summary>4. Докажите справедливость утверждения: «От фотосинтеза непосредственно или косвенно зависит всё живое на Земле».</summary>
        <div class="qa-body">1) Продуценты создают органику — основу пищевых цепей (травоядные зависят прямо, хищники — косвенно). 2) Кислород — побочный продукт фотосинтеза, необходим аэробам для дыхания. 3) Из O₂ сформировался озоновый слой (защита от УФ). 4) Поглощение CO₂ регулирует климат. 5) Ископаемое топливо (уголь, нефть, сланцы) — энергия древнего фотосинтеза.<span class="adv-only"> (<i>Оговорка повышенного уровня: хемоавтотрофы напрямую не зависят от Солнца.</i>)</span></div>
      </details>
      <details class="qa">
        <summary>5*. Сравните фотосинтез и аэробное дыхание. Укажите черты сходства и различия.</summary>
        <div class="qa-body">См. раздел 9 выше: сходство (многостадийность, ферменты, мембраны двумембранных органелл, ЭТЦ, синтез АТФ через АТФ-синтетазу) и различия по 6 признакам в таблице.</div>
      </details>
      <details class="qa">
        <summary>6*. Человек потребляет ≈ 430 г O₂ в сутки. Дерево поглощает ≈ 30 кг CO₂ в год. Сколько деревьев нужно на год?</summary>
        <div class="qa-body">
          1) Потребность человека за год: <code>0,430 × 365 = 156,95 кг O₂</code>.<br>
          2) По уравнению <code>6CO₂ + 6H₂O → C₆H₁₂O₆ + 6O₂</code>: 1 моль CO₂ (44 г) → 1 моль O₂ (32 г).<br>
          3) Выделяет 1 дерево: <code>30 × 32 / 44 ≈ 21,82 кг O₂/год</code>.<br>
          4) Число деревьев: <code>156,95 / 21,82 ≈ 7,19</code> → округляем вверх: <b>≈ 8 деревьев</b>! (Для високосного года 366 сут: 7,21 → тоже 8.)
        </div>
      </details>
      <details class="qa">
        <summary>7*. Пшеницу выращивали под красным и зелёным светом. Где фотосинтез шёл интенсивнее и почему? (+ опыт с крахмалом)</summary>
        <div class="qa-body">
          Интенсивнее — в группе под <b>красным светом</b>, так как хлорофилл поглощает красные и сине-фиолетовые лучи, а зелёные отражает.<br>
          <b>Опыт с крахмалом:</b> 3–4 сут в темноте → чёрный экран с вырезом, 4–8 ч на свету → кипящая вода (2 мин) → горячий этанол (обесцвечивание) → йодная вода → сине-фиолетовое окрашивание только на <i>освещённых зелёных</i> участках.
        </div>
      </details>
    </article>
  </section>

  <!-- ==================== VIEW 2: ТЕСТЫ ==================== -->
  <section id="view-tests" class="view">
    <div class="level-grid" id="levelGrid"></div>

    <div class="quiz-hud">
      <div class="hud-stats">
        <div class="stat"><b id="stAnswered">0/20</b><span>Отвечено</span></div>
        <div class="stat"><b id="stCorrect" style="color:var(--primary)">0</b><span>Верно</span></div>
        <div class="stat"><b id="stWrong" style="color:var(--red)">0</b><span>Ошибок</span></div>
        <div class="stat"><b id="stPct">—</b><span>Точность</span></div>
        <div class="stat"><b id="stStreak" style="color:var(--amber)">0</b><span>Серия 🔥</span></div>
      </div>
      <div class="hud-controls">
        <button class="btn active-pill" id="modeOneBtn" title="Показывать по одному вопросу">По одному</button>
        <button class="btn" id="modeListBtn" title="Показать все вопросы списком">Списком</button>
        <button class="btn" id="shuffleQBtn">⇄ Перемешать</button>
        <button class="btn btn-danger" id="resetLvlBtn">↺ Сбросить уровень</button>
      </div>
    </div>

    <div class="filter-row">
      <div class="pill-group" id="qFilterGroup">
        <button class="btn active-pill" data-qf="all">Все (20)</button>
        <button class="btn" data-qf="unanswered">Неотвеченные</button>
        <button class="btn" data-qf="wrong">Ошибки</button>
      </div>
      <div id="levelSubtitle" style="font-size:12.8px;color:var(--muted);font-weight:600"></div>
    </div>

    <div id="summaryBanner"></div>
    <div id="qDots" class="q-dots"></div>
    <div id="quizBody"></div>
  </section>

  <!-- ==================== VIEW 3: КАРТОЧКИ ==================== -->
  <section id="view-cards" class="view">
    <div class="hero" style="padding:20px 24px">
      <div class="hero-kicker" id="fcHeroKicker">Интервальная зубрёжка · {len(cards_clean)} карточек</div>
      <h1 style="font-size:clamp(21px,2.8vw,28px)">Карточки с терминами и тем, что стоит зазубрить</h1>
      <p>Нажми на карточку (или <kbd>Пробел</kbd>), чтобы перевернуть. Отмечай «Знаю ✓» или «Ещё учить» — прогресс сохраняется и позволяет повторять только сложные карточки.</p>
    </div>

    <div id="fcProfileCallout"></div>

    <div class="fc-cats" id="fcCats"></div>

    <div class="quiz-hud" style="padding:11px 16px">
      <div class="hud-stats">
        <div class="stat"><b id="fcPos">1 / {len(cards_clean)}</b><span>Карточка</span></div>
        <div class="stat"><b id="fcKnown" style="color:var(--primary)">0</b><span>Знаю ✓</span></div>
        <div class="stat"><b id="fcRepeat" style="color:var(--amber)">0</b><span>На повторение</span></div>
      </div>
      <div class="hud-controls">
        <button class="btn" id="fcHideKnownBtn">Скрыть изученные</button>
        <button class="btn" id="fcShuffleBtn">⇄ Перемешать</button>
        <button class="btn btn-danger" id="fcResetBtn">↺ Сбросить</button>
      </div>
    </div>

    <div class="fc-stage" id="fcStage">
      <div class="fc-card" id="fcCard" tabindex="0" role="button" aria-label="Перевернуть карточку">
        <div class="fc-face fc-front">
          <div class="fc-top">
            <span id="fcCatBadge">Термины</span>
            <span id="fcLvlBadge" class="badge badge-base">Базовый</span>
          </div>
          <div class="fc-body">
            <div id="fcFrontText"></div>
            <div id="fcHintWrap" style="margin-top:12px">
              <button class="btn" id="fcHintBtn" type="button" style="font-size:12px;padding:4px 10px">💡 Подсказка</button>
              <div id="fcHintText" class="fc-hint-text" style="display:none"></div>
            </div>
          </div>
          <div class="fc-foot-prompt">Нажми или <kbd>Пробел</kbd>, чтобы увидеть ответ</div>
        </div>
        <div class="fc-face fc-back">
          <div class="fc-top">
            <span id="fcStatusTag" style="color:var(--primary-ink)">Ответ</span>
            <span id="fcBackCat"></span>
          </div>
          <div class="fc-body" id="fcBackText"></div>
          <div class="fc-note" id="fcNoteText"></div>
        </div>
      </div>
    </div>

    <div class="fc-controls">
      <button class="btn" id="fcPrevBtn">← Назад</button>
      <div class="fc-rate-group">
        <button class="btn btn-learn" id="fcLearnBtn">↻ Ещё учить <kbd>1</kbd></button>
        <button class="btn btn-know" id="fcKnowBtn">Знаю ✓ <kbd>2</kbd></button>
      </div>
      <button class="btn" id="fcNextBtn">Вперёд →</button>
    </div>
    <div class="kbd-tip">Клавиши: <kbd>←</kbd> <kbd>→</kbd> листать · <kbd>Пробел</kbd> перевернуть · <kbd>1</kbd> ещё учить · <kbd>2</kbd> знаю</div>

    <!-- Compact Cheatsheet -->
    <div class="cheatsheet">
      <h3>⚡ Шпаргалка «Зазубрить за 5 минут»</h3>
      <div class="num-grid">
        <div class="num-tile"><b>6 / 12 / 18</b><span>CO₂ / НАДФ·Н / АТФ на 1 глюкозу</span></div>
        <div class="num-tile"><b>12 H₂O → 6 O₂</b><span>фотолиз на 1 глюкозу (24e⁻, 24H⁺)</span></div>
        <div class="num-tile"><b>6 оборотов</b><span>цикл Кальвина (5 реген. + 1 глюк.)</span></div>
        <div class="num-tile adv-only"><b>P₆₈₀ / P₇₀₀</b><span>ФС II (680 нм) / ФС I (700 нм)</span></div>
        <div class="num-tile adv-only"><b>Mg²⁺ vs Fe²⁺</b><span>хлорофилл vs гем (порфирин)</span></div>
        <div class="num-tile adv-only"><b>Mn и Ca</b><span>ионы фотолиза воды в ФС II</span></div>
        <div class="num-tile adv-only"><b>&gt; 50%</b><span>РДФ-карбоксилаза среди белков хл.</span></div>
        <div class="num-tile adv-only"><b>C₂₀H₃₉OH</b><span>фитол + CH₃OH в хлорофилле</span></div>
        <div class="num-tile adv-only"><b>до 200 м</b><span>глубина красных водорослей</span></div>
        <div class="num-tile"><b>&gt; 3 млрд лет</b><span>возраст фотосинтеза</span></div>
        <div class="num-tile"><b>≈ 8 деревьев</b><span>задача №6* (430 г O₂ / 30 кг CO₂)</span></div>
        <div class="num-tile adv-only"><b>1961 г.</b><span>Ноб. пр. М. Кальвина</span></div>
      </div>
      <div class="tbl-wrap">
        <table>
          <thead><tr><th>Ключевая формула / правило</th><th>Что важно НЕ перепутать</th></tr></thead>
          <tbody>
            <tr><td><code>6CO₂ + 12H₂O → C₆H₁₂O₆ + 6O₂ + 6H₂O</code></td><td>Весь O₂ идёт из <b>воды</b>, кислород глюкозы и правой H₂O — из <b>CO₂</b>.</td></tr>
            <tr><td><code>2H₂O → O₂ + 4e⁻ + 4H⁺</code></td><td>Идёт в <b>ФС II</b> (не в ФС I!).<span class="adv-only"> Требует Mn и Ca.</span></td></tr>
            <tr><td><code>НАДФ⁺ + 2e⁻ + 2H⁺ → НАДФ·Н + Н⁺</code></td><td>НАД<b>Ф</b> — <b>Ф</b>отосинтез; НА<b>Д</b>, ФА<b>Д</b> — <b>Д</b>ыхание.</td></tr>
            <tr class="adv-only"><td><code>Краус: бензин | спирт</code></td><td>Верх = хлорофиллы + каротины. Низ = ксантофиллы. (+NaOH → хлорофилл вниз!)</td></tr>
            <tr class="adv-only"><td><code>HCl + хлорофилл → феофитин</code></td><td>Бурый цвет (Mg²⁺ → 2H⁺). При нагреве с Cu/Zn — зелёный (токсично!).</td></tr>
            <tr class="adv-only"><td><code>C₃ | C₄ | CAM</code></td><td>C₃ = 1 клетка (РДФ→ФГК). C₄ = пространство (ФЕП→ЩУК, мезофилл/обкладка). CAM = время (ночь/день).</td></tr>
            <tr class="adv-only"><td><code>Пристли → Ингенхауз → Виноградский</code></td><td>1771: открытие фотосинтеза. 1796: только на свету. 1887: хемосинтез.</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>
</main>

<script>
const TESTS_DATA = {tests_json};
const CARDS_DATA = {cards_json};
const CATS_DATA = {cats_json};
const LETTERS = ['А', 'Б', 'В', 'Г'];
const LEVEL_KEYS = ['easy', 'proficient', 'advanced', 'expert'];
const BASE_LEVEL_KEYS = ['easy', 'proficient'];

const STORE_KEY = 'bio11_p22_state_v1';
let state = {{
  dark: false,
  profile: true,      // true = базовый + профильный (profil.adu.by), false = только базовый
  view: 'notes',
  level: 'easy',
  qMode: 'one',       // 'one' | 'list'
  qFilter: 'all',     // 'all' | 'unanswered' | 'wrong'
  qOrder: {{}},       // level -> [id...]
  qCursor: {{}},      // level -> index in filtered list
  answers: {{}},      // level -> {{ qId: chosenIndex }}
  streak: 0,
  fcCat: 'all',
  fcHideKnown: false,
  fcOrder: CARDS_DATA.map(c => c.id),
  fcIdx: 0,
  fcRating: {{}},     // cardId -> 'know' | 'learn'
}};

function loadState() {{
  try {{
    const raw = localStorage.getItem(STORE_KEY);
    if (!raw) return;
    const saved = JSON.parse(raw);
    if (saved && typeof saved === 'object') {{
      state = Object.assign(state, saved);
    }}
  }} catch (e) {{}}
}}
function saveState() {{
  try {{ localStorage.setItem(STORE_KEY, JSON.stringify(state)); }} catch (e) {{}}
}}

function ensureOrders() {{
  LEVEL_KEYS.forEach(k => {{
    if (!state.qOrder[k] || state.qOrder[k].length !== TESTS_DATA[k].questions.length) {{
      state.qOrder[k] = TESTS_DATA[k].questions.map(q => q.id);
    }}
    if (!state.answers[k]) state.answers[k] = {{}};
    if (typeof state.qCursor[k] !== 'number') state.qCursor[k] = 0;
  }});
  if (!state.fcOrder || state.fcOrder.length !== CARDS_DATA.length) {{
    state.fcOrder = CARDS_DATA.map(c => c.id);
  }}
}}

function shuffleArr(arr) {{
  const a = arr.slice();
  for (let i = a.length - 1; i > 0; i--) {{
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }}
  return a;
}}

function esc(s) {{
  return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
}}

/* ---------- GLOBAL NAV & THEME ---------- */
function applyTheme() {{
  document.documentElement.classList.toggle('dark', !!state.dark);
  document.getElementById('themeBtn').textContent = state.dark ? '☀️' : '🌙';
}}

function getActiveLevelKeys() {{
  return state.profile ? LEVEL_KEYS : BASE_LEVEL_KEYS;
}}

function getActiveCards() {{
  return state.profile ? CARDS_DATA : CARDS_DATA.filter(c => c.lvl === 'base');
}}

function updateGlobalProgress() {{
  const lvlKeys = getActiveLevelKeys();
  const totalQ = lvlKeys.length * 20;
  let totalAnswered = 0;
  lvlKeys.forEach(k => {{ totalAnswered += Object.keys(state.answers[k] || {{}}).length; }});

  const activeCards = getActiveCards();
  const knownCards = activeCards.filter(c => state.fcRating[c.id] === 'know').length;

  document.getElementById('globalProgress').textContent = `✓ ${{totalAnswered}}/${{totalQ}} · ★ ${{knownCards}}/${{activeCards.length}}`;
  const nt = document.getElementById('navTestsPill');
  if (nt) nt.textContent = String(totalQ);
  const nc = document.getElementById('navCardsPill');
  if (nc) nc.textContent = String(activeCards.length);
  const fhk = document.getElementById('fcHeroKicker');
  if (fhk) fhk.textContent = state.profile
    ? `Интервальная зубрёжка · ${{activeCards.length}} карточек (база + профиль)`
    : `Интервальная зубрёжка · ${{activeCards.length}} базовых карточек`;
}}

function applyProfileMode() {{
  const on = state.profile !== false;
  state.profile = on;
  document.body.classList.toggle('base-only', !on);
  document.body.classList.toggle('profile-on', on);

  const cb = document.getElementById('profileToggle');
  if (cb) cb.checked = on;
  const lbl = document.getElementById('profileToggleLabel');
  if (lbl) lbl.classList.toggle('on', on);

  const allBtn = document.getElementById('lvlAllBtn');
  const baseBtn = document.getElementById('lvlBaseBtn');
  if (allBtn && baseBtn) {{
    allBtn.classList.toggle('active', on);
    baseBtn.classList.toggle('active', !on);
  }}

  const chip = document.getElementById('heroModeChip');
  if (chip) {{
    chip.textContent = on ? 'Профиль вкл.' : 'Только база';
    chip.className = 'mode-chip ' + (on ? 'is-prof' : 'is-base');
  }}

  if (!on && !BASE_LEVEL_KEYS.includes(state.level)) {{
    state.level = 'proficient';
    state.qFilter = 'all';
  }}

  updateGlobalProgress();
}}

function setProfileMode(enabled) {{
  state.profile = !!enabled;
  state.fcIdx = 0;
  document.getElementById('fcCard').classList.remove('flipped');
  saveState();
  applyProfileMode();
  if (state.view === 'tests') renderTests();
  if (state.view === 'cards') renderCards();
}}

function switchView(v) {{
  state.view = v;
  saveState();
  document.querySelectorAll('.nav-tab').forEach(btn => {{
    const active = btn.dataset.view === v;
    btn.classList.toggle('active', active);
    btn.setAttribute('aria-selected', active ? 'true' : 'false');
  }});
  document.querySelectorAll('.view').forEach(sec => sec.classList.toggle('active', sec.id === 'view-' + v));
  if (v === 'tests') renderTests();
  if (v === 'cards') renderCards();
  window.scrollTo({{ top: 0, behavior: 'smooth' }});
}}

document.querySelectorAll('.nav-tab').forEach(btn => {{
  btn.addEventListener('click', () => switchView(btn.dataset.view));
}});
document.getElementById('themeBtn').addEventListener('click', () => {{
  state.dark = !state.dark;
  applyTheme();
  saveState();
}});

/* Global profile textbook toggle (synced with Notes segmented bar) */
document.getElementById('profileToggle').addEventListener('change', (e) => {{
  setProfileMode(e.target.checked);
}});
document.getElementById('lvlAllBtn').addEventListener('click', () => setProfileMode(true));
document.getElementById('lvlBaseBtn').addEventListener('click', () => setProfileMode(false));

/* ---------- TESTS ---------- */
function getQById(lvlKey, qId) {{
  return TESTS_DATA[lvlKey].questions.find(q => q.id === qId);
}}

function getFilteredQuestions(lvlKey) {{
  const ans = state.answers[lvlKey] || {{}};
  const list = state.qOrder[lvlKey].map(id => getQById(lvlKey, id));
  if (state.qFilter === 'unanswered') return list.filter(q => ans[q.id] === undefined);
  if (state.qFilter === 'wrong') return list.filter(q => ans[q.id] !== undefined && ans[q.id] !== q.answer);
  return list;
}}

function renderLevelGrid() {{
  const grid = document.getElementById('levelGrid');
  const activeKeys = getActiveLevelKeys();
  let html = activeKeys.map(k => {{
    const lvl = TESTS_DATA[k];
    const ans = state.answers[k] || {{}};
    const done = Object.keys(ans).length;
    const ok = lvl.questions.filter(q => ans[q.id] === q.answer).length;
    const pct = Math.round((done / lvl.questions.length) * 100);
    return `
      <button class="lvl-card ${{state.level === k ? 'active' : ''}}" style="--lvl-color:${{lvl.color}}" data-lvl="${{k}}">
        <div class="lvl-top">
          <span class="lvl-name">${{esc(lvl.title)}}</span>
          <span class="lvl-count">${{done}}/20 ${{done ? `· ${{ok}}✓` : ''}}</span>
        </div>
        <div class="lvl-sub">${{esc(lvl.subtitle)}}</div>
        <div class="mini-bar"><span style="width:${{pct}}%"></span></div>
      </button>
    `;
  }}).join('');
  if (!state.profile) {{
    html += `
      <button class="lvl-lock-card" id="unlockProfileTestsBtn" type="button">
        <div style="font-size:14.5px;font-weight:800">+40 вопросов · Advanced и Expert</div>
        <div style="font-size:12.3px;opacity:.9">Включи «Профильный учебник», чтобы открыть задания повышенного уровня (profil.adu.by), C₄/CAM и задачи ЦТ/ЦЭ.</div>
      </button>
    `;
  }}
  grid.innerHTML = html;
  grid.querySelectorAll('.lvl-card').forEach(btn => {{
    btn.addEventListener('click', () => {{
      state.level = btn.dataset.lvl;
      state.qFilter = 'all';
      saveState();
      renderTests();
    }});
  }});
  const unlockBtn = document.getElementById('unlockProfileTestsBtn');
  if (unlockBtn) unlockBtn.addEventListener('click', () => setProfileMode(true));
}}

function renderQuestionCardHtml(q, displayNum, total, lvlKey, showNav) {{
  const ans = state.answers[lvlKey] || {{}};
  const chosen = ans[q.id];
  const isAnswered = chosen !== undefined;
  const isRight = isAnswered && chosen === q.answer;
  const optsHtml = q.options.map((opt, i) => {{
    let cls = 'opt-btn';
    if (isAnswered) {{
      if (i === q.answer) cls += ' correct';
      else if (i === chosen) cls += ' wrong';
    }}
    return `<button class="${{cls}}" data-qid="${{q.id}}" data-oi="${{i}}" ${{isAnswered ? 'disabled' : ''}}>
      <span class="opt-letter">${{LETTERS[i]}}</span>
      <span>${{esc(opt)}}</span>
    </button>`;
  }}).join('');

  const expHtml = isAnswered ? `
    <div class="exp-box ${{isRight ? 'ok' : 'bad'}}">
      <div class="exp-head">${{isRight ? '✓ Верно!' : '✕ Неверно. Правильный ответ: ' + LETTERS[q.answer]}}</div>
      <div>${{esc(q.exp)}}</div>
    </div>
  ` : '';

  const navHtml = showNav ? `
    <div class="q-nav-row">
      <button class="btn" id="qPrevBtn" ${{displayNum <= 1 ? 'disabled' : ''}}>← Предыдущий</button>
      <span style="font-size:12.5px;color:var(--muted);font-weight:700">${{displayNum}} из ${{total}}</span>
      <button class="btn btn-primary" id="qNextBtn" ${{displayNum >= total ? 'disabled' : ''}}>Следующий →</button>
    </div>
  ` : '';

  return `
    <div class="q-card">
      <div class="q-meta">
        <span class="q-num-badge">Вопрос ${{displayNum}} из ${{total}}</span>
        <span class="badge badge-teal">${{esc(q.topic)}}</span>
      </div>
      <div class="q-text">${{esc(q.q)}}</div>
      <div class="opt-list">${{optsHtml}}</div>
      ${{expHtml}}
      ${{navHtml}}
    </div>
  `;
}}

function bindOptionHandlers(container, lvlKey) {{
  container.querySelectorAll('.opt-btn:not(:disabled)').forEach(btn => {{
    btn.addEventListener('click', () => {{
      const qid = btn.dataset.qid;
      const oi = Number(btn.dataset.oi);
      const q = getQById(lvlKey, qid);
      if (!q || state.answers[lvlKey][qid] !== undefined) return;
      state.answers[lvlKey][qid] = oi;
      if (oi === q.answer) state.streak += 1;
      else state.streak = 0;
      saveState();
      renderTests();
    }});
  }});
}}

function renderTests() {{
  ensureOrders();
  renderLevelGrid();
  const lvlKey = state.level;
  const lvl = TESTS_DATA[lvlKey];
  const ans = state.answers[lvlKey] || {{}};
  const done = Object.keys(ans).length;
  const correct = lvl.questions.filter(q => ans[q.id] === q.answer).length;
  const wrong = done - correct;
  const pct = done ? Math.round((correct / done) * 100) : null;

  document.getElementById('stAnswered').textContent = `${{done}}/20`;
  document.getElementById('stCorrect').textContent = correct;
  document.getElementById('stWrong').textContent = wrong;
  document.getElementById('stPct').textContent = pct === null ? '—' : pct + '%';
  document.getElementById('stStreak').textContent = state.streak;
  document.getElementById('levelSubtitle').textContent = `${{lvl.title}}: ${{lvl.subtitle}}`;

  document.getElementById('modeOneBtn').classList.toggle('active-pill', state.qMode === 'one');
  document.getElementById('modeListBtn').classList.toggle('active-pill', state.qMode === 'list');

  document.querySelectorAll('#qFilterGroup .btn').forEach(b => {{
    b.classList.toggle('active-pill', b.dataset.qf === state.qFilter);
    if (b.dataset.qf === 'all') b.textContent = 'Все (20)';
    if (b.dataset.qf === 'unanswered') b.textContent = `Неотвеченные (${{20 - done}})`;
    if (b.dataset.qf === 'wrong') b.textContent = `Ошибки (${{wrong}})`;
  }});

  // Summary banner if completed all 20
  const summaryEl = document.getElementById('summaryBanner');
  if (done === 20) {{
    let grade = '';
    if (pct >= 90) grade = 'Отлично! Уровень уверенно освоен 🎉';
    else if (pct >= 75) grade = 'Хороший результат! Разбери пару ошибок — и будет идеально.';
    else if (pct >= 55) grade = 'Неплохое начало. Повтори карточки и пройди ошибки заново.';
    else grade = 'Стоит перечитать конспект и прокрутить карточки, затем повторить тест.';
    const activeKeys = getActiveLevelKeys();
    const nextIdx = activeKeys.indexOf(lvlKey) + 1;
    const nextBtn = nextIdx < activeKeys.length
      ? `<button class="btn btn-primary" id="goNextLvlBtn">Перейти к ${{TESTS_DATA[activeKeys[nextIdx]].title}} →</button>`
      : (!state.profile ? `<button class="btn btn-primary" id="enableProfFromSumBtn">Включить профильный учебник (+40) →</button>` : '');
    const retryWrongBtn = wrong > 0
      ? `<button class="btn" id="retryWrongBtn">↺ Перерешать ошибки (${{wrong}})</button>`
      : '';
    summaryEl.innerHTML = `
      <div class="summary-card">
        <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:14px">
          <div>
            <h3>Итог уровня ${{esc(lvl.title)}}</h3>
            <div style="color:var(--muted);font-size:14px">${{grade}}</div>
          </div>
          <div class="summary-score">${{correct}} / 20 <span style="font-size:20px;opacity:.75">(${{pct}}%)</span></div>
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:14px">
          ${{retryWrongBtn}}
          ${{nextBtn}}
          <button class="btn" id="sumResetBtn">↺ Пройти уровень заново</button>
        </div>
      </div>
    `;
    const rw = document.getElementById('retryWrongBtn');
    if (rw) rw.addEventListener('click', () => {{
      lvl.questions.forEach(q => {{ if (ans[q.id] !== q.answer) delete state.answers[lvlKey][q.id]; }});
      state.qFilter = 'all'; state.qCursor[lvlKey] = 0; saveState(); renderTests();
    }});
    const gn = document.getElementById('goNextLvlBtn');
    if (gn) gn.addEventListener('click', () => {{
      state.level = activeKeys[nextIdx]; state.qFilter = 'all'; saveState(); renderTests();
    }});
    const ep = document.getElementById('enableProfFromSumBtn');
    if (ep) ep.addEventListener('click', () => {{
      setProfileMode(true);
      state.level = 'advanced';
      state.qFilter = 'all';
      saveState();
      renderTests();
    }});
    document.getElementById('sumResetBtn').addEventListener('click', resetCurrentLevel);
  }} else {{
    summaryEl.innerHTML = '';
  }}

  const filtered = getFilteredQuestions(lvlKey);
  const dotsEl = document.getElementById('qDots');
  const bodyEl = document.getElementById('quizBody');

  if (filtered.length === 0) {{
    dotsEl.innerHTML = '';
    bodyEl.innerHTML = `<div class="q-card" style="text-align:center;color:var(--muted);padding:36px">
      В этом фильтре нет вопросов. <button class="btn" id="showAllFilterBtn" style="margin-left:8px">Показать все</button>
    </div>`;
    document.getElementById('showAllFilterBtn').addEventListener('click', () => {{
      state.qFilter = 'all'; saveState(); renderTests();
    }});
    updateGlobalProgress();
    return;
  }}

  if (state.qCursor[lvlKey] >= filtered.length) state.qCursor[lvlKey] = 0;
  if (state.qCursor[lvlKey] < 0) state.qCursor[lvlKey] = 0;

  if (state.qMode === 'one') {{
    const cur = state.qCursor[lvlKey];
    dotsEl.innerHTML = filtered.map((q, i) => {{
      let cls = 'q-dot';
      if (i === cur) cls += ' current';
      if (ans[q.id] !== undefined) cls += (ans[q.id] === q.answer ? ' ok' : ' bad');
      return `<button class="${{cls}}" data-ci="${{i}}">${{i + 1}}</button>`;
    }}).join('');
    dotsEl.querySelectorAll('.q-dot').forEach(d => {{
      d.addEventListener('click', () => {{
        state.qCursor[lvlKey] = Number(d.dataset.ci);
        saveState(); renderTests();
      }});
    }});
    bodyEl.innerHTML = renderQuestionCardHtml(filtered[cur], cur + 1, filtered.length, lvlKey, true);
    const prevBtn = document.getElementById('qPrevBtn');
    const nextBtn = document.getElementById('qNextBtn');
    if (prevBtn) prevBtn.addEventListener('click', () => {{ state.qCursor[lvlKey]--; saveState(); renderTests(); }});
    if (nextBtn) nextBtn.addEventListener('click', () => {{ state.qCursor[lvlKey]++; saveState(); renderTests(); }});
  }} else {{
    dotsEl.innerHTML = '';
    bodyEl.innerHTML = filtered.map((q, i) => renderQuestionCardHtml(q, i + 1, filtered.length, lvlKey, false)).join('');
  }}

  bindOptionHandlers(bodyEl, lvlKey);
  updateGlobalProgress();
}}

function resetCurrentLevel() {{
  state.answers[state.level] = {{}};
  state.qCursor[state.level] = 0;
  state.qFilter = 'all';
  state.streak = 0;
  saveState();
  renderTests();
}}

document.getElementById('modeOneBtn').addEventListener('click', () => {{ state.qMode = 'one'; saveState(); renderTests(); }});
document.getElementById('modeListBtn').addEventListener('click', () => {{ state.qMode = 'list'; saveState(); renderTests(); }});
document.getElementById('shuffleQBtn').addEventListener('click', () => {{
  state.qOrder[state.level] = shuffleArr(state.qOrder[state.level]);
  state.qCursor[state.level] = 0;
  saveState(); renderTests();
}});
document.getElementById('resetLvlBtn').addEventListener('click', resetCurrentLevel);
document.querySelectorAll('#qFilterGroup .btn').forEach(b => {{
  b.addEventListener('click', () => {{
    state.qFilter = b.dataset.qf;
    state.qCursor[state.level] = 0;
    saveState(); renderTests();
  }});
}});

/* ---------- FLASHCARDS ---------- */
function getCardById(id) {{ return CARDS_DATA.find(c => c.id === id); }}

function getFilteredCards() {{
  const allowedIds = new Set(getActiveCards().map(c => c.id));
  return state.fcOrder
    .filter(id => allowedIds.has(id))
    .map(id => getCardById(id))
    .filter(c => state.fcCat === 'all' || c.cat === state.fcCat)
    .filter(c => !state.fcHideKnown || state.fcRating[c.id] !== 'know');
}}

function renderCards() {{
  ensureOrders();
  const catMap = {{}};
  CATS_DATA.forEach(c => catMap[c.id] = c.label);
  const activeCards = getActiveCards();
  const profOnlyCount = CARDS_DATA.length - activeCards.length;

  const calloutEl = document.getElementById('fcProfileCallout');
  if (calloutEl) {{
    if (!state.profile) {{
      calloutEl.innerHTML = `<div class="profile-callout">
        <span>Показаны только <b>базовые карточки (${{activeCards.length}} из ${{CARDS_DATA.length}})</b>. Ещё <b>${{profOnlyCount}}</b> — в профильном учебнике.</span>
        <button class="btn" id="fcEnableProfileBtn" type="button" style="border-color:var(--plum);color:var(--plum-ink)">Включить профильный учебник</button>
      </div>`;
      document.getElementById('fcEnableProfileBtn').addEventListener('click', () => setProfileMode(true));
    }} else {{
      calloutEl.innerHTML = '';
    }}
  }}

  const visibleCats = CATS_DATA.filter(cat => cat.id === 'all' || activeCards.some(c => c.cat === cat.id));
  if (!visibleCats.some(c => c.id === state.fcCat)) {{
    state.fcCat = 'all';
    state.fcIdx = 0;
  }}

  const catsEl = document.getElementById('fcCats');
  catsEl.innerHTML = visibleCats.map(cat => {{
    const cnt = cat.id === 'all'
      ? activeCards.length
      : activeCards.filter(c => c.cat === cat.id).length;
    return `<button class="cat-pill ${{state.fcCat === cat.id ? 'active' : ''}}" data-cat="${{cat.id}}">${{esc(cat.label)}} (${{cnt}})</button>`;
  }}).join('');
  catsEl.querySelectorAll('.cat-pill').forEach(p => {{
    p.addEventListener('click', () => {{
      state.fcCat = p.dataset.cat;
      state.fcIdx = 0;
      document.getElementById('fcCard').classList.remove('flipped');
      saveState(); renderCards();
    }});
  }});

  const knownAll = activeCards.filter(c => state.fcRating[c.id] === 'know').length;
  const learnAll = activeCards.filter(c => state.fcRating[c.id] === 'learn').length;
  document.getElementById('fcKnown').textContent = knownAll;
  document.getElementById('fcRepeat').textContent = learnAll;
  document.getElementById('fcHideKnownBtn').classList.toggle('active-pill', state.fcHideKnown);

  const list = getFilteredCards();
  const cardEl = document.getElementById('fcCard');
  const stageEl = document.getElementById('fcStage');

  if (list.length === 0) {{
    document.getElementById('fcPos').textContent = '0 / 0';
    cardEl.style.display = 'none';
    let empty = document.getElementById('fcEmpty');
    if (!empty) {{
      empty = document.createElement('div');
      empty.id = 'fcEmpty';
      empty.className = 'q-card';
      empty.style.cssText = 'text-align:center;padding:40px 24px';
      stageEl.appendChild(empty);
    }}
    empty.innerHTML = `<div style="font-size:20px;font-weight:800;margin-bottom:8px">🎉 Все карточки в этой категории изучены!</div>
      <button class="btn btn-primary" id="fcShowAllBtn">Показать все карточки</button>`;
    empty.style.display = 'block';
    document.getElementById('fcShowAllBtn').addEventListener('click', () => {{
      state.fcHideKnown = false; state.fcIdx = 0; saveState(); renderCards();
    }});
    updateGlobalProgress();
    return;
  }}
  const emptyEl = document.getElementById('fcEmpty');
  if (emptyEl) emptyEl.style.display = 'none';
  cardEl.style.display = 'block';

  if (state.fcIdx >= list.length) state.fcIdx = 0;
  if (state.fcIdx < 0) state.fcIdx = list.length - 1;
  const card = list[state.fcIdx];

  document.getElementById('fcPos').textContent = `${{state.fcIdx + 1}} / ${{list.length}}`;
  document.getElementById('fcCatBadge').textContent = catMap[card.cat] || card.cat;
  document.getElementById('fcBackCat').textContent = catMap[card.cat] || card.cat;
  const lvlBadge = document.getElementById('fcLvlBadge');
  lvlBadge.textContent = card.lvl === 'base' ? 'Базовый' : 'Повышенный';
  lvlBadge.className = 'badge ' + (card.lvl === 'base' ? 'badge-base' : 'badge-adv');

  document.getElementById('fcFrontText').textContent = card.front;
  const hintText = document.getElementById('fcHintText');
  hintText.textContent = card.hint || '';
  hintText.style.display = 'none';
  document.getElementById('fcHintBtn').style.display = card.hint ? 'inline-flex' : 'none';

  document.getElementById('fcBackText').textContent = card.back;
  document.getElementById('fcNoteText').textContent = card.note ? '💡 ' + card.note : '';

  const rating = state.fcRating[card.id];
  const stTag = document.getElementById('fcStatusTag');
  if (rating === 'know') {{ stTag.textContent = '✓ Отмечено: Знаю'; stTag.style.color = 'var(--primary)'; }}
  else if (rating === 'learn') {{ stTag.textContent = '↻ Отмечено: Ещё учить'; stTag.style.color = 'var(--amber)'; }}
  else {{ stTag.textContent = 'Ответ'; stTag.style.color = 'var(--primary-ink)'; }}

  updateGlobalProgress();
}}

function flipCard() {{
  document.getElementById('fcCard').classList.toggle('flipped');
}}

function moveCard(delta) {{
  const list = getFilteredCards();
  if (!list.length) return;
  state.fcIdx = (state.fcIdx + delta + list.length) % list.length;
  document.getElementById('fcCard').classList.remove('flipped');
  saveState(); renderCards();
}}

function rateCard(kind) {{
  const list = getFilteredCards();
  if (!list.length) return;
  const card = list[state.fcIdx];
  state.fcRating[card.id] = kind;
  const hiding = state.fcHideKnown && kind === 'know';
  document.getElementById('fcCard').classList.remove('flipped');
  if (!hiding) state.fcIdx = (state.fcIdx + 1) % list.length;
  saveState(); renderCards();
}}

document.getElementById('fcCard').addEventListener('click', (e) => {{
  if (e.target.closest('#fcHintBtn')) return;
  flipCard();
}});
document.getElementById('fcHintBtn').addEventListener('click', (e) => {{
  e.stopPropagation();
  const h = document.getElementById('fcHintText');
  h.style.display = h.style.display === 'none' ? 'inline-block' : 'none';
}});
document.getElementById('fcPrevBtn').addEventListener('click', () => moveCard(-1));
document.getElementById('fcNextBtn').addEventListener('click', () => moveCard(1));
document.getElementById('fcLearnBtn').addEventListener('click', () => rateCard('learn'));
document.getElementById('fcKnowBtn').addEventListener('click', () => rateCard('know'));
document.getElementById('fcHideKnownBtn').addEventListener('click', () => {{
  state.fcHideKnown = !state.fcHideKnown; state.fcIdx = 0; saveState(); renderCards();
}});
document.getElementById('fcShuffleBtn').addEventListener('click', () => {{
  state.fcOrder = shuffleArr(state.fcOrder); state.fcIdx = 0;
  document.getElementById('fcCard').classList.remove('flipped');
  saveState(); renderCards();
}});
document.getElementById('fcResetBtn').addEventListener('click', () => {{
  state.fcRating = {{}}; state.fcHideKnown = false; state.fcIdx = 0;
  state.fcOrder = CARDS_DATA.map(c => c.id);
  document.getElementById('fcCard').classList.remove('flipped');
  saveState(); renderCards();
}});

/* Keyboard shortcuts for flashcards & single-question quiz */
document.addEventListener('keydown', (e) => {{
  if (e.target && ['INPUT','TEXTAREA'].includes(e.target.tagName)) return;
  if (state.view === 'cards') {{
    if (e.code === 'Space') {{ e.preventDefault(); flipCard(); }}
    else if (e.key === 'ArrowRight') {{ e.preventDefault(); moveCard(1); }}
    else if (e.key === 'ArrowLeft') {{ e.preventDefault(); moveCard(-1); }}
    else if (e.key === '1') {{ rateCard('learn'); }}
    else if (e.key === '2') {{ rateCard('know'); }}
  }} else if (state.view === 'tests' && state.qMode === 'one') {{
    const filtered = getFilteredQuestions(state.level);
    if (!filtered.length) return;
    if (e.key === 'ArrowRight' && state.qCursor[state.level] < filtered.length - 1) {{
      state.qCursor[state.level]++; saveState(); renderTests();
    }} else if (e.key === 'ArrowLeft' && state.qCursor[state.level] > 0) {{
      state.qCursor[state.level]--; saveState(); renderTests();
    }}
  }}
}});

/* Init */
loadState();
ensureOrders();
applyTheme();
applyProfileMode();
switchView(state.view || 'notes');
updateGlobalProgress();
</script>
</body>
</html>
"""
    out_path = Path(__file__).resolve().parent / "index.html"
    out_path.write_text(html, encoding="utf-8")
    print(f"Built {out_path} ({out_path.stat().st_size:,} bytes)")
    for k, v in tests_clean.items():
        cnts = [sum(1 for q in v["questions"] if q["answer"] == i) for i in range(4)]
        print(f"  Test '{k}': {len(v['questions'])} Qs, answer dist {cnts}")
    print(f"  Cards: {len(cards_clean)} across {len(CATEGORIES)-1} categories")


if __name__ == "__main__":
    build()
