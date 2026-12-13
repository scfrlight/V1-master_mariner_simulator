"""50 PI Learning Indicator (Cognitive) seed questions (Numerical, Verbal, Abstract SVG) + 3 STAR stories."""


def _svg_wrap(inner: str, w: int = 360, h: int = 110) -> str:
    return (
        f'<svg viewBox="0 0 {w} {h}" class="w-full max-w-md h-auto mx-auto" '
        f'xmlns="http://www.w3.org/2000/svg">{inner}</svg>'
    )


def _seq_boxes(boxes: list[str]) -> str:
    """Render 4 sequence boxes + 1 '?' box horizontally."""
    parts = []
    for idx in range(5):
        x = 12 + idx * 70
        stroke = "#38bdf8" if idx == 4 else "#475569"
        dash = ' stroke-dasharray="4 3"' if idx == 4 else ""
        parts.append(
            f'<rect x="{x}" y="15" width="58" height="78" rx="8" fill="#0f172a" '
            f'stroke="{stroke}" stroke-width="1.8"{dash}/>'
        )
        if idx < 4:
            parts.append(f'<g transform="translate({x},{15})">{boxes[idx]}</g>')
        else:
            parts.append(
                f'<text x="{x + 29}" y="62" text-anchor="middle" fill="#38bdf8" '
                f'font-size="24" font-weight="bold">?</text>'
            )
    return _svg_wrap("".join(parts), 366, 108)


PI_SEED_QUESTIONS = [
    # =========================================================================
    # NUMERICAL (18 questions) — Percentages, Ratios, Word Problems, Number Series
    # =========================================================================
    {
        "q_type": "numerical",
        "question_text": "Find the next number in the series: 3, 7, 15, 31, 63, ?",
        "visual_svg": None,
        "options": ["95", "115", "127", "129"],
        "correct_index": 2,
        "explanation": "Each term is (previous × 2) + 1: 63 × 2 + 1 = 127."
    },
    {
        "q_type": "numerical",
        "question_text": "A vessel burns 48 MT/day at 18 knots. After a 25% speed-optimization reduction in fuel burn, how many MT does it consume in 5 days?",
        "visual_svg": None,
        "options": ["160 MT", "180 MT", "190 MT", "200 MT"],
        "correct_index": 1,
        "explanation": "75% of 48 = 36 MT/day. Over 5 days: 36 × 5 = 180 MT."
    },
    {
        "q_type": "numerical",
        "question_text": "Which fraction has the LOWEST value?",
        "visual_svg": None,
        "options": ["3/7", "4/9", "5/12", "7/15"],
        "correct_index": 2,
        "explanation": "3/7≈0.428, 4/9≈0.444, 5/12≈0.417 (lowest), 7/15≈0.467."
    },
    {
        "q_type": "numerical",
        "question_text": "Find the next number: 144, 121, 100, 81, 64, ?",
        "visual_svg": None,
        "options": ["48", "49", "50", "52"],
        "correct_index": 1,
        "explanation": "Descending perfect squares: 12², 11², 10², 9², 8², so 7² = 49."
    },
    {
        "q_type": "numerical",
        "question_text": "A port turnaround budget of $84,000 is split between Pilotage, Towage, and Berth dues in the ratio 2 : 5 : 7. How much is Towage?",
        "visual_svg": None,
        "options": ["$24,000", "$28,000", "$30,000", "$35,000"],
        "correct_index": 2,
        "explanation": "Total parts = 2 + 5 + 7 = 14. 1 part = 84,000 / 14 = $6,000. Towage (5 parts) = $30,000."
    },
    {
        "q_type": "numerical",
        "question_text": "If 12 gantry cranes discharge 1,440 containers in 6 hours, how many containers can 8 cranes discharge in 5 hours at the same rate?",
        "visual_svg": None,
        "options": ["720", "800", "840", "960"],
        "correct_index": 1,
        "explanation": "Rate per crane-hour = 1440 / (12 × 6) = 20 boxes/hr. 8 × 5 × 20 = 800 containers."
    },
    {
        "q_type": "numerical",
        "question_text": "Find the missing number: 4, 5, 9, 14, 23, 37, ?",
        "visual_svg": None,
        "options": ["51", "56", "60", "64"],
        "correct_index": 2,
        "explanation": "Fibonacci-style sum of previous two: 23 + 37 = 60."
    },
    {
        "q_type": "numerical",
        "question_text": "Fuel price rises by 20% in Q1 and then drops by 20% in Q2. Compared to the starting price, Q2 price is:",
        "visual_svg": None,
        "options": ["The same (0% change)", "4% lower", "4% higher", "2% lower"],
        "correct_index": 1,
        "explanation": "100 × 1.20 = 120; 120 × 0.80 = 96 → 4% lower."
    },
    {
        "q_type": "numerical",
        "question_text": "Which decimal is closest to 5/8?",
        "visual_svg": None,
        "options": ["0.58", "0.62", "0.65", "0.68"],
        "correct_index": 1,
        "explanation": "5/8 = 0.625, closest to 0.62 (difference 0.005)."
    },
    {
        "q_type": "numerical",
        "question_text": "Find the next number: 2, 6, 12, 20, 30, 42, ?",
        "visual_svg": None,
        "options": ["52", "54", "56", "58"],
        "correct_index": 2,
        "explanation": "Differences increase by 2 (+4, +6, +8, +10, +12, +14): 42 + 14 = 56."
    },
    {
        "q_type": "numerical",
        "question_text": "A ship sails 210 NM at 15 knots, then 180 NM at 18 knots. What is the average speed for the entire 390 NM leg?",
        "visual_svg": None,
        "options": ["16.00 knots", "16.25 knots", "16.50 knots", "16.75 knots"],
        "correct_index": 1,
        "explanation": "Time = 210/15 + 180/18 = 14 + 10 = 24 hours. Avg speed = 390 / 24 = 16.25 knots."
    },
    {
        "q_type": "numerical",
        "question_text": "35% of a fleet's 140 vessels are fitted with dual-fuel engines. How many vessels are NOT dual-fuel?",
        "visual_svg": None,
        "options": ["49", "84", "91", "95"],
        "correct_index": 2,
        "explanation": "65% of 140 = (0.5 × 140) + (0.15 × 140) = 70 + 21 = 91."
    },
    {
        "q_type": "numerical",
        "question_text": "Find the next number: 80, 40, 60, 30, 45, 22.5, ?",
        "visual_svg": None,
        "options": ["11.25", "33.75", "35.00", "45.00"],
        "correct_index": 1,
        "explanation": "Alternating ÷2 and ×1.5: 80÷2=40, ×1.5=60, ÷2=30, ×1.5=45, ÷2=22.5, ×1.5 = 33.75."
    },
    {
        "q_type": "numerical",
        "question_text": "A container yard holds 450 boxes. 20% are reefers, and 1/3 of the reefers require pre-trip inspection. How many reefers do NOT need inspection?",
        "visual_svg": None,
        "options": ["30", "45", "60", "75"],
        "correct_index": 2,
        "explanation": "Reefers = 20% of 450 = 90. 2/3 do not need inspection: 90 × 2/3 = 60."
    },
    {
        "q_type": "numerical",
        "question_text": "If 3x + 17 = 56, what is 2x - 5?",
        "visual_svg": None,
        "options": ["19", "21", "23", "26"],
        "correct_index": 1,
        "explanation": "3x = 39 → x = 13. Then 2(13) - 5 = 21."
    },
    {
        "q_type": "numerical",
        "question_text": "Find the missing number: 5, 11, 23, 47, 95, ?",
        "visual_svg": None,
        "options": ["189", "190", "191", "193"],
        "correct_index": 2,
        "explanation": "(Previous × 2) + 1: 95 × 2 + 1 = 191."
    },
    {
        "q_type": "numerical",
        "question_text": "A generator uses 240 liters of MGO in 8 hours. At this rate, how many liters are needed for 11 hours?",
        "visual_svg": None,
        "options": ["310", "320", "330", "340"],
        "correct_index": 2,
        "explanation": "240 / 8 = 30 L/hr. 30 × 11 = 330 liters."
    },
    {
        "q_type": "numerical",
        "question_text": "Which number is greatest?",
        "visual_svg": None,
        "options": ["0.089", "0.809", "0.89", "0.098"],
        "correct_index": 2,
        "explanation": "0.89 = 0.890 > 0.809 > 0.098 > 0.089."
    },

    # =========================================================================
    # VERBAL (17 questions) — Analogies, Syllogisms/Logic, Antonyms/Synonyms
    # =========================================================================
    {
        "q_type": "verbal",
        "question_text": "RUDDER is to DIRECTION as ANCHOR is to:",
        "visual_svg": None,
        "options": ["PROPELLER", "STATIONARY", "SPEED", "COMPASS"],
        "correct_index": 1,
        "explanation": "A rudder controls direction; an anchor keeps a vessel stationary."
    },
    {
        "q_type": "verbal",
        "question_text": "Choose the word most OPPOSITE in meaning to MITIGATE:",
        "visual_svg": None,
        "options": ["ALLEVIATE", "AGGRAVATE", "MODERATE", "STABILIZE"],
        "correct_index": 1,
        "explanation": "Mitigate means to make less severe; aggravate means to make worse."
    },
    {
        "q_type": "verbal",
        "question_text": "All Class-A inspectors hold Master's licenses. Some marine superintendents are Class-A inspectors. Which statement MUST be true?",
        "visual_svg": None,
        "options": [
            "All marine superintendents hold Master's licenses.",
            "Some marine superintendents hold Master's licenses.",
            "No Class-A inspector is a marine superintendent.",
            "All holders of Master's licenses are Class-A inspectors."
        ],
        "correct_index": 1,
        "explanation": "Since some superintendents are Class-A inspectors and all Class-A inspectors hold Master's licenses, those superintendents necessarily hold Master's licenses."
    },
    {
        "q_type": "verbal",
        "question_text": "MANIFEST is to CARGO as ROSTER is to:",
        "visual_svg": None,
        "options": ["FUEL", "CREW", "ROUTE", "PORT"],
        "correct_index": 1,
        "explanation": "A manifest is an official list of cargo; a roster is an official list of crew/personnel."
    },
    {
        "q_type": "verbal",
        "question_text": "Choose the word closest in meaning to PRUDENT:",
        "visual_svg": None,
        "options": ["RECKLESS", "JUDICIOUS", "HASTY", "OBSTINATE"],
        "correct_index": 1,
        "explanation": "Prudent means showing careful foresight and good judgment (judicious)."
    },
    {
        "q_type": "verbal",
        "question_text": "Vessel A arrived before Vessel B. Vessel C arrived after Vessel B, but before Vessel D. Which vessel arrived SECOND?",
        "visual_svg": None,
        "options": ["Vessel A", "Vessel B", "Vessel C", "Vessel D"],
        "correct_index": 1,
        "explanation": "Order of arrival: A -> B -> C -> D. Second is Vessel B."
    },
    {
        "q_type": "verbal",
        "question_text": "AMBIGUOUS is to CLEAR as VOLATILE is to:",
        "visual_svg": None,
        "options": ["EXPLOSIVE", "STABLE", "ERRATIC", "LIQUID"],
        "correct_index": 1,
        "explanation": "Antonym relationship: ambiguous ↔ clear; volatile ↔ stable."
    },
    {
        "q_type": "verbal",
        "question_text": "If every container in Bay 12 is sealed, and Box X is NOT sealed, what logically follows?",
        "visual_svg": None,
        "options": [
            "Box X is in Bay 12.",
            "Box X is NOT in Bay 12.",
            "Box X is empty.",
            "No containers in Bay 12 are sealed."
        ],
        "correct_index": 1,
        "explanation": "Contrapositive of 'If in Bay 12 -> sealed' is 'If NOT sealed -> NOT in Bay 12'."
    },
    {
        "q_type": "verbal",
        "question_text": "Which word does NOT belong with the others?",
        "visual_svg": None,
        "options": ["MANDATORY", "COMPULSORY", "DISCRETIONARY", "OBLIGATORY"],
        "correct_index": 2,
        "explanation": "Mandatory, compulsory, and obligatory mean required; discretionary means optional."
    },
    {
        "q_type": "verbal",
        "question_text": "Choose the word most OPPOSITE in meaning to CORROBORATE:",
        "visual_svg": None,
        "options": ["VERIFY", "REFUTE", "SUBSTANTIATE", "ENDORSE"],
        "correct_index": 1,
        "explanation": "Corroborate means confirm/support with evidence; refute means disprove."
    },
    {
        "q_type": "verbal",
        "question_text": "CHRONOMETER is to TIME as BAROMETER is to:",
        "visual_svg": None,
        "options": ["HUMIDITY", "WIND", "PRESSURE", "TEMPERATURE"],
        "correct_index": 2,
        "explanation": "A chronometer measures time; a barometer measures atmospheric pressure."
    },
    {
        "q_type": "verbal",
        "question_text": "Choose the word closest in meaning to STRINGENT:",
        "visual_svg": None,
        "options": ["LENIENT", "RIGOROUS", "CASUAL", "VAGUE"],
        "correct_index": 1,
        "explanation": "Stringent means strict, precise, and rigorous."
    },
    {
        "q_type": "verbal",
        "question_text": "No hazardous cargo may be stowed in Hold 3. Some lithium shipments are hazardous cargo. Therefore:",
        "visual_svg": None,
        "options": [
            "All lithium shipments may be stowed in Hold 3.",
            "Some lithium shipments may NOT be stowed in Hold 3.",
            "Hold 3 contains only non-lithium cargo.",
            "All hazardous cargo is lithium."
        ],
        "correct_index": 1,
        "explanation": "The subset of lithium shipments that are hazardous cargo cannot be stowed in Hold 3."
    },
    {
        "q_type": "verbal",
        "question_text": "PROLOGUE is to EPILOGUE as DEPARTURE is to:",
        "visual_svg": None,
        "options": ["VOYAGE", "ARRIVAL", "EMBARKATION", "TRANSIT"],
        "correct_index": 1,
        "explanation": "Beginning vs end: prologue ↔ epilogue; departure ↔ arrival."
    },
    {
        "q_type": "verbal",
        "question_text": "Choose the word most OPPOSITE in meaning to COMPLACENT:",
        "visual_svg": None,
        "options": ["VIGILANT", "SATISFIED", "INDIFFERENT", "NEGLIGENT"],
        "correct_index": 0,
        "explanation": "Complacent implies uncritical self-satisfaction; vigilant means alert and watchful."
    },
    {
        "q_type": "verbal",
        "question_text": "Identify the odd-one-out among these four examination terms:",
        "visual_svg": None,
        "options": ["AUDIT", "INSPECTION", "SURVEY", "CONJECTURE"],
        "correct_index": 3,
        "explanation": "Audit, inspection, and survey are formal factual examinations; conjecture is guesswork."
    },
    {
        "q_type": "verbal",
        "question_text": "If 'Only certified welders enter the drydock' is true, which statement MUST be false?",
        "visual_svg": None,
        "options": [
            "Some certified welders do not enter the drydock.",
            "An uncertified helper entered the drydock.",
            "John is a certified welder in the drydock.",
            "No uncertified welders entered the drydock."
        ],
        "correct_index": 1,
        "explanation": "If only certified welders may enter, an uncertified helper entering contradicts the rule directly."
    },

    # =========================================================================
    # ABSTRACT / VISUAL PATTERNS (15 questions with crisp SVG graphics)
    # =========================================================================
    {
        "q_type": "abstract",
        "question_text": "Observe the rotating arrow sequence. Which position comes 5th?",
        "visual_svg": _seq_boxes([
            '<line x1="29" y1="58" x2="29" y2="20" stroke="#38bdf8" stroke-width="3"/><polygon points="29,14 23,25 35,25" fill="#38bdf8"/>',
            '<line x1="12" y1="39" x2="46" y2="39" stroke="#38bdf8" stroke-width="3"/><polygon points="50,39 39,33 39,45" fill="#38bdf8"/>',
            '<line x1="29" y1="20" x2="29" y2="58" stroke="#38bdf8" stroke-width="3"/><polygon points="29,64 23,53 35,53" fill="#38bdf8"/>',
            '<line x1="46" y1="39" x2="12" y2="39" stroke="#38bdf8" stroke-width="3"/><polygon points="8,39 19,33 19,45" fill="#38bdf8"/>',
        ]),
        "options": ["Arrow pointing UP (↑)", "Arrow pointing RIGHT (→)", "Arrow pointing DOWN (↓)", "Arrow pointing LEFT (←)"],
        "correct_index": 0,
        "explanation": "90° clockwise rotation each step: ↑, →, ↓, ←, so step 5 returns to ↑."
    },
    {
        "q_type": "abstract",
        "question_text": "Count the dots in each frame. How many dots belong in the 5th box?",
        "visual_svg": _seq_boxes([
            '<circle cx="29" cy="39" r="5" fill="#f59e0b"/>',
            '<circle cx="20" cy="39" r="5" fill="#f59e0b"/><circle cx="38" cy="39" r="5" fill="#f59e0b"/>',
            '<circle cx="29" cy="24" r="5" fill="#f59e0b"/><circle cx="19" cy="48" r="5" fill="#f59e0b"/><circle cx="39" cy="48" r="5" fill="#f59e0b"/>',
            '<circle cx="20" cy="28" r="5" fill="#f59e0b"/><circle cx="38" cy="28" r="5" fill="#f59e0b"/><circle cx="20" cy="50" r="5" fill="#f59e0b"/><circle cx="38" cy="50" r="5" fill="#f59e0b"/>',
        ]),
        "options": ["4 dots", "5 dots", "6 dots", "8 dots"],
        "correct_index": 1,
        "explanation": "Dot count increases by +1 per frame: 1, 2, 3, 4 -> 5 dots."
    },
    {
        "q_type": "abstract",
        "question_text": "Look at the polygon sides in each frame. What shape belongs in the 5th box?",
        "visual_svg": _seq_boxes([
            '<polygon points="29,18 12,56 46,56" fill="none" stroke="#34d399" stroke-width="2.5"/>',
            '<rect x="14" y="24" width="30" height="30" fill="none" stroke="#34d399" stroke-width="2.5"/>',
            '<polygon points="29,16 46,29 40,54 18,54 12,29" fill="none" stroke="#34d399" stroke-width="2.5"/>',
            '<polygon points="29,16 45,26 45,48 29,58 13,48 13,26" fill="none" stroke="#34d399" stroke-width="2.5"/>',
        ]),
        "options": ["Heptagon (7 sides)", "Octagon (8 sides)", "Triangle (3 sides)", "Square (4 sides)"],
        "correct_index": 0,
        "explanation": "Number of sides increases by 1 each step: 3 (triangle), 4 (square), 5 (pentagon), 6 (hexagon) -> 7 (heptagon)."
    },
    {
        "q_type": "abstract",
        "question_text": "Notice the shading and line count inside each square. What belongs in the 5th box?",
        "visual_svg": _seq_boxes([
            '<rect x="14" y="22" width="30" height="34" fill="#38bdf8" stroke="#e2e8f0" stroke-width="2"/>',
            '<rect x="14" y="22" width="30" height="34" fill="none" stroke="#e2e8f0" stroke-width="2"/><line x1="29" y1="22" x2="29" y2="56" stroke="#e2e8f0" stroke-width="2"/>',
            '<rect x="14" y="22" width="30" height="34" fill="#38bdf8" stroke="#e2e8f0" stroke-width="2"/><line x1="24" y1="22" x2="24" y2="56" stroke="#0f172a" stroke-width="2"/><line x1="34" y1="22" x2="34" y2="56" stroke="#0f172a" stroke-width="2"/>',
            '<rect x="14" y="22" width="30" height="34" fill="none" stroke="#e2e8f0" stroke-width="2"/><line x1="21" y1="22" x2="21" y2="56" stroke="#e2e8f0" stroke-width="2"/><line x1="29" y1="22" x2="29" y2="56" stroke="#e2e8f0" stroke-width="2"/><line x1="37" y1="22" x2="37" y2="56" stroke="#e2e8f0" stroke-width="2"/>',
        ]),
        "options": [
            "Filled blue square with 4 vertical lines",
            "Unfilled square with 4 vertical lines",
            "Filled blue square with 2 horizontal lines",
            "Unfilled square with 5 vertical lines"
        ],
        "correct_index": 0,
        "explanation": "Fill alternates (Filled, Empty, Filled, Empty -> Filled) and vertical lines increase 0, 1, 2, 3 -> 4."
    },
    {
        "q_type": "abstract",
        "question_text": "The black dot moves clockwise around the corners of the square. Where is it in the 5th frame?",
        "visual_svg": _seq_boxes([
            '<rect x="14" y="24" width="30" height="30" fill="none" stroke="#94a3b8" stroke-width="2"/><circle cx="14" cy="24" r="5" fill="#f43f5e"/>',
            '<rect x="14" y="24" width="30" height="30" fill="none" stroke="#94a3b8" stroke-width="2"/><circle cx="44" cy="24" r="5" fill="#f43f5e"/>',
            '<rect x="14" y="24" width="30" height="30" fill="none" stroke="#94a3b8" stroke-width="2"/><circle cx="44" cy="54" r="5" fill="#f43f5e"/>',
            '<rect x="14" y="24" width="30" height="30" fill="none" stroke="#94a3b8" stroke-width="2"/><circle cx="14" cy="54" r="5" fill="#f43f5e"/>',
        ]),
        "options": ["Top-Left corner", "Top-Right corner", "Bottom-Right corner", "Center of square"],
        "correct_index": 0,
        "explanation": "Clockwise corners: Top-Left -> Top-Right -> Bottom-Right -> Bottom-Left -> back to Top-Left."
    },
    {
        "q_type": "abstract",
        "question_text": "In this 2×2 transformation: Top-Left = Small White Circle; Top-Right = Large White Circle; Bottom-Left = Small Blue Square. What is Bottom-Right?",
        "visual_svg": _svg_wrap(
            '<rect x="40" y="10" width="90" height="42" rx="6" fill="#0f172a" stroke="#475569"/>'
            '<circle cx="85" cy="31" r="8" fill="none" stroke="#e2e8f0" stroke-width="2"/>'
            '<rect x="145" y="10" width="90" height="42" rx="6" fill="#0f172a" stroke="#475569"/>'
            '<circle cx="190" cy="31" r="16" fill="none" stroke="#e2e8f0" stroke-width="2"/>'
            '<rect x="40" y="58" width="90" height="42" rx="6" fill="#0f172a" stroke="#475569"/>'
            '<rect x="77" y="71" width="16" height="16" fill="#38bdf8"/>'
            '<rect x="145" y="58" width="90" height="42" rx="6" fill="#0f172a" stroke="#38bdf8" stroke-dasharray="4 3"/>'
            '<text x="190" y="86" text-anchor="middle" fill="#38bdf8" font-size="22" font-weight="bold">?</text>',
            280, 110
        ),
        "options": [
            "Large Blue Square",
            "Small White Square",
            "Large White Circle",
            "Small Blue Triangle"
        ],
        "correct_index": 0,
        "explanation": "Rule across columns: double size while preserving shape and color -> Large Blue Square."
    },
    {
        "q_type": "abstract",
        "question_text": "Observe the bar heights in each box (1, 2, 4, 8 units / doubling bars). What is the 5th pattern?",
        "visual_svg": _seq_boxes([
            '<rect x="25" y="48" width="8" height="14" fill="#a78bfa"/>',
            '<rect x="19" y="48" width="8" height="14" fill="#a78bfa"/><rect x="31" y="34" width="8" height="28" fill="#a78bfa"/>',
            '<rect x="13" y="48" width="8" height="14" fill="#a78bfa"/><rect x="25" y="34" width="8" height="28" fill="#a78bfa"/><rect x="37" y="20" width="8" height="42" fill="#a78bfa"/>',
            '<rect x="9" y="48" width="7" height="14" fill="#a78bfa"/><rect x="19" y="34" width="7" height="28" fill="#a78bfa"/><rect x="29" y="20" width="7" height="42" fill="#a78bfa"/><rect x="39" y="10" width="7" height="52" fill="#a78bfa"/>',
        ]),
        "options": [
            "5 ascending bars from left to right",
            "5 descending bars from left to right",
            "4 equal-height bars",
            "1 tall bar only"
        ],
        "correct_index": 0,
        "explanation": "Each step adds one taller bar on the right: 1, 2, 3, 4 -> 5 ascending bars."
    },
    {
        "q_type": "abstract",
        "question_text": "Look at the outer shape and inner dot position: Circle+Top, Square+Right, Circle+Bottom, Square+Left. What is 5th?",
        "visual_svg": _seq_boxes([
            '<circle cx="29" cy="39" r="18" fill="none" stroke="#e2e8f0" stroke-width="2"/><circle cx="29" cy="27" r="4" fill="#38bdf8"/>',
            '<rect x="12" y="22" width="34" height="34" fill="none" stroke="#e2e8f0" stroke-width="2"/><circle cx="39" cy="39" r="4" fill="#38bdf8"/>',
            '<circle cx="29" cy="39" r="18" fill="none" stroke="#e2e8f0" stroke-width="2"/><circle cx="29" cy="51" r="4" fill="#38bdf8"/>',
            '<rect x="12" y="22" width="34" height="34" fill="none" stroke="#e2e8f0" stroke-width="2"/><circle cx="19" cy="39" r="4" fill="#38bdf8"/>',
        ]),
        "options": [
            "Circle with dot at TOP",
            "Square with dot at TOP",
            "Circle with dot at RIGHT",
            "Square with dot at BOTTOM"
        ],
        "correct_index": 0,
        "explanation": "Outer shape alternates Circle/Square (5th = Circle); inner dot rotates 90° CW (Top, Right, Bottom, Left -> Top)."
    },
    {
        "q_type": "abstract",
        "question_text": "Each frame adds one diagonal/cross segment inside the box. What is in the 5th box?",
        "visual_svg": _seq_boxes([
            '<line x1="12" y1="20" x2="46" y2="58" stroke="#fbbf24" stroke-width="2.5"/>',
            '<line x1="12" y1="20" x2="46" y2="58" stroke="#fbbf24" stroke-width="2.5"/><line x1="46" y1="20" x2="12" y2="58" stroke="#fbbf24" stroke-width="2.5"/>',
            '<line x1="12" y1="20" x2="46" y2="58" stroke="#fbbf24" stroke-width="2.5"/><line x1="46" y1="20" x2="12" y2="58" stroke="#fbbf24" stroke-width="2.5"/><line x1="29" y1="16" x2="29" y2="62" stroke="#fbbf24" stroke-width="2.5"/>',
            '<line x1="12" y1="20" x2="46" y2="58" stroke="#fbbf24" stroke-width="2.5"/><line x1="46" y1="20" x2="12" y2="58" stroke="#fbbf24" stroke-width="2.5"/><line x1="29" y1="16" x2="29" y2="62" stroke="#fbbf24" stroke-width="2.5"/><line x1="10" y1="39" x2="48" y2="39" stroke="#fbbf24" stroke-width="2.5"/>',
        ]),
        "options": [
            "8-ray star plus an enclosing circle (5th element added)",
            "Only 1 horizontal line",
            "Blank box",
            "3 parallel vertical lines"
        ],
        "correct_index": 0,
        "explanation": "Lines accumulate sequentially (1, 2, 3, 4 lines -> 4 intersecting lines forming 8 rays plus the 5th added feature)."
    },
    {
        "q_type": "abstract",
        "question_text": "Which figure is the ODD ONE OUT in the set shown below?",
        "visual_svg": _svg_wrap(
            '<rect x="15" y="15" width="70" height="75" rx="6" fill="#0f172a" stroke="#475569"/>'
            '<polygon points="50,28 30,72 70,72" fill="none" stroke="#38bdf8" stroke-width="2.5"/>'
            '<circle cx="50" cy="56" r="4" fill="#38bdf8"/>'
            '<rect x="100" y="15" width="70" height="75" rx="6" fill="#0f172a" stroke="#475569"/>'
            '<rect x="118" y="34" width="34" height="34" fill="none" stroke="#38bdf8" stroke-width="2.5"/>'
            '<circle cx="135" cy="51" r="4" fill="#38bdf8"/>'
            '<rect x="185" y="15" width="70" height="75" rx="6" fill="#0f172a" stroke="#475569"/>'
            '<circle cx="220" cy="51" r="20" fill="none" stroke="#38bdf8" stroke-width="2.5"/>'
            '<circle cx="242" cy="30" r="4" fill="#38bdf8"/>'
            '<rect x="270" y="15" width="70" height="75" rx="6" fill="#0f172a" stroke="#475569"/>'
            '<polygon points="305,28 323,44 316,68 294,68 287,44" fill="none" stroke="#38bdf8" stroke-width="2.5"/>'
            '<circle cx="305" cy="51" r="4" fill="#38bdf8"/>',
            355, 105
        ),
        "options": [
            "Box 1 (Triangle)",
            "Box 2 (Square)",
            "Box 3 (Circle — dot is OUTSIDE)",
            "Box 4 (Pentagon)"
        ],
        "correct_index": 2,
        "explanation": "In Boxes 1, 2, and 4 the dot is inside the shape; in Box 3 the dot is outside the circle."
    },
    {
        "q_type": "abstract",
        "question_text": "Look at the nested shapes: Square-in-Circle, Circle-in-Square, Triangle-in-Circle, Circle-in-Triangle. Which pair follows next?",
        "visual_svg": _seq_boxes([
            '<circle cx="29" cy="39" r="18" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="21" y="31" width="16" height="16" fill="#38bdf8"/>',
            '<rect x="11" y="21" width="36" height="36" fill="none" stroke="#94a3b8" stroke-width="2"/><circle cx="29" cy="39" r="9" fill="#38bdf8"/>',
            '<circle cx="29" cy="39" r="18" fill="none" stroke="#94a3b8" stroke-width="2"/><polygon points="29,28 19,47 39,47" fill="#38bdf8"/>',
            '<polygon points="29,18 10,55 48,55" fill="none" stroke="#94a3b8" stroke-width="2"/><circle cx="29" cy="42" r="8" fill="#38bdf8"/>',
        ]),
        "options": [
            "Diamond inside Circle",
            "Circle inside Circle",
            "Square inside Square",
            "Triangle inside Triangle"
        ],
        "correct_index": 0,
        "explanation": "Odd positions (1, 3, 5) have an outer Circle containing an inner polygon (Square, Triangle -> Diamond/Pentagon)."
    },
    {
        "q_type": "abstract",
        "question_text": "Observe the count of shaded quadrants in the circle: 1/4, 2/4, 3/4, 4/4 (full). If the pattern cycles, what is the 6th frame?",
        "visual_svg": _seq_boxes([
            '<circle cx="29" cy="39" r="18" fill="none" stroke="#e2e8f0" stroke-width="2"/><path d="M29,39 L29,21 A18,18 0 0,1 47,39 Z" fill="#34d399"/>',
            '<circle cx="29" cy="39" r="18" fill="none" stroke="#e2e8f0" stroke-width="2"/><path d="M29,21 A18,18 0 0,1 29,57 Z" fill="#34d399"/>',
            '<circle cx="29" cy="39" r="18" fill="none" stroke="#e2e8f0" stroke-width="2"/><path d="M29,39 L29,21 A18,18 0 1,1 11,39 Z" fill="#34d399"/>',
            '<circle cx="29" cy="39" r="18" fill="#34d399" stroke="#e2e8f0" stroke-width="2"/>',
        ]),
        "options": [
            "2/4 shaded (half circle)",
            "1/4 shaded",
            "3/4 shaded",
            "0/4 shaded"
        ],
        "correct_index": 0,
        "explanation": "4-step cycle: 1=1/4, 2=2/4, 3=3/4, 4=4/4, 5=1/4, 6=2/4 (half circle)."
    },
    {
        "q_type": "abstract",
        "question_text": "Look at the mirror reflection across the vertical dashed line. What is the reflected image of 'L' facing right?",
        "visual_svg": _svg_wrap(
            '<rect x="70" y="15" width="80" height="75" rx="6" fill="#0f172a" stroke="#475569"/>'
            '<path d="M98,30 L98,70 L126,70" fill="none" stroke="#38bdf8" stroke-width="5" stroke-linecap="round"/>'
            '<line x1="175" y1="10" x2="175" y2="95" stroke="#f59e0b" stroke-width="2" stroke-dasharray="5 4"/>'
            '<rect x="200" y="15" width="80" height="75" rx="6" fill="#0f172a" stroke="#38bdf8" stroke-dasharray="4 3"/>'
            '<text x="240" y="60" text-anchor="middle" fill="#38bdf8" font-size="24" font-weight="bold">?</text>',
            350, 105
        ),
        "options": [
            "Reversed L (vertical stem on RIGHT, horizontal foot pointing LEFT)",
            "Upside-down L (horizontal foot at TOP pointing RIGHT)",
            "Identical L facing right",
            "Horizontal line only"
        ],
        "correct_index": 0,
        "explanation": "Vertical-axis reflection flips left-to-right while keeping top/bottom unchanged."
    },
    {
        "q_type": "abstract",
        "question_text": "In the sequence, the number of rings doubles or alternates: 1 ring, 2 rings, 3 rings, 4 rings. Also color alternates Blue, Amber. What is the 5th box?",
        "visual_svg": _seq_boxes([
            '<circle cx="29" cy="39" r="6" fill="none" stroke="#38bdf8" stroke-width="2"/>',
            '<circle cx="29" cy="39" r="6" fill="none" stroke="#f59e0b" stroke-width="2"/><circle cx="29" cy="39" r="12" fill="none" stroke="#f59e0b" stroke-width="2"/>',
            '<circle cx="29" cy="39" r="5" fill="none" stroke="#38bdf8" stroke-width="2"/><circle cx="29" cy="39" r="10" fill="none" stroke="#38bdf8" stroke-width="2"/><circle cx="29" cy="39" r="15" fill="none" stroke="#38bdf8" stroke-width="2"/>',
            '<circle cx="29" cy="39" r="4" fill="none" stroke="#f59e0b" stroke-width="1.8"/><circle cx="29" cy="39" r="9" fill="none" stroke="#f59e0b" stroke-width="1.8"/><circle cx="29" cy="39" r="14" fill="none" stroke="#f59e0b" stroke-width="1.8"/><circle cx="29" cy="39" r="19" fill="none" stroke="#f59e0b" stroke-width="1.8"/>',
        ]),
        "options": [
            "5 concentric Blue rings",
            "5 concentric Amber rings",
            "4 concentric Blue rings",
            "6 concentric Amber rings"
        ],
        "correct_index": 0,
        "explanation": "Count goes 1, 2, 3, 4 -> 5; color alternates Blue, Amber, Blue, Amber -> Blue."
    },
    {
        "q_type": "abstract",
        "question_text": "Each box shows two chevrons pointing in directions: (↑↑), (↑→), (→→), (→↓). What is the 5th pair?",
        "visual_svg": _seq_boxes([
            '<text x="29" y="45" text-anchor="middle" fill="#e2e8f0" font-size="20">↑↑</text>',
            '<text x="29" y="45" text-anchor="middle" fill="#e2e8f0" font-size="20">↑→</text>',
            '<text x="29" y="45" text-anchor="middle" fill="#e2e8f0" font-size="20">→→</text>',
            '<text x="29" y="45" text-anchor="middle" fill="#e2e8f0" font-size="20">→↓</text>',
        ]),
        "options": ["↓↓", "↓←", "↑↓", "←←"],
        "correct_index": 0,
        "explanation": "First the right chevron rotates 90° CW, then the left chevron catches up: ↑↑, ↑→, →→, →↓ -> ↓↓."
    },
]


STAR_SEED_STORIES = [
    {
        "title": "Refusing Unsafe Berth Approach Under Charterer Pressure (Overriding Authority)",
        "tags": "Overriding Authority, Heavy Weather, ISM 5.2, Commercial Pressure",
        "vessel_context": "13,800 TEU Container Vessel — North Sea Approach",
        "situation": "On a tight liner schedule into Rotterdam, forecast squall winds reached 45 knots abeam the approach channel with reduced tug availability (2 of 4 harbor tugs delayed), while the port agent and charterer urged berthing immediately to avoid missing the crane window.",
        "task": "As Master, protect the vessel, terminal gantry cranes, and crew from an unsafe berthing maneuver while maintaining transparent commercial communication.",
        "action": "I conducted a dynamic windage/leeway and tug-bollard-pull risk assessment with the Chief Officer and Duty Pilot, invoked ISM Code Section 5.2 Overriding Authority to abort the berth approach at the outer abort point, informed the DPA and Fleet Operations immediately with objective anemometer/UKC data, and stood off in safe water for 4 hours until winds dropped below 28 knots and all 4 tugs were confirmed.",
        "result": "The vessel berthed safely 4.5 hours later with zero tug/fender contact or crane damage, and Operations recovered schedule buffer on the next coastal leg.",
        "lesson_learned": "Invoking Overriding Authority calmly with documented technical facts (bollard pull vs. lateral windage) turns potential commercial friction into indisputable safety leadership."
    },
    {
        "title": "Suspected Misdeclared IMDG Container Heating Detected via Thermal Sweep",
        "tags": "IMDG Code, Container Fire, Emergency Response, Misdeclared Cargo",
        "vessel_context": "11,000 TEU Container Vessel — Indian Ocean Transit",
        "situation": "During routine afternoon deck rounds, the Bosun noticed faint acrid odor and elevated external wall temperature (49°C vs. 31°C ambient) on an on-deck 40-ft container manifested as 'General Textiles' adjacent to a Class 3 Flammable Liquid bay.",
        "task": "Prevent container fire escalation and crew toxic exposure without triggering premature door-opening flashover.",
        "action": "I sounded the emergency party muster, established an upwind exclusion zone with crew in full SCBA, initiated continuous boundary cooling via fire monitors and water curtains, cross-checked shipper details with Fleet Hazmat Desk (confirming suspected undeclared oxidizer/bleaching powder), and prepared hydro-lance piercing gear per CINS guidelines while diverting within reach of a port of refuge.",
        "result": "Boundary cooling stabilized container temperature within 3 hours without open flame or crew injury; the box was safely offloaded by port hazmat authorities at the next port of refuge.",
        "lesson_learned": "Routine infrared thermography rounds on deck bays and strict discipline against opening hot container doors save ships and lives."
    },
    {
        "title": "Zero-Deficiency Paris MoU PSC Inspection Recovery After Previous Crew Handover",
        "tags": "PSC, MLC, PMS, Leadership, Crew Culture",
        "vessel_context": "9,500 TEU Container Vessel — Hamburg Call",
        "situation": "Taking over command of a vessel with 4 prior PSC deficiencies and sagging crew morale due to high port-turnaround workload in East Asia/Europe.",
        "task": "Restore vessel readiness to zero-deficiency PSC standard and stabilize MLC rest-hour compliance before the upcoming Hamburg call.",
        "action": "I conducted a structured 72-hour bridge, engine, and LSA/FFA walkthrough with the Chief Engineer and Chief Officer, cleared overdue PMS critical-equipment tests, reorganized cargo watch handovers so deck officers met MLC 10h/77h rest minimums cleanly, and ran an unannounced realistic fire/enclosed-space drill coaching crew rather than blaming them.",
        "result": "Passed the subsequent Paris MoU concentrated inspection in Hamburg with zero deficiencies and received commendation in the company's quarterly fleet bulletin.",
        "lesson_learned": "PSC readiness is built through daily MLC-compliant watch scheduling and coaching ownership across departments, not last-minute cosmetic fixes."
    },
]
