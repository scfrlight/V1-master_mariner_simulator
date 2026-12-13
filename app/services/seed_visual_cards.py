"""Additional visual SVG card packs for Seagull CES v6.x and PI Learning Indicator (PLI)."""


def _ces_svg(inner: str, w: int = 420, h: int = 160) -> str:
    return (
        f'<svg viewBox="0 0 {w} {h}" class="w-full max-w-lg h-auto mx-auto rounded-lg" '
        f'xmlns="http://www.w3.org/2000/svg">'
        f'<rect width="{w}" height="{h}" rx="10" fill="#060d1b" stroke="#1e293b" stroke-width="1.5"/>'
        f'{inner}</svg>'
    )


def _pi_svg(inner: str, w: int = 366, h: int = 108) -> str:
    return (
        f'<svg viewBox="0 0 {w} {h}" class="w-full max-w-md h-auto mx-auto" '
        f'xmlns="http://www.w3.org/2000/svg">{inner}</svg>'
    )


def _seq5(boxes: list[str]) -> str:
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
            parts.append(f'<g transform="translate({x},15)">{boxes[idx]}</g>')
        else:
            parts.append(
                f'<text x="{x + 29}" y="62" text-anchor="middle" fill="#38bdf8" '
                f'font-size="24" font-weight="bold">?</text>'
            )
    return _pi_svg("".join(parts))


CES_VISUAL_QUESTIONS = [
    {
        "category": "Navigation, Passage Planning, ECDIS/INS & COLREG",
        "question_text": "At night on the bridge, you sight the vertical light configuration shown below dead ahead (3 white masthead lights, red-over-white-over-red vertical lights, plus green sidelight). What vessel is this and what is your obligation?",
        "visual_svg": _ces_svg(
            '<text x="210" y="24" text-anchor="middle" fill="#94a3b8" font-size="11">NIGHT SIGHTING — BOW ASPECT</text>'
            '<circle cx="150" cy="48" r="6" fill="#f8fafc"/><circle cx="150" cy="70" r="6" fill="#f8fafc"/><circle cx="150" cy="92" r="6" fill="#f8fafc"/>'
            '<circle cx="240" cy="48" r="6" fill="#ef4444"/><circle cx="240" cy="70" r="6" fill="#f8fafc"/><circle cx="240" cy="92" r="6" fill="#ef4444"/>'
            '<circle cx="285" cy="118" r="6" fill="#22c55e"/>'
            '<text x="210" y="144" text-anchor="middle" fill="#38bdf8" font-size="11">3 Masthead White + Red-White-Red + Green Sidelight</text>'
        ),
        "options": [
            "Vessel Restricted in Her Ability to Manoeuvre (RAM), >50m, making way, seen from starboard bow — keep out of her way under Rule 18.",
            "Vessel Constrained by Her Draft (CBD), <50m, at anchor.",
            "Trawler engaged in pair fishing, making way.",
            "Vessel Not Under Command (NUC) making way through the water."
        ],
        "correct_index": 0,
        "reference": "COLREGs Rule 27(b) & Rule 18(a)",
        "explanation": "Red-White-Red indicates RAM; three masthead lights in a vertical/forward array? Wait: two masthead lights for >=50m, or towing >200m (3 white masthead lights!) + RAM (R-W-R) + sidelights = RAM towing vessel >50m with tow >200m making way seen from starboard side! Under Rule 18, keep clear.",
        "trap_explanation": "CBD displays 3 vertical RED lights; NUC displays 2 vertical RED lights; fishing shows Red-over-White or Green-over-White."
    },
    {
        "category": "Navigation, Passage Planning, ECDIS/INS & COLREG",
        "question_text": "Look at the ECDIS depth profile diagram (Vessel Draft 14.0m, Squat 1.2m, Safety Margin 1.5m -> Required Min Depth 16.7m). Available ENC contours are 10m, 15m, and 20m. If you set Safety Contour = 17.0m, what contour does ECDIS highlight as the navigable boundary?",
        "visual_svg": _ces_svg(
            '<rect x="20" y="34" width="120" height="90" fill="#0c4a6e" opacity="0.6" stroke="#38bdf8"/>'
            '<text x="80" y="75" text-anchor="middle" fill="#e0f2fe" font-size="12" font-weight="bold">10m / 15m</text>'
            '<text x="80" y="92" text-anchor="middle" fill="#fca5a5" font-size="10">ENC Contours</text>'
            '<line x1="140" y1="26" x2="140" y2="134" stroke="#f59e0b" stroke-width="3"/>'
            '<rect x="140" y="34" width="260" height="90" fill="#0f172a" stroke="#334155"/>'
            '<text x="270" y="72" text-anchor="middle" fill="#34d399" font-size="13" font-weight="bold">20m ENC Contour (Safe Water)</text>'
            '<text x="270" y="94" text-anchor="middle" fill="#94a3b8" font-size="11">17.0m requested → ECDIS auto-selects next deeper contour</text>'
        ),
        "options": [
            "The 20m contour (next deeper available ENC contour), ensuring safe UKC alarm protection.",
            "The 15m contour (closest numerical match), risking grounding.",
            "ECDIS interpolates an exact 17.0m synthetic contour line automatically.",
            "ECDIS disables grounding alarms whenever an exact contour is missing."
        ],
        "correct_index": 0,
        "reference": "IMO MSC.232(82) ECDIS Performance Standards Section 5",
        "explanation": "When the exact entered Safety Contour is not present in the ENC cell, ECDIS automatically defaults to the NEXT DEEPER contour (20m here) to fail safe.",
        "trap_explanation": "Never assume ECDIS rounds down to 15m or draws a synthetic 17m line."
    },
    {
        "category": "Container Stowage, Lashing, CSM & Cargo Securing",
        "question_text": "Examine the Parametric Rolling resonance diagram below (LBP = 350m, Natural Roll Period T_φ = 24s). Which wave encounter scenario puts this container ship into severe Parametric Rolling?",
        "visual_svg": _ces_svg(
            '<path d="M25,95 Q75,45 125,95 T225,95 T325,95 T395,95" fill="none" stroke="#38bdf8" stroke-width="2.5"/>'
            '<rect x="110" y="64" width="190" height="24" rx="6" fill="#f59e0b" opacity="0.85"/>'
            '<text x="205" y="80" text-anchor="middle" fill="#0f172a" font-size="11" font-weight="bold">ULCV Hull (λ ≈ LBP)</text>'
            '<text x="210" y="132" text-anchor="middle" fill="#cbd5e1" font-size="11">Head/Following Seas · Wave Encounter Period T_e ≈ 12s (T_φ / 2)</text>'
        ),
        "options": [
            "Head or following seas with wavelength λ ≈ LBP and encounter period T_e ≈ 12 seconds (T_φ / 2).",
            "Beam seas with encounter period T_e ≈ 24 seconds (1:1 synchronous rolling).",
            "Calm harbor swell with λ = 15 meters.",
            "Dead ahead seas with T_e = 36 seconds."
        ],
        "correct_index": 0,
        "reference": "IMO MSC.1/Circ.1228",
        "explanation": "Parametric rolling triggers in head/following seas when wavelength matches ship length (causing cyclic GM variation between crest amidships vs trough amidships) at T_e ≈ T_φ / 2 (12s for T_φ = 24s).",
        "trap_explanation": "1:1 resonance (24s in beam seas) is synchronous rolling, not parametric rolling."
    },
    {
        "category": "Container Stowage, Lashing, CSM & Cargo Securing",
        "question_text": "Inspect the 4-tier on-deck container stack load diagram below (CSM max stack weight = 90 MT; Tier 1 max corner-post load). Which stack violates safe vertical weight stratification?",
        "visual_svg": _ces_svg(
            '<rect x="40" y="25" width="120" height="24" fill="#1e293b" stroke="#38bdf8"/><text x="100" y="41" text-anchor="middle" fill="#e2e8f0" font-size="11">Tier 4: 8 MT</text>'
            '<rect x="40" y="51" width="120" height="24" fill="#1e293b" stroke="#38bdf8"/><text x="100" y="67" text-anchor="middle" fill="#e2e8f0" font-size="11">Tier 3: 14 MT</text>'
            '<rect x="40" y="77" width="120" height="24" fill="#1e293b" stroke="#38bdf8"/><text x="100" y="93" text-anchor="middle" fill="#e2e8f0" font-size="11">Tier 2: 22 MT</text>'
            '<rect x="40" y="103" width="120" height="24" fill="#064e3b" stroke="#34d399"/><text x="100" y="119" text-anchor="middle" fill="#a7f3d0" font-size="11">Tier 1: 28 MT (Stack A)</text>'
            '<rect x="250" y="25" width="120" height="24" fill="#7f1d1d" stroke="#f43f5e"/><text x="310" y="41" text-anchor="middle" fill="#fecdd3" font-size="11">Tier 4: 29 MT</text>'
            '<rect x="250" y="51" width="120" height="24" fill="#1e293b" stroke="#f43f5e"/><text x="310" y="67" text-anchor="middle" fill="#e2e8f0" font-size="11">Tier 3: 24 MT</text>'
            '<rect x="250" y="77" width="120" height="24" fill="#1e293b" stroke="#f43f5e"/><text x="310" y="93" text-anchor="middle" fill="#e2e8f0" font-size="11">Tier 2: 12 MT</text>'
            '<rect x="250" y="103" width="120" height="24" fill="#1e293b" stroke="#f43f5e"/><text x="310" y="119" text-anchor="middle" fill="#e2e8f0" font-size="11">Tier 1: 7 MT (Stack B)</text>'
        ),
        "options": [
            "Stack B (29 MT on Tier 4 over 7 MT on Tier 1) — severe reverse stratification overloading twistlocks and racking moments.",
            "Stack A (28 MT bottom decreasing to 8 MT top).",
            "Neither stack, because both total 72 MT < 90 MT.",
            "Both stacks must be jettisoned."
        ],
        "correct_index": 0,
        "reference": "IMO CSS Code Annex 14; Ship's CSM",
        "explanation": "Even though both stacks sum to 72 MT (<90 MT limit), Stack B places 29 MT at the top leverage arm over a light 7 MT container, causing severe twistlock uplift/shear and corner-post failure.",
        "trap_explanation": "Checking total stack weight alone without checking vertical stratification is a fatal container stowage mistake."
    },
    {
        "category": "Ship Stability, Trim, Stress, GM, Free Surface & Ballast Water",
        "question_text": "Examine the GZ Righting Lever curve below (zero positive GZ up to 7° heel, peaking at 32°). What condition does the ship currently have?",
        "visual_svg": _ces_svg(
            '<line x1="45" y1="90" x2="380" y2="90" stroke="#64748b" stroke-width="1.5"/>'
            '<line x1="45" y1="20" x2="45" y2="135" stroke="#64748b" stroke-width="1.5"/>'
            '<path d="M45,90 Q95,120 130,90 Q225,18 335,90" fill="none" stroke="#f59e0b" stroke-width="3"/>'
            '<circle cx="130" cy="90" r="5" fill="#38bdf8"/>'
            '<text x="130" y="112" text-anchor="middle" fill="#38bdf8" font-size="11">7° Angle of Loll</text>'
            '<text x="235" y="34" text-anchor="middle" fill="#34d399" font-size="11">Positive GZ Zone</text>'
        ),
        "options": [
            "Negative initial GM (Angle of Loll at 7°) — do NOT ballast the high side first; fill low centerline/low-side tanks to restore positive GM.",
            "Excessive positive GM (stiff ship) requiring upper deck weights.",
            "Off-center cargo list with positive GM.",
            "Zero free surface effect."
        ],
        "correct_index": 0,
        "reference": "IMO 2008 Intact Stability Code",
        "explanation": "A negative GZ dip between 0° and 7° proves negative initial GM0 (the initial slope of GZ is negative) with an Angle of Loll at 7°.",
        "trap_explanation": "With positive GM and off-center list, the GZ curve starts positive or shifts uniformly without a negative dip on both sides of 0°."
    },
    {
        "category": "IMDG Code",
        "question_text": "Refer to the IMDG Container Segregation diagram on deck below. Box 1 (Class 3 Flammable Liquid) and Box 2 (Class 5.1 Oxidizer) require Category '2 — Separated from'. Which placement is COMPLIANT on deck?",
        "visual_svg": _ces_svg(
            '<rect x="30" y="45" width="75" height="45" fill="#7c2d12" stroke="#fb923c"/><text x="67" y="72" text-anchor="middle" fill="#fff" font-size="11">Class 3</text>'
            '<rect x="115" y="45" width="75" height="45" fill="#1e293b" stroke="#475569" stroke-dasharray="4 3"/><text x="152" y="72" text-anchor="middle" fill="#94a3b8" font-size="10">≥ 6m (1 Bay)</text>'
            '<rect x="200" y="45" width="75" height="45" fill="#1e3a8a" stroke="#60a5fa"/><text x="237" y="72" text-anchor="middle" fill="#fff" font-size="11">Class 5.1</text>'
            '<text x="210" y="128" text-anchor="middle" fill="#cbd5e1" font-size="11">Closed CTUs on Deck · Fore-and-Aft Separation shown</text>'
        ),
        "options": [
            "Minimum one container space (≥ 6 m fore-and-aft OR ≥ 2.4 m athwartships) between closed CTUs on deck.",
            "Touching end-to-end in the same bay.",
            "Minimum 24 m separation with an engine-room bulkhead in between.",
            "Allowed in the same container if packed in cardboard drums."
        ],
        "correct_index": 0,
        "reference": "IMDG Code Table 7.2.4.1",
        "explanation": "Category 2 ('Separated from') on deck for closed containers requires 1 container space (min 6 m fore-and-aft or min 2.4 m athwartships).",
        "trap_explanation": "24 m applies to Category 4; touching end-to-end violates Category 2."
    },
    {
        "category": "SOLAS, MARPOL, ISM, ISPS & MLC",
        "question_text": "Review the EU ETS Maritime voyage leg diagram below (Singapore [Non-EU] -> Rotterdam [EU] -> Hamburg [EU] -> New York [Non-EU]). What emissions share must be surrendered for 2026+ compliance?",
        "visual_svg": _ces_svg(
            '<circle cx="45" cy="70" r="10" fill="#64748b"/><text x="45" y="96" text-anchor="middle" fill="#cbd5e1" font-size="10">SIN (Non-EU)</text>'
            '<line x1="55" y1="70" x2="155" y2="70" stroke="#f59e0b" stroke-width="2.5"/><text x="105" y="58" text-anchor="middle" fill="#fbbf24" font-size="10">Leg 1</text>'
            '<circle cx="165" cy="70" r="10" fill="#38bdf8"/><text x="165" y="96" text-anchor="middle" fill="#38bdf8" font-size="10">RTM (EU)</text>'
            '<line x1="175" y1="70" x2="255" y2="70" stroke="#ef4444" stroke-width="2.5"/><text x="215" y="58" text-anchor="middle" fill="#f87171" font-size="10">Leg 2</text>'
            '<circle cx="265" cy="70" r="10" fill="#38bdf8"/><text x="265" y="96" text-anchor="middle" fill="#38bdf8" font-size="10">HAM (EU)</text>'
            '<line x1="275" y1="70" x2="365" y2="70" stroke="#f59e0b" stroke-width="2.5"/><text x="320" y="58" text-anchor="middle" fill="#fbbf24" font-size="10">Leg 3</text>'
            '<circle cx="375" cy="70" r="10" fill="#64748b"/><text x="375" y="96" text-anchor="middle" fill="#cbd5e1" font-size="10">NYC (Non-EU)</text>'
        ),
        "options": [
            "50% of Leg 1 + 100% of Leg 2 + 100% at berth in RTM & HAM + 50% of Leg 3 (at 100% surrender rate from 2026).",
            "100% of all three legs including non-EU deep sea transit.",
            "0% because container ships follow liner schedules.",
            "Only emissions while anchored outside Hamburg."
        ],
        "correct_index": 0,
        "reference": "EU Directive 2023/959 (EU ETS Maritime)",
        "explanation": "EU ETS covers 50% of extra-EU inbound/outbound legs, 100% of intra-EU legs, and 100% of EU port berth emissions, reaching 100% surrender scope in 2026.",
        "trap_explanation": "Counting 100% on non-EU legs or 0% on inbound extra-EU legs miscalculates EU Allowance liability."
    },
    {
        "category": "Emergency Response",
        "question_text": "Identify the rescue turn diagram below (hard over toward MOB side until +60° off course, then hard over opposite rudder until 20° short of reciprocal). When is this turn preferred?",
        "visual_svg": _ces_svg(
            '<path d="M50,115 L140,115 Q190,115 205,80 Q215,50 185,48 Q155,48 145,115 L60,115" fill="none" stroke="#38bdf8" stroke-width="2.5"/>'
            '<circle cx="140" cy="115" r="5" fill="#ef4444"/><text x="140" y="136" text-anchor="middle" fill="#fca5a5" font-size="10">MOB Drop Point</text>'
            '<text x="295" y="82" text-anchor="middle" fill="#e2e8f0" font-size="11">+60° → Reverse Rudder → Reciprocal</text>'
        ),
        "options": [
            "Williamson Turn — places the ship cleanly back on its exact reciprocal wake, ideal in darkness or reduced visibility when visual contact may be lost.",
            "Scharnow Turn — fastest immediate-action turn.",
            "Anderson Single Turn — 270° continuous turn.",
            "Crash Stop — engines full astern without rudder."
        ],
        "correct_index": 0,
        "reference": "IAMSAR Manual Vol. III",
        "explanation": "Williamson Turn (+60° then reverse rudder to reciprocal-20°) returns the vessel right down its original track line, crucial in poor visibility or delayed night sighting.",
        "trap_explanation": "Scharnow Turn cannot be used for immediate action; Anderson Turn is faster in clear daylight visual contact."
    },
    {
        "category": "Port State Control, Mooring/Anchoring, PMS & Engineering Basics",
        "question_text": "Look at the mooring deck diagram below showing HMPE lines passing around roller pedestals to bollards. Which deck area is safe from snap-back recoil if Line 2 parts under heavy load?",
        "visual_svg": _ces_svg(
            '<rect x="40" y="25" width="340" height="110" rx="8" fill="#0f172a" stroke="#475569"/>'
            '<circle cx="90" cy="110" r="10" fill="#38bdf8"/><text x="90" y="128" text-anchor="middle" fill="#94a3b8" font-size="9">Winch</text>'
            '<circle cx="210" cy="55" r="8" fill="#f59e0b"/><text x="210" y="42" text-anchor="middle" fill="#fbbf24" font-size="9">Pedestal Fairlead</text>'
            '<circle cx="330" cy="105" r="8" fill="#94a3b8"/><text x="330" y="124" text-anchor="middle" fill="#94a3b8" font-size="9">Chock</text>'
            '<line x1="90" y1="110" x2="210" y2="55" stroke="#ef4444" stroke-width="2.5"/>'
            '<line x1="210" y1="55" x2="330" y2="105" stroke="#ef4444" stroke-width="2.5"/>'
        ),
        "options": [
            "No crew should remain on the open mooring deck under tension — per OCIMF MEG4, complex fairlead deflections make the entire mooring deck a potential snap-back zone.",
            "Directly behind the winch drum is always 100% immune.",
            "Only the painted red triangle requires clearance.",
            "HMPE lines drop straight down without recoil."
        ],
        "correct_index": 0,
        "reference": "OCIMF MEG4; COSWP Ch. 26",
        "explanation": "Lines deflected around rollers whip in wide, unpredictable arcs; MEG4 stresses keeping all non-essential personnel clear of the entire mooring deck while tensioning.",
        "trap_explanation": "Relying on painted small snap-back triangles gives dangerous false security."
    },
    {
        "category": "Ship Stability, Trim, Stress, GM, Free Surface & Ballast Water",
        "question_text": "Examine the longitudinal loading profile below (Heavy 30 MT containers in Bays 02–06 forward & Bays 66–70 aft; empty/light bays amidships). What hull girder stress is maximized?",
        "visual_svg": _ces_svg(
            '<path d="M40,85 Q210,70 380,85 L365,115 Q210,105 55,115 Z" fill="#1e293b" stroke="#38bdf8" stroke-width="2"/>'
            '<rect x="55" y="46" width="55" height="34" fill="#ef4444" opacity="0.8"/><text x="82" y="67" text-anchor="middle" fill="#fff" font-size="10">HEAVY</text>'
            '<rect x="175" y="62" width="70" height="16" fill="#334155"/><text x="210" y="73" text-anchor="middle" fill="#94a3b8" font-size="9">EMPTY</text>'
            '<rect x="310" y="46" width="55" height="34" fill="#ef4444" opacity="0.8"/><text x="337" y="67" text-anchor="middle" fill="#fff" font-size="10">HEAVY</text>'
            '<text x="210" y="138" text-anchor="middle" fill="#fbbf24" font-size="11">Excess Weight at Ends · Excess Buoyancy Amidships</text>'
        ),
        "options": [
            "Hogging Bending Moment (upper deck & hatch coamings in severe tension; bottom plating in compression).",
            "Sagging Bending Moment (upper deck in compression).",
            "Zero longitudinal bending moment.",
            "Purely transverse list."
        ],
        "correct_index": 0,
        "reference": "Class Loading Manual; IACS UR S11",
        "explanation": "Heavy ends + light midships pushes midships upward relative to the ends (Hogging), stretching upper hatch coamings in tension.",
        "trap_explanation": "Sagging occurs when weight is concentrated amidships and ends are light."
    },
]


PI_VISUAL_EXTRA_QUESTIONS = [
    # 15 crisp SVG Abstract Visual Pattern / Matrix / Association cards + 10 Numerical/Verbal
    {
        "q_type": "abstract",
        "question_text": "3×3 Matrix Association: Row 1 has 1, 2, 3 circles. Row 2 has 1, 2, 3 squares. Row 3 has 1, 2, ? triangles. What completes bottom-right?",
        "visual_svg": _pi_svg(
            '<rect x="65" y="6" width="236" height="96" rx="8" fill="#0f172a" stroke="#475569"/>'
            '<circle cx="105" cy="24" r="5" fill="#38bdf8"/>'
            '<circle cx="173" cy="24" r="5" fill="#38bdf8"/><circle cx="187" cy="24" r="5" fill="#38bdf8"/>'
            '<circle cx="246" cy="24" r="5" fill="#38bdf8"/><circle cx="260" cy="24" r="5" fill="#38bdf8"/><circle cx="274" cy="24" r="5" fill="#38bdf8"/>'
            '<rect x="100" y="49" width="10" height="10" fill="#34d399"/>'
            '<rect x="168" y="49" width="10" height="10" fill="#34d399"/><rect x="182" y="49" width="10" height="10" fill="#34d399"/>'
            '<rect x="241" y="49" width="10" height="10" fill="#34d399"/><rect x="255" y="49" width="10" height="10" fill="#34d399"/><rect x="269" y="49" width="10" height="10" fill="#34d399"/>'
            '<polygon points="105,76 99,88 111,88" fill="#f59e0b"/>'
            '<polygon points="173,76 167,88 179,88" fill="#f59e0b"/><polygon points="187,76 181,88 193,88" fill="#f59e0b"/>'
            '<text x="260" y="88" text-anchor="middle" fill="#38bdf8" font-size="18" font-weight="bold">?</text>'
        ),
        "options": ["3 amber triangles", "3 blue circles", "2 amber triangles", "4 amber squares"],
        "correct_index": 0,
        "explanation": "Each row uses one shape/color and counts 1, 2, 3 across columns -> 3 amber triangles."
    },
    {
        "q_type": "abstract",
        "question_text": "Clock-hand sequence: 12:00 → 1:30 → 3:00 → 4:30 (minute/hour hand moves +45° each step). What is 5th?",
        "visual_svg": _seq5([
            '<circle cx="29" cy="39" r="18" fill="none" stroke="#94a3b8" stroke-width="2"/><line x1="29" y1="39" x2="29" y2="23" stroke="#38bdf8" stroke-width="2.5"/>',
            '<circle cx="29" cy="39" r="18" fill="none" stroke="#94a3b8" stroke-width="2"/><line x1="29" y1="39" x2="40" y2="28" stroke="#38bdf8" stroke-width="2.5"/>',
            '<circle cx="29" cy="39" r="18" fill="none" stroke="#94a3b8" stroke-width="2"/><line x1="29" y1="39" x2="45" y2="39" stroke="#38bdf8" stroke-width="2.5"/>',
            '<circle cx="29" cy="39" r="18" fill="none" stroke="#94a3b8" stroke-width="2"/><line x1="29" y1="39" x2="40" y2="50" stroke="#38bdf8" stroke-width="2.5"/>',
        ]),
        "options": ["6:00 (Straight DOWN)", "7:30 (Down-Left)", "9:00 (Left)", "12:00 (Up)"],
        "correct_index": 0,
        "explanation": "+45° CW per step: 0°, 45°, 90°, 135° -> 180° (6:00 straight down)."
    },
    {
        "q_type": "abstract",
        "question_text": "Shape-Count Inversion: Top-Left has 2 White Triangles; Top-Right has 2 Black Triangles; Bottom-Left has 3 White Squares. What is Bottom-Right?",
        "visual_svg": _pi_svg(
            '<rect x="60" y="8" width="110" height="42" rx="6" fill="#0f172a" stroke="#475569"/>'
            '<polygon points="100,18 92,38 108,38" fill="none" stroke="#e2e8f0" stroke-width="2"/>'
            '<polygon points="130,18 122,38 138,38" fill="none" stroke="#e2e8f0" stroke-width="2"/>'
            '<rect x="190" y="8" width="110" height="42" rx="6" fill="#0f172a" stroke="#475569"/>'
            '<polygon points="230,18 222,38 238,38" fill="#38bdf8"/><polygon points="260,18 252,38 268,38" fill="#38bdf8"/>'
            '<rect x="60" y="58" width="110" height="42" rx="6" fill="#0f172a" stroke="#475569"/>'
            '<rect x="78" y="70" width="16" height="16" fill="none" stroke="#e2e8f0" stroke-width="2"/>'
            '<rect x="106" y="70" width="16" height="16" fill="none" stroke="#e2e8f0" stroke-width="2"/>'
            '<rect x="134" y="70" width="16" height="16" fill="none" stroke="#e2e8f0" stroke-width="2"/>'
            '<rect x="190" y="58" width="110" height="42" rx="6" fill="#0f172a" stroke="#38bdf8" stroke-dasharray="4 3"/>'
            '<text x="245" y="86" text-anchor="middle" fill="#38bdf8" font-size="22" font-weight="bold">?</text>'
        ),
        "options": ["3 Solid Blue Squares", "2 Solid Blue Squares", "3 Hollow Circles", "1 Solid Blue Square"],
        "correct_index": 0,
        "explanation": "Horizontal rule keeps count & shape identical while filling hollow → solid blue."
    },
    {
        "q_type": "abstract",
        "question_text": "Visual Odd-One-Out: Three boxes show identical geometric proportions rotated; ONE box has a different shape count/symmetry.",
        "visual_svg": _pi_svg(
            '<rect x="15" y="15" width="70" height="75" rx="6" fill="#0f172a" stroke="#475569"/>'
            '<rect x="30" y="32" width="40" height="40" fill="none" stroke="#34d399" stroke-width="2"/><line x1="30" y1="32" x2="70" y2="72" stroke="#34d399" stroke-width="2"/>'
            '<rect x="100" y="15" width="70" height="75" rx="6" fill="#0f172a" stroke="#475569"/>'
            '<rect x="115" y="32" width="40" height="40" fill="none" stroke="#34d399" stroke-width="2"/><line x1="155" y1="32" x2="115" y2="72" stroke="#34d399" stroke-width="2"/>'
            '<rect x="185" y="15" width="70" height="75" rx="6" fill="#0f172a" stroke="#475569"/>'
            '<rect x="200" y="32" width="40" height="40" fill="none" stroke="#34d399" stroke-width="2"/><line x1="200" y1="52" x2="240" y2="52" stroke="#34d399" stroke-width="2"/>'
            '<rect x="270" y="15" width="70" height="75" rx="6" fill="#0f172a" stroke="#475569"/>'
            '<rect x="285" y="32" width="40" height="40" fill="none" stroke="#34d399" stroke-width="2"/><line x1="285" y1="72" x2="325" y2="32" stroke="#34d399" stroke-width="2"/>'
        ),
        "options": ["Box 1", "Box 2", "Box 3 (midline instead of diagonal)", "Box 4"],
        "correct_index": 2,
        "explanation": "Boxes 1, 2, and 4 bisect the square along a diagonal; Box 3 bisects it horizontally."
    },
    {
        "q_type": "abstract",
        "question_text": "Balance Scale Association: 1 Square = 2 Circles; 1 Triangle = 3 Circles. How many Circles balance 1 Square + 1 Triangle?",
        "visual_svg": _pi_svg(
            '<rect x="55" y="18" width="24" height="24" fill="#38bdf8"/><text x="95" y="36" fill="#e2e8f0" font-size="18">=</text>'
            '<circle cx="122" cy="30" r="8" fill="#f59e0b"/><circle cx="144" cy="30" r="8" fill="#f59e0b"/>'
            '<polygon points="210,16 196,42 224,42" fill="#34d399"/><text x="240" y="36" fill="#e2e8f0" font-size="18">=</text>'
            '<circle cx="265" cy="30" r="8" fill="#f59e0b"/><circle cx="285" cy="30" r="8" fill="#f59e0b"/><circle cx="305" cy="30" r="8" fill="#f59e0b"/>'
            '<text x="183" y="84" text-anchor="middle" fill="#cbd5e1" font-size="16">Square + Triangle = ? Circles</text>'
        ),
        "options": ["4 Circles", "5 Circles", "6 Circles", "7 Circles"],
        "correct_index": 1,
        "explanation": "2 + 3 = 5 Circles."
    },
    {
        "q_type": "abstract",
        "question_text": "Grid Dot Shift: The amber dot moves 1 step RIGHT each frame (wrapping to left), while the blue dot moves 1 step DOWN (wrapping to top). Where are they in frame 5?",
        "visual_svg": _seq5([
            '<circle cx="16" cy="24" r="5" fill="#f59e0b"/><circle cx="42" cy="24" r="5" fill="#38bdf8"/>',
            '<circle cx="29" cy="24" r="5" fill="#f59e0b"/><circle cx="42" cy="39" r="5" fill="#38bdf8"/>',
            '<circle cx="42" cy="24" r="5" fill="#f59e0b"/><circle cx="42" cy="54" r="5" fill="#38bdf8"/>',
            '<circle cx="16" cy="24" r="5" fill="#f59e0b"/><circle cx="42" cy="24" r="5" fill="#38bdf8"/>',
        ]),
        "options": [
            "Amber in MIDDLE-TOP, Blue in RIGHT-MIDDLE",
            "Amber in LEFT-TOP, Blue in RIGHT-TOP",
            "Amber in RIGHT-TOP, Blue in RIGHT-BOTTOM",
            "Both at Center"
        ],
        "correct_index": 0,
        "explanation": "3-step cycle repeats on frame 4, so frame 5 matches frame 2 (Amber center-top, Blue right-middle)."
    },
    {
        "q_type": "abstract",
        "question_text": "Line-subtraction pattern: 5 lines → 4 lines → 3 lines → 2 lines → ?",
        "visual_svg": _seq5([
            '<line x1="12" y1="20" x2="46" y2="20" stroke="#e2e8f0" stroke-width="2"/><line x1="12" y1="29" x2="46" y2="29" stroke="#e2e8f0" stroke-width="2"/><line x1="12" y1="38" x2="46" y2="38" stroke="#e2e8f0" stroke-width="2"/><line x1="12" y1="47" x2="46" y2="47" stroke="#e2e8f0" stroke-width="2"/><line x1="12" y1="56" x2="46" y2="56" stroke="#e2e8f0" stroke-width="2"/>',
            '<line x1="12" y1="20" x2="46" y2="20" stroke="#e2e8f0" stroke-width="2"/><line x1="12" y1="29" x2="46" y2="29" stroke="#e2e8f0" stroke-width="2"/><line x1="12" y1="38" x2="46" y2="38" stroke="#e2e8f0" stroke-width="2"/><line x1="12" y1="47" x2="46" y2="47" stroke="#e2e8f0" stroke-width="2"/>',
            '<line x1="12" y1="20" x2="46" y2="20" stroke="#e2e8f0" stroke-width="2"/><line x1="12" y1="29" x2="46" y2="29" stroke="#e2e8f0" stroke-width="2"/><line x1="12" y1="38" x2="46" y2="38" stroke="#e2e8f0" stroke-width="2"/>',
            '<line x1="12" y1="20" x2="46" y2="20" stroke="#e2e8f0" stroke-width="2"/><line x1="12" y1="29" x2="46" y2="29" stroke="#e2e8f0" stroke-width="2"/>',
        ]),
        "options": ["1 horizontal line", "0 lines (blank)", "2 vertical lines", "3 horizontal lines"],
        "correct_index": 0,
        "explanation": "Decreases by 1 line per frame: 5, 4, 3, 2 -> 1."
    },
    {
        "q_type": "abstract",
        "question_text": "Alternating Inversion: Big Blue Circle + Small White Dot, Small Blue Circle + Big White Dot, Big Amber Square + Small White Dot... What is 4th?",
        "visual_svg": _seq5([
            '<circle cx="29" cy="39" r="18" fill="#38bdf8"/><circle cx="29" cy="39" r="5" fill="#ffffff"/>',
            '<circle cx="29" cy="39" r="9" fill="#38bdf8"/><circle cx="29" cy="39" r="17" fill="none" stroke="#ffffff" stroke-width="2"/>',
            '<rect x="11" y="21" width="36" height="36" fill="#f59e0b"/><circle cx="29" cy="39" r="5" fill="#ffffff"/>',
            '<rect x="20" y="30" width="18" height="18" fill="#f59e0b"/><rect x="11" y="21" width="36" height="36" fill="none" stroke="#ffffff" stroke-width="2"/>',
        ]),
        "options": [
            "Big Green Triangle + Small White Dot (next shape/color pair)",
            "Small Blue Circle + Big Blue Circle",
            "Blank Amber Square",
            "Two White Triangles"
        ],
        "correct_index": 0,
        "explanation": "Pairs cycle shape/color every 2 steps (Circle/Blue -> Square/Amber -> Triangle/Green) starting Big+Small dot."
    },
    {
        "q_type": "abstract",
        "question_text": "Count intersections: 1 cross (1 intersection), 2 parallel × 1 (2 intersections), 2 × 2 grid (4 intersections), 3 × 2 grid (6 intersections). How many intersections in a 3 × 3 grid?",
        "visual_svg": _pi_svg(
            '<line x1="35" y1="20" x2="35" y2="85" stroke="#38bdf8" stroke-width="2"/><line x1="15" y1="52" x2="55" y2="52" stroke="#38bdf8" stroke-width="2"/>'
            '<line x1="110" y1="20" x2="110" y2="85" stroke="#38bdf8" stroke-width="2"/><line x1="130" y1="20" x2="130" y2="85" stroke="#38bdf8" stroke-width="2"/><line x1="95" y1="52" x2="145" y2="52" stroke="#38bdf8" stroke-width="2"/>'
            '<line x1="195" y1="20" x2="195" y2="85" stroke="#38bdf8" stroke-width="2"/><line x1="215" y1="20" x2="215" y2="85" stroke="#38bdf8" stroke-width="2"/><line x1="180" y1="40" x2="230" y2="40" stroke="#38bdf8" stroke-width="2"/><line x1="180" y1="65" x2="230" y2="65" stroke="#38bdf8" stroke-width="2"/>'
            '<text x="300" y="58" text-anchor="middle" fill="#f59e0b" font-size="16" font-weight="bold">3×3 = ?</text>'
        ),
        "options": ["8", "9", "10", "12"],
        "correct_index": 1,
        "explanation": "3 vertical × 3 horizontal lines = 9 intersections."
    },
    {
        "q_type": "abstract",
        "question_text": "Half-turn rotation (180°) of the T-shape: Upright T → Inverted T → Upright T → Inverted T. What is 5th?",
        "visual_svg": _seq5([
            '<path d="M14,22 H44 M29,22 V56" stroke="#34d399" stroke-width="4"/>',
            '<path d="M14,56 H44 M29,22 V56" stroke="#34d399" stroke-width="4"/>',
            '<path d="M14,22 H44 M29,22 V56" stroke="#34d399" stroke-width="4"/>',
            '<path d="M14,56 H44 M29,22 V56" stroke="#34d399" stroke-width="4"/>',
        ]),
        "options": ["Upright T", "Inverted T", "Sideways T pointing right", "Cross (+)"],
        "correct_index": 0,
        "explanation": "Alternates Upright / Inverted; odd position 5 is Upright T."
    },
    {
        "q_type": "numerical",
        "question_text": "Find the next number in the series: 7, 10, 16, 25, 37, ?",
        "visual_svg": None,
        "options": ["49", "52", "55", "58"],
        "correct_index": 1,
        "explanation": "Differences increase by +3 each time (+3, +6, +9, +12, +15): 37 + 15 = 52."
    },
    {
        "q_type": "numerical",
        "question_text": "A ship reduces speed from 20 knots to 16 knots. What is the percentage decrease in speed?",
        "visual_svg": None,
        "options": ["15%", "20%", "25%", "4%"],
        "correct_index": 1,
        "explanation": "4 / 20 = 20% decrease."
    },
    {
        "q_type": "numerical",
        "question_text": "If 15% of a crew of 40 hold Tanker/Hazmat endorsements, how many do NOT?",
        "visual_svg": None,
        "options": ["6", "32", "34", "36"],
        "correct_index": 2,
        "explanation": "15% of 40 = 6. 40 - 6 = 34."
    },
    {
        "q_type": "numerical",
        "question_text": "Find the missing number: 120, 60, 20, 5, ?",
        "visual_svg": None,
        "options": ["0", "1", "2", "2.5"],
        "correct_index": 1,
        "explanation": "Divide by 2, then 3, then 4, then 5: 5 ÷ 5 = 1."
    },
    {
        "q_type": "numerical",
        "question_text": "Which fraction is LARGEST?",
        "visual_svg": None,
        "options": ["5/9", "7/12", "11/20", "4/7"],
        "correct_index": 1,
        "explanation": "5/9≈0.556, 7/12≈0.583 (largest), 11/20=0.55, 4/7≈0.571."
    },
    {
        "q_type": "verbal",
        "question_text": "SONAR is to SOUND as RADAR is to:",
        "visual_svg": None,
        "options": ["LIGHT", "RADIO WAVES", "WATER", "MAGNETISM"],
        "correct_index": 1,
        "explanation": "SONAR uses sound waves; RADAR uses radio waves."
    },
    {
        "q_type": "verbal",
        "question_text": "Choose the word most OPPOSITE in meaning to EXACERBATE:",
        "visual_svg": None,
        "options": ["WORSEN", "AMELIORATE", "AMPLIFY", "INTENSIFY"],
        "correct_index": 1,
        "explanation": "Exacerbate means make worse; ameliorate means improve."
    },
    {
        "q_type": "verbal",
        "question_text": "All dual-fuel ships carry LNG or methanol. Vessel Z carries neither LNG nor methanol. Therefore:",
        "visual_svg": None,
        "options": [
            "Vessel Z is a dual-fuel ship.",
            "Vessel Z is NOT a dual-fuel ship.",
            "Vessel Z is a container ship.",
            "Some dual-fuel ships carry MGO only."
        ],
        "correct_index": 1,
        "explanation": "Modus tollens: lacks necessary fuel -> not dual-fuel."
    },
    {
        "q_type": "verbal",
        "question_text": "COHESION is to UNITY as DISCORD is to:",
        "visual_svg": None,
        "options": ["HARMONY", "CONFLICT", "AGREEMENT", "DISCIPLINE"],
        "correct_index": 1,
        "explanation": "Synonym pairs: cohesion ↔ unity; discord ↔ conflict."
    },
    {
        "q_type": "verbal",
        "question_text": "Choose the word closest in meaning to DILIGENT:",
        "visual_svg": None,
        "options": ["NEGLIGENT", "ASSIDUOUS", "IMPULSIVE", "SUPERFICIAL"],
        "correct_index": 1,
        "explanation": "Diligent means careful, thorough, and assiduous."
    },
]
