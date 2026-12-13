"""65 Management-Level Container Ship Master CES questions across all 7 categories."""

CES_SEED_QUESTIONS = [
    # =========================================================================
    # Category 1: Navigation, Passage Planning, ECDIS/INS & COLREG (14 questions)
    # =========================================================================
    {
        "category": "Navigation, Passage Planning, ECDIS/INS & COLREG",
        "question_text": "On an ultra-large container vessel (ULCV) transiting a narrow fairway at night, the primary ECDIS fails completely and the backup ECDIS displays an ENC safety contour mismatch after a chart update. What is the Master's mandatory immediate action regarding passage execution?",
        "options": [
            "Verify the backup ECDIS safety depth/contour settings against the vessel's UKC calculation, cross-check with radar parallel indexing and visual bearings, and reduce speed or abort transit if safe navigation cannot be assured.",
            "Continue at full sea speed using AIS targets on the backup ECDIS until the ETO reboots the primary ECDIS.",
            "Switch the backup ECDIS to Base Display mode so all soundings and contours disappear and only coastline is shown.",
            "Rely solely on the autopilot track control system because the planned route waypoints remain stored in memory."
        ],
        "correct_index": 0,
        "reference": "SOLAS Ch. V Reg. 19 & Reg. 34; MSC.232(82) ECDIS Performance Standards",
        "explanation": "Under SOLAS Ch. V and STCW, when primary ECDIS fails, the OOW/Master must cross-check the backup ECDIS settings (safety contour/depth), use independent means of position fixing (radar PI, visual), and adjust speed or abort if situational awareness is compromised.",
        "trap_explanation": "Base Display strips critical isolated dangers and depth contours; AIS is never a primary navigation sensor; and Track Control without validated chart integrity risks grounding."
    },
    {
        "category": "Navigation, Passage Planning, ECDIS/INS & COLREG",
        "question_text": "Your 366m container ship (draft 14.5m) is overtaking a slower bulk carrier inside a Traffic Separation Scheme (TSS) lane. A fishing vessel engaged in trawling crosses from your starboard bow at close range. Which COLREG rule obligation applies to the fishing vessel relative to your vessel?",
        "options": [
            "Under Rule 10(i), a vessel engaged in fishing shall not impede the passage of any vessel following a traffic lane, though your vessel still retains obligations under Rules 8 and 17 to avoid collision.",
            "Under Rule 18(a), your container ship must always keep clear regardless of the TSS lane because fishing vessels have absolute priority.",
            "Under Rule 13, because you are overtaking the bulk carrier, you become the stand-on vessel against the fishing vessel.",
            "Under Rule 10(d), the fishing vessel is prohibited from entering the TSS separation zone and must sound five short blasts."
        ],
        "correct_index": 0,
        "reference": "COLREGs Rule 10(i), Rule 8(f), Rule 18",
        "explanation": "Rule 10(i) specifically states a vessel engaged in fishing shall not impede the passage of any vessel following a traffic lane. However, Rule 8(f) clarifies that 'not to impede' does not relieve the fishing vessel or the container ship from avoiding collision if risk develops.",
        "trap_explanation": "Rule 18 applies 'except where Rules 9, 10, and 13 otherwise require'; thus Rule 10(i) modifies general hierarchy, and overtaking (Rule 13) applies only between the overtaking and overtaken vessel—not a crossing vessel."
    },
    {
        "category": "Navigation, Passage Planning, ECDIS/INS & COLREG",
        "question_text": "During ECDIS passage planning from Rotterdam to Singapore, what is the critical distinction between 'Safety Depth' and 'Safety Contour' on an S-52/S-57 ENC display?",
        "options": [
            "Safety Contour draws the bold boundary separating navigable water from unsafe water (and triggers anti-grounding alarms), whereas Safety Depth highlights individual spot soundings shallower than the set value in bold black.",
            "Safety Depth triggers the Look-Ahead anti-grounding alarm, while Safety Contour only changes the color of anchorages.",
            "Both parameters perform identical functions and automatically adjust for dynamic squat and tidal height.",
            "Safety Contour sets the maximum air draft clearance under bridges, while Safety Depth sets UKC."
        ],
        "correct_index": 0,
        "reference": "IMO Resolution MSC.232(82) & IHO S-52 Presentation Library",
        "explanation": "The Safety Contour defines the blue/white navigable water boundary and drives look-ahead grounding alarms (if the exact value is unavailable on the ENC, ECDIS defaults to the next deeper contour). Safety Depth only controls bolding of spot soundings.",
        "trap_explanation": "ECDIS never automatically compensates contours for squat or tide unless real-time dynamic UKC overlays are integrated; confusing Safety Depth with Safety Contour causes false confidence when no intermediate contour exists."
    },
    {
        "category": "Navigation, Passage Planning, ECDIS/INS & COLREG",
        "question_text": "In restricted visibility (fog, visibility 0.3 NM), your container vessel detects a target on ARPA bearing 030° relative at 5.0 NM, CPA 0.2 NM, TCPA 14 minutes. Neither vessel can see the other visually. What action is required under COLREG Rule 19?",
        "options": [
            "Take avoiding action in ample time; if altering course, avoid an alteration to port for a vessel forward of the beam (other than one being overtaken) and avoid altering toward a vessel abeam or abaft the beam.",
            "Maintain course and speed because the target is on your starboard bow and may be a crossing vessel.",
            "Sound one prolonged blast followed by two short blasts while altering 15° to port to pass astern.",
            "Wait until CPA is less than 2.0 NM and call the target on VHF DSC to agree port-to-port passing."
        ],
        "correct_index": 0,
        "reference": "COLREGs Rule 19(d) & Rule 35",
        "explanation": "In restricted visibility when detecting by radar alone, there is no stand-on/give-way hierarchy (Rule 19). Both vessels must take timely avoiding action, avoiding port turns for targets forward of the beam.",
        "trap_explanation": "Stand-on/give-way (Rules 15 & 17) applies ONLY to vessels in sight of one another; VHF collision-avoidance agreements are discouraged by MCA/IMO notices; and 1 prolonged + 2 short is the fog signal for NUC/RAM/CBD/sailing/fishing/towing, not a power-driven vessel making way."
    },
    {
        "category": "Navigation, Passage Planning, ECDIS/INS & COLREG",
        "question_text": "When calculating dynamic Under Keel Clearance (UKC) for a 15,000 TEU container ship (block coefficient Cb ≈ 0.68) entering a shallow approach channel at 14 knots, which factor causes the largest increase in bow/stern sinkage?",
        "options": [
            "Vessel speed squared (V²) combined with channel blockage factor (narrow/confined channel effect), driving hydrodynamic squat.",
            "Barometric pressure drop of 10 hPa alone, which increases draft by 1.0 meter.",
            "Switching from high-sulfur fuel oil to MGO before entering ECA.",
            "A 2° list caused by windage on the container stacks."
        ],
        "correct_index": 0,
        "reference": "SOLAS Ch. V Reg. 34; PIANC / Barrass Squat Formulae",
        "explanation": "Hydrodynamic squat increases roughly with the square of vessel speed (V²) and intensifies sharply in confined channels (high blockage factor S = As/Ac). Reducing speed is the single fastest operational lever to increase UKC.",
        "trap_explanation": "A 10 hPa pressure drop raises sea level (~10 cm inverted barometer effect), not 1.0 m draft sinkage; fuel density differences are minor compared to V² squat at 14 knots."
    },
    {
        "category": "Navigation, Passage Planning, ECDIS/INS & COLREG",
        "question_text": "On an Integrated Navigation System (INS), a 'Sensor Integrity Alert' warns of a 2.5° discrepancy between Gyrocompass No. 1 and the Transmitting Heading Device (THD / Satellite Compass). What is the Master's correct bridge team action?",
        "options": [
            "Cross-check both against the magnetic compass (applying variation and deviation) and radar head-up/celestial azimuth to identify the faulty heading source before trusting ECDIS/ARPA vectors.",
            "Silence the alert and select 'Auto-Switch' so the INS alternates between both sensors.",
            "Disable the magnetic compass comparison check in the INS alert menu.",
            "Continue using ARPA true vectors because ARPA speed over ground does not depend on heading."
        ],
        "correct_index": 0,
        "reference": "IMO Resolution MSC.252(83) INS Performance Standards; STCW Ch. VIII",
        "explanation": "Heading error corrupts true radar vectors, AIS overlay, ECDIS heading line, and track control. Comparing against the independent magnetic compass and visual/radar bearings isolates the defective sensor.",
        "trap_explanation": "ARPA true-motion vectors and sea-stabilized displays depend directly on gyro heading; auto-switching without verifying which sensor failed can lock onto the corrupted feed."
    },
    {
        "category": "Navigation, Passage Planning, ECDIS/INS & COLREG",
        "question_text": "During berthing preparation on a 13,000 TEU container ship with a high container deck profile in 28-knot beam winds, the Master conducts the Master-Pilot Exchange (MPX). Which item is mandatory under IMO Resolution A.960(23) and bridge best practice?",
        "options": [
            "Confirming vessel maneuvering characteristics, windage area/leeway, tug allocation & bollard pull, minimum UKC, abort points, and agreeing the berth-to-berth passage plan before assuming pilotage.",
            "Handing over full legal command and responsibility for vessel safety to the Pilot once he steps onto the bridge.",
            "Signing the Pilot Card only after the first mooring line is ashore.",
            "Allowing the Pilot to alter the ECDIS safety contour without informing the OOW."
        ],
        "correct_index": 0,
        "reference": "IMO Resolution A.960(23); STCW Code A-VIII/2 Part 4-1",
        "explanation": "The Master remains legally responsible for the safety of the ship at all times (except Panama Canal special regime). The MPX must verify maneuvering limits, windage, tug power, UKC, and abort points prior to critical maneuvers.",
        "trap_explanation": "A Pilot acts as an advisor with local knowledge; the Master never surrenders command responsibility, and the Pilot Card must be exchanged before pilotage commences."
    },
    {
        "category": "Navigation, Passage Planning, ECDIS/INS & COLREG",
        "question_text": "Under COLREGs, a container vessel constrained by her draft (CBD) in a narrow channel displays three all-round red lights vertically. Another power-driven vessel approaches on a crossing course from starboard. What does Rule 18(d) require?",
        "options": [
            "Any vessel other than a NUC or RAM vessel shall, if the circumstances of the case admit, avoid impeding the safe passage of a vessel constrained by her draft.",
            "The CBD vessel has absolute right of way and may maintain full speed regardless of collision risk.",
            "Three vertical red lights indicate a vessel not under command and unable to use engines.",
            "Rule 15 (crossing) overrides Rule 18(d) whenever both vessels are power-driven."
        ],
        "correct_index": 0,
        "reference": "COLREGs Rule 18(d), Rule 28, Rule 8(f)",
        "explanation": "Rule 18(d) requires other vessels (except NUC/RAM) to avoid impeding a CBD vessel if circumstances permit, and the CBD vessel must navigate with particular caution having full regard to her special condition.",
        "trap_explanation": "NUC exhibits two all-round red lights, not three; CBD never confers absolute immunity from Rule 8/17 collision avoidance duties."
    },
    {
        "category": "Navigation, Passage Planning, ECDIS/INS & COLREG",
        "question_text": "Which statement accurately describes the four mandatory stages of Passage Planning under IMO Resolution A.893(21) and SOLAS Ch. V Reg. 34?",
        "options": [
            "Appraisal, Planning, Execution, and Monitoring — berth to berth, approved by the Master prior to sailing.",
            "Chart Correction, Route Plotting, Pilotage, and Logbook Entry — port limits to sea buoy only.",
            "Appraisal, Weather Routing, Bunkering, and Noon Reporting.",
            "Waypoints Entry, ECDIS Validation, AIS Broadcast, and Port Arrival."
        ],
        "correct_index": 0,
        "reference": "SOLAS Ch. V Reg. 34; IMO Resolution A.893(21)",
        "explanation": "IMO Res. A.893(21) mandates four sequential stages—Appraisal, Planning, Execution, and Monitoring—covering the entire voyage from berth to berth.",
        "trap_explanation": "Planning only from pilot station to pilot station is a classic PSC/vetting deficiency; berth-to-berth planning is mandatory."
    },
    {
        "category": "Navigation, Passage Planning, ECDIS/INS & COLREG",
        "question_text": "Your ECDIS displays an 'Overscale' warning (vertical hatching / overscale pattern) on the active route monitor during coastal transit. What does this indicate?",
        "options": [
            "The user has zoomed in beyond the compilation scale of the underlying ENC cell, creating a false impression of positional precision relative to chart features.",
            "The vessel's draft exceeds the maximum certified depth of the berth.",
            "The GPS receiver has switched from DGPS to GLONASS.",
            "The ENC permit has expired and the chart is locked."
        ],
        "correct_index": 0,
        "reference": "IHO S-52 / IMO MSC.232(82) ECDIS Display Standards",
        "explanation": "Zooming in past the ENC's compilation scale triggers an overscale indication because chart objects were surveyed at coarser scale; hazard locations may have significant positional uncertainty.",
        "trap_explanation": "Overscale does not indicate an expired permit or draft breach; treating an overscaled 1:300,000 coastal chart like a 1:10,000 harbor chart leads to groundings."
    },
    {
        "category": "Navigation, Passage Planning, ECDIS/INS & COLREG",
        "question_text": "While transiting an area with suspected GNSS spoofing (sudden 18 NM position jump on GPS, AIS targets displaced, ECDIS track alarm), what is the Master's immediate bridge procedure?",
        "options": [
            "Deselect corrupted GNSS from ECDIS/INS, switch positioning to Dead Reckoning / manual radar & visual fixing (EP), inform the bridge team/Company/NAVTEX coordinator, and log all discrepancies.",
            "Power cycle the ECDIS monitors and switch AIS to silent mode until GPS stabilizes.",
            "Follow the ECDIS autopilot Track Control line because the Kalman filter will auto-correct spoofing.",
            "Adjust the GPS datum from WGS-84 to local chart datum."
        ],
        "correct_index": 0,
        "reference": "SOLAS Ch. V Reg. 19; IMO MSC.1/Circ.1604 / STCW Bridge Procedures",
        "explanation": "Spoofed GNSS corrupts ECDIS, radar stabilization, AIS, and track control. Switching to independent manual/radar fixing and isolating the spoofed GNSS source prevents heading/track runoffs.",
        "trap_explanation": "Track Control fed by spoofed GNSS will steer the ship onto shoals; changing datum does not fix spoofing."
    },
    {
        "category": "Navigation, Passage Planning, ECDIS/INS & COLREG",
        "question_text": "Under COLREG Rule 19(e), upon hearing apparently forward of her beam the fog signal of another vessel whose position is not ascertained, what is the mandatory action?",
        "options": [
            "Reduce speed to the minimum at which she can be kept on her course, and if necessary take all way off and in any event navigate with extreme caution until danger of collision is over.",
            "Increase speed to clear the fog bank quickly before closing range.",
            "Alter course 30° to starboard immediately even without radar detection.",
            "Sound five short and rapid blasts to warn the approaching vessel."
        ],
        "correct_index": 0,
        "reference": "COLREGs Rule 19(e)",
        "explanation": "Rule 19(e) requires reducing to minimum steerageway (or taking all way off) when a fog signal is heard forward of the beam and collision risk cannot be ruled out.",
        "trap_explanation": "Five short blasts (Rule 34(d)) is ONLY for vessels in sight of one another; blind 30° turns without radar contact can turn you directly into the unseen vessel."
    },
    {
        "category": "Navigation, Passage Planning, ECDIS/INS & COLREG",
        "question_text": "On an S-band ARPA radar in heavy tropical rain clutter, which combination best restores small target detection without suppressing weak buoys?",
        "options": [
            "Switch to S-band (3 GHz) over X-band, apply moderate Rain Clutter (FTC) and Gain just showing light speckle, and avoid excessive Sea Clutter (STC) at long range.",
            "Turn Rain Clutter and Sea Clutter to maximum and reduce Gain until the screen is completely black.",
            "Switch exclusively to X-band (9 GHz) short pulse with high STC.",
            "Activate AIS-only overlay and turn off raw radar video."
        ],
        "correct_index": 0,
        "reference": "IMO Resolution MSC.192(79) Radar Performance Standards",
        "explanation": "S-band (10 cm wavelength) suffers far less rain attenuation than X-band (3 cm). Moderate FTC with proper gain preserves weak echoes, whereas maxing clutter/turning down gain wipes out real targets.",
        "trap_explanation": "X-band gives sharper bearing discrimination in clear weather but suffers severe rain attenuation; over-suppressing clutter hides small craft and buoys."
    },
    {
        "category": "Navigation, Passage Planning, ECDIS/INS & COLREG",
        "question_text": "When conducting an ECDIS Route Validation Check prior to departure, which check item will NOT be caught automatically by the ECDIS 'Check Route' function?",
        "options": [
            "Temporary T&P notices or local port verbal restrictions not yet encoded in AIO/ENC, plus dynamic squat/tidal window timing and visual radar clearing bearings.",
            "Crossing the configured Safety Contour along a route leg.",
            "Entering a charted Traffic Separation Scheme or Prohibited Area.",
            "Crossing an isolated underwater wreck shallower than the safety contour."
        ],
        "correct_index": 0,
        "reference": "OCIMF / ICS Bridge Procedures Guide; IMO MSC.232(82)",
        "explanation": "ECDIS automatic route check only tests geometric legs against encoded ENC objects and user safety parameters. Dynamic UKC timing, unencoded local notices, and human clearing bearings require manual verification.",
        "trap_explanation": "Relying solely on the 'No Dangers Found' pop-up without checking T&P NMs, Navarea warnings, and tidal windows is a major human-factors trap."
    },

    # =========================================================================
    # Category 2: Container Stowage, Lashing, CSM & Cargo Securing (10 questions)
    # =========================================================================
    {
        "category": "Container Stowage, Lashing, CSM & Cargo Securing",
        "question_text": "During loading in Yantian, the terminal proposes stowing a 40-ft container of 31.2 MT on deck Tier 86, while the Cargo Securing Manual (CSM) specifies maximum stack weight limits and lashing forces. What governs whether this stowage is legal and safe?",
        "options": [
            "Both the vessel's approved Cargo Securing Manual (CSM) stack weight limits, permissible vertical weight distribution, and lashing software (Class-approved) acceleration limits must be satisfied without exceeding Safe Working Load (SWL) of twistlocks, lashing rods, or turnbuckles.",
            "Only the ISO 1161 corner casting rating (30.48 MT) matters; if the box passes terminal crane weighing, it may be loaded anywhere.",
            "Deck tier weight limits can be exceeded by 10% provided double-lashing rods are attached to the bottom tier.",
            "The terminal planner's EDI BAPLIE file automatically overrides the vessel's CSM."
        ],
        "correct_index": 0,
        "reference": "SOLAS Ch. VI Reg. 5; IMO CSS Code & MSC.1/Circ.1353/Rev.2",
        "explanation": "Under SOLAS Ch. VI Reg. 5, cargo must be loaded, stowed, and secured strictly in accordance with the Flag-approved CSM. Exceeding stack weights or lashing SWL induces twistlock failure, stack collapse, and parametric loss.",
        "trap_explanation": "Never assume a BAPLIE file is pre-validated against your ship's Class lashing computer, and double lashing does not raise hatch-cover or stack structural limits."
    },
    {
        "category": "Container Stowage, Lashing, CSM & Cargo Securing",
        "question_text": "Your 14,000 TEU container vessel (LBP = 350m, GM = 3.2m, natural roll period T_phi ≈ 22 seconds) encounters head seas with wave encounter period T_e ≈ 11 seconds and wavelength roughly equal to ship length. Suddenly roll angles build rapidly from 5° to 28°. What phenomenon is occurring and what is the primary corrective action?",
        "options": [
            "Parametric rolling (T_e ≈ T_phi / 2 in head/following seas with λ ≈ LBP); immediately alter course off head/following seas and change speed to break the 2:1 encounter-period resonance.",
            "Synchronous rolling in beam seas (T_e ≈ T_phi); increase speed directly into the waves.",
            "Broaching-to; apply hard rudder toward the wave crest and increase to full sea speed.",
            "Free surface instability; immediately empty all double-bottom ballast tanks."
        ],
        "correct_index": 0,
        "reference": "IMO MSC.1/Circ.1228 Revised Guidance for Avoiding Dangerous Situations in Adverse Weather",
        "explanation": "Parametric rolling occurs predominantly in container ships (flared bow, flat transom) when wavelength ≈ ship length and wave encounter period T_e is roughly half the natural roll period (T_phi / 2). Altering course/speed shifts T_e out of the instability zone.",
        "trap_explanation": "Synchronous rolling occurs when T_e ≈ T_phi (1:1), usually in beam seas; emptying DB ballast reduces GM and worsens stability/structural stresses."
    },
    {
        "category": "Container Stowage, Lashing, CSM & Cargo Securing",
        "question_text": "What is the critical structural hazard of 'reverse weight stratification' (heavy containers stowed above light containers in an on-deck stack) during heavy rolling?",
        "options": [
            "Excessive racking, tension, and compression forces on lower-tier corner posts and twistlocks, causing twistlock shear/pull-out or lower-tier collapse even if total stack weight is below maximum.",
            "Improved Metacentric Height (GM) because weight is higher, making rolling gentler.",
            "Zero effect on lashing forces as long as lashing rods are tightened on Tier 1.",
            "Only reefer containers are affected by vertical weight distribution."
        ],
        "correct_index": 0,
        "reference": "IMO CSS Code Annex 14; Ship's Cargo Securing Manual (CSM)",
        "explanation": "High center of gravity within a container stack amplifies transverse acceleration moments on bottom tiers and lashing gear. Even within total stack weight, heavy-over-light triggers catastrophic corner-post buckling and twistlock failure.",
        "trap_explanation": "Raising weights reduces GM (never improves it safely here) and lashing rods only restrain lower tiers—upper-tier heavy boxes leverage the stack beyond SWL."
    },
    {
        "category": "Container Stowage, Lashing, CSM & Cargo Securing",
        "question_text": "A 40-ft High-Cube container loaded with steel coils (28 MT) is stowed in a 40-ft bay fitted with semi-automatic twistlocks (SATLs). During inspection, the Chief Officer finds two SATLs with bent locking cones and missing shear pins. What must be done?",
        "options": [
            "Reject and quarantine the defective SATLs immediately, replace with certified spares matching the CSM type (same locking direction), and log the incident in the Lashing Gear Register.",
            "Use them on the uppermost tier only where forces are lower.",
            "Weld the damaged cones temporarily at sea after departure.",
            "Leave two corners unlocked on the leeward side because the steel coils are heavy enough to hold down the box."
        ],
        "correct_index": 0,
        "reference": "SOLAS Ch. VI Reg. 5; CSM Inspection & Maintenance Chapter",
        "explanation": "Damaged twistlocks lose certified Breaking Load / SWL and can mix left/right locking directions if mismatched spares are used. Defective gear must be quarantined and replaced with identical certified gear.",
        "trap_explanation": "Mixing left-hand and right-hand twistlocks or leaving corners unsecured causes progressive stack unzipping in moderate seas."
    },
    {
        "category": "Container Stowage, Lashing, CSM & Cargo Securing",
        "question_text": "Which statement correctly describes 'Verified Gross Mass' (VGM) under SOLAS Ch. VI Reg. 2 amendments?",
        "options": [
            "A packed container shall not be loaded onto a ship unless its VGM (obtained by Method 1 weighing or Method 2 certified summation) has been verified and communicated by the shipper sufficiently in advance for stowage planning.",
            "VGM applies only to IMDG Dangerous Goods containers, not general FAK boxes.",
            "The Master is required to weigh every container individually using shipboard cranes before departure.",
            "If VGM is missing, the Master may estimate weight from the Bill of Lading plus 2.2 MT tare."
        ],
        "correct_index": 0,
        "reference": "SOLAS Ch. VI Reg. 2 (MSC.380(94)); MSC.1/Circ.1475",
        "explanation": "SOLAS VI/2 strictly prohibits loading any packed container without a shipper-provided VGM via Method 1 (calibrated weighbridge) or Method 2 (certified calculation of contents + dunnage + tare).",
        "trap_explanation": "No VGM = No Load. Estimating from B/L weights undermines stability, stack weight, and bending moment calculations."
    },
    {
        "category": "Container Stowage, Lashing, CSM & Cargo Securing",
        "question_text": "Why do container ships with lashing bridges allow higher deck stacks compared to older vessels without lashing bridges?",
        "options": [
            "Lashing bridges provide rigid elevated attachment points (Tier 2/3) so external lashing rods restrain higher tiers directly, reducing racking and corner-post tension.",
            "Lashing bridges eliminate the need for twistlocks between Tiers 1 through 4.",
            "Lashing bridges automatically adjust turnbuckle tension via hydraulic pistons.",
            "Lashing bridges reduce vessel windage area by 30%."
        ],
        "correct_index": 0,
        "reference": "Class Rules for Container Securing / IMO CSS Code",
        "explanation": "By raising the lashing point to Tier 2 or Tier 3, lashing rods bridge higher stacks at optimal angles, cutting transverse racking deformation and twistlock uplift.",
        "trap_explanation": "Twistlocks are still mandatory at all tiers (unless fully automatic cell guides extend above deck), and turnbuckles still require manual crew tensioning checks."
    },
    {
        "category": "Container Stowage, Lashing, CSM & Cargo Securing",
        "question_text": "An out-of-gauge (OOG) flat-rack container carrying a 42 MT transformer is stowed on deck across two slots. What special securing verification is required before sailing?",
        "options": [
            "Verify cargo is lashed directly to the flat-rack's certified lashing D-rings per CSS Code Annex 13 accelerations, check point-loading on hatch covers, and confirm non-standard lashing calculations in the CSM.",
            "Stow it on top of Tier 5 dry containers to keep it away from sea spray.",
            "Rely solely on the flat-rack's friction pads without wire/chain lashings.",
            "Ensure the transformer is unplugged from reefer sockets."
        ],
        "correct_index": 0,
        "reference": "IMO CSS Code Annex 13; SOLAS Ch. VI Reg. 5",
        "explanation": "OOG non-standardized cargo on flat-racks requires explicit acceleration-force securing checks (transverse, longitudinal, vertical tipping/sliding) and hatch cover point-load verification.",
        "trap_explanation": "Friction alone never restrains heavy OOG cargo under 0.5g–0.8g transverse accelerations; OOG cannot be overstowed on top of standard containers."
    },
    {
        "category": "Container Stowage, Lashing, CSM & Cargo Securing",
        "question_text": "During a North Pacific winter crossing, the Chief Officer reports that several external turnbuckles on Bay 22 have backed off due to hull flexing and vibration. What is the safest protocol for re-tightening lashings at sea?",
        "options": [
            "Conduct a formal Risk Assessment / Permit to Work, alter course/speed to minimize vessel motion and shipping seas, deploy teams in daylight with harnesses/radios, and keep the bridge continuously monitoring weather and waves.",
            "Send deck cadets out during night watches at full speed to tighten all bays quickly.",
            "Leave loose turnbuckles until the next port because going on deck at sea is always illegal.",
            "Tighten only the windward side while leaving the leeward side slack."
        ],
        "correct_index": 0,
        "reference": "Code of Safe Working Practices for Merchant Seafarers (COSWP); ISM Code",
        "explanation": "Heavy-weather lashing checks are critical to prevent stack collapse, but deck access requires strict risk assessment, altering course/speed for a lee/calm deck, daylight, PPE, and bridge supervision.",
        "trap_explanation": "Leaving lashings slack invites stack collapse; working on deck in heavy weather without altering course/speed risks crew overboard fatalities."
    },
    {
        "category": "Container Stowage, Lashing, CSM & Cargo Securing",
        "question_text": "When loading live reefer containers on deck, what critical check must be integrated into the ship's stowage and monitoring routine?",
        "options": [
            "Verify ventilation clearance around condenser units, confirm power-load distribution against auxiliary generator capacity, verify temperature/humidity setpoints against the Reefer Manifest, and ensure daily physical/remote checks.",
            "Stow all reefers inside unventilated closed holds without cooling water.",
            "Switch reefer breakers off during pilotage to save bunker fuel.",
            "Stow Class 1 explosives directly adjacent to reefer power sockets."
        ],
        "correct_index": 0,
        "reference": "CSM / Carrier Reefer Manual; IMDG Code 7.1.4 (Ignition Sources)",
        "explanation": "Reefer containers require heat dissipation (ventilation or hold cooling water), balanced electrical phase load, exact manifest temperature verification, and separation from flammable IMDG vapors.",
        "trap_explanation": "Air-cooled reefers in unventilated holds overheat and trip; non-explosion-proof reefer plugs are ignition sources restricted near flammable dangerous goods."
    },
    {
        "category": "Container Stowage, Lashing, CSM & Cargo Securing",
        "question_text": "Which structural damage in a container bay cell guide poses an immediate risk of container jamming or structural failure during rough-weather transit?",
        "options": [
            "Deformed or sheared cell-guide entry horns or bent vertical guide angles that prevent full seating of corner castings and transfer transverse loads unequally.",
            "Minor flaking of anti-corrosive paint on the upper hatch coaming.",
            "A slightly faded bay number stencil on the lashing bridge.",
            "Dust accumulation inside the cargo hold bilge hatbox."
        ],
        "correct_index": 0,
        "reference": "Class Survey Guidelines; ISM Planned Maintenance System (PMS)",
        "explanation": "Under-deck containers rely on cell guides instead of twistlocks to transfer lateral forces to ship structure; deformed guides can jam boxes or overload adjacent frames.",
        "trap_explanation": "Under-deck cells typically have no twistlocks; ignoring bent cell guides can wedge a 30-ton container mid-bay or cause hull/guide fracture."
    },

    # =========================================================================
    # Category 3: IMDG Code (8 questions)
    # =========================================================================
    {
        "category": "IMDG Code",
        "question_text": "Under the IMDG Code, a container of Class 4.2 (Spontaneously Combustible) and a container of Class 5.1 (Oxidizing Substances) require Segregation Category '2 — Separated from' when carried on deck. What is the minimum separation distance on deck?",
        "options": [
            "At least one container space horizontally: minimum 6 m fore-and-aft or minimum 2.4 m (one container width) athwartships.",
            "At least 3 meters (one container space) athwartships only; fore-and-aft may touch.",
            "At least 12 meters horizontally and not in the same vertical hold.",
            "At least 24 meters longitudinally with an intervening bulkhead."
        ],
        "correct_index": 0,
        "reference": "IMDG Code Part 7, Ch. 7.2.4 & Table 7.2.4 (Segregation on Deck)",
        "explanation": "For closed containers on deck under IMDG Code Table 7.2.4: Category 1 ('Away from') has no horizontal restriction; Category 2 ('Separated from') requires one container space (min 6 m fore-and-aft, min 2.4 m athwartships).",
        "trap_explanation": "12m applies to Category 3 ('Separated by a complete compartment or hold'), and 24m applies to Category 4 ('Separated longitudinally by an intervening complete compartment or hold')."
    },
    {
        "category": "IMDG Code",
        "question_text": "During sea transit, smoke and pungent chlorine-like fumes issue from a closed 40-ft container stowed on deck Bay 18, declared as 'Plastic Pellets' (non-DG), adjacent to an IMDG Class 3 container. What is the Master's safest initial fire/hazmat response?",
        "options": [
            "Assume misdeclared dangerous goods (e.g., calcium hypochlorite / lithium batteries), sound general emergency alarm, keep crew upwind in SCBA, boundary-cool adjacent containers with water spray, consult EmS/MFAG, and DO NOT immediately open the container doors.",
            "Order the Bosun to pry open the container doors immediately without SCBA to inspect the smoke source.",
            "Jettison the container overboard using the ship's provision crane while underway.",
            "Shut down all fire pumps to prevent water damage to neighboring FAK containers."
        ],
        "correct_index": 0,
        "reference": "SOLAS Ch. II-2; IMDG Code EmS Guide; CINS Guidelines for Container Fires",
        "explanation": "Opening doors introduces oxygen causing flashover/backdraft and exposes crew to toxic fumes. Boundary cooling, upwind approach with full SCBA/chemical suits, and EmS assessment are mandatory before specialized piercing/flooding.",
        "trap_explanation": "Opening container doors on a smoldering box is a leading cause of container-ship crew fatalities; shipboard provision cranes cannot lift 25–30 MT containers."
    },
    {
        "category": "IMDG Code",
        "question_text": "What does an Emergency Schedule (EmS) code such as 'F-A, S-Q' on a Dangerous Goods Manifest tell the Master?",
        "options": [
            "Fire Schedule A (General Fire — water spray/fog) and Spillage Schedule Q (Oxidizing substances / peroxides — specific spill containment and flush guidance).",
            "Foam-only firefighting and Stowage Quality tier.",
            "Flashpoint Above 60°C and Ship Quarantine required.",
            "Fixed CO2 prohibited and Salvage Quote required."
        ],
        "correct_index": 0,
        "reference": "IMDG Code Supplement — EmS Guide (MSC.1/Circ.1588)",
        "explanation": "EmS codes consist of 'F-' (Fire Schedule, e.g., F-A to F-J) and 'S-' (Spillage Schedule, e.g., S-A to S-Z), guiding firefighting media, exclusion zones, and spill action.",
        "trap_explanation": "Confusing EmS codes with Flashpoint or MFAG table numbers delays selecting the right extinguishing medium (especially for water-reactive Class 4.3)."
    },
    {
        "category": "IMDG Code",
        "question_text": "Under SOLAS Ch. II-2 Reg. 19 and the IMDG Code, where may a container carrying Class 1.1 Explosives (other than 1.4S) or Class 2.1 Flammable Gases normally be stowed on a container ship?",
        "options": [
            "Strictly in compliance with the ship's Document of Compliance (DoC) for Carriage of Dangerous Goods, typically 'On Deck Only' (or only in holds certified with explosion-proof ventilation, bilge isolation, and water-spray/CO2 per DoC).",
            "Anywhere in Hold 1 regardless of the ship's Document of Compliance.",
            "Directly above the accommodation engine casing to protect from sea spray.",
            "Next to reefer containers plugged into live 440V non-Ex sockets."
        ],
        "correct_index": 0,
        "reference": "SOLAS Ch. II-2 Reg. 19; IMDG Code Part 7.1",
        "explanation": "No DG may be loaded unless that specific class and stowage location (on deck / under deck) is authorized on the vessel's Flag-issued Document of Compliance (SOLAS II-2/19), and protected from ignition sources and living quarters.",
        "trap_explanation": "Having IMDG stickers on a box does not permit under-deck stowage unless the cargo space meets II-2/19 structural/electrical/ventilation specs listed on the DoC."
    },
    {
        "category": "IMDG Code",
        "question_text": "A shipper presents a Multimodal Dangerous Goods Form (MDGF) missing the Container Packing Certificate (CPC) signature for a Class 3 Flammable Liquid container. What must the Master do?",
        "options": [
            "Refuse loading of the container until a validly signed Container/Vehicle Packing Certificate confirming proper blocking, bracing, placarding, and segregation inside the box is received.",
            "Accept the container and ask the Chief Officer to sign the CPC on the shipper's behalf.",
            "Load the container on deck and request the CPC by email after sailing.",
            "Downgrade the cargo to Limited Quantity on the ship's manifest."
        ],
        "correct_index": 0,
        "reference": "IMDG Code Ch. 5.4.2 (Container/Vehicle Packing Certificate)",
        "explanation": "Under IMDG Code 5.4.2, a container packed with dangerous goods MUST NOT be accepted for carriage unless accompanied by a signed Container Packing Certificate.",
        "trap_explanation": "The ship's crew cannot sign the CPC because they did not pack or inspect the interior of the sealed container; sailing without it violates SOLAS Ch. VII."
    },
    {
        "category": "IMDG Code",
        "question_text": "You are reviewing stowage for UN 1428 (Sodium, Class 4.3 — Substances which in contact with water emit flammable gases). Which cargo hold / firefighting consideration is paramount?",
        "options": [
            "NEVER use water or water-based foam on a Class 4.3 fire (generates explosive hydrogen gas); stow away from water sources/sprinklers and follow the specific dry-agent / boundary cooling guidance in EmS F-G / S-N.",
            "Stow directly under the cargo hold deluge sprinkler nozzle for maximum cooling.",
            "Drench the container internally with seawater fire hoses at the first sign of heat.",
            "Stow inside the forepeak ballast tank."
        ],
        "correct_index": 0,
        "reference": "IMDG Code Part 2.4 & EmS Schedule F-G (Water-Reactive Substances)",
        "explanation": "Class 4.3 reacts violently with water releasing flammable/explosive hydrogen gas. EmS F-G prohibits water on the cargo itself and prescribes dry powder/inerting or controlled isolation.",
        "trap_explanation": "Applying standard F-A water firefighting to Class 4.3 triggers severe hydrogen explosions."
    },
    {
        "category": "IMDG Code",
        "question_text": "Which stowage restriction applies to UN 3480 (Lithium Ion Batteries, Class 9) and similar thermal-runaway cargoes under modern container carrier / IMO best practices?",
        "options": [
            "Stow away from heat sources (e.g., heated bunker tanks, engine room bulkheads) and living quarters, preferably in accessible on-deck or monitored bays where boundary cooling and early thermal detection are feasible.",
            "Stow directly against the heated HFO settling tank bulkhead to maintain constant temperature.",
            "Because it is Class 9, no thermal or heat-source separation is ever needed.",
            "Discharge all batteries to 0% inside the container prior to sea passage."
        ],
        "correct_index": 0,
        "reference": "IMDG Code Ch. 7.1.4 & Special Provisions; CINS/TT Club Lithium Battery Guidance",
        "explanation": "Lithium-ion thermal runaway produces toxic, flammable off-gassing and self-sustaining oxygen-independent heat. Keeping away from heated bulkheads and accessible for cooling is critical.",
        "trap_explanation": "Class 9 ('Miscellaneous') still carries severe thermal runaway and explosion hazards; stowing near heated fuel tanks accelerates self-heating."
    },
    {
        "category": "IMDG Code",
        "question_text": "An IMDG container is lost overboard in heavy weather 45 NM off a coastal state. What is the Master's mandatory reporting duty?",
        "options": [
            "Immediately report the loss (UN number, quantity, position, weather, Marine Pollutant status) to the nearest coastal state by the fastest telecommunications channels per SOLAS Ch. VII Reg. 6 and MARPOL Protocol I.",
            "Wait until arrival at the next discharge port to notify the port agent privately.",
            "Report only if the container is Class 1 Explosives; all other classes are commercial matters.",
            "Delete the container from the Dangerous Goods Manifest to simplify Customs clearance."
        ],
        "correct_index": 0,
        "reference": "SOLAS Ch. VII Reg. 6 & Reg. 7-4; MARPOL Protocol I; IMO Res. A.851(20)",
        "explanation": "Loss or likely loss of packaged dangerous goods / marine pollutants overboard triggers mandatory immediate reporting to the nearest coastal state (with follow-up to Flag/Company).",
        "trap_explanation": "Delaying until port arrival breaches international law and endangers coastal navigation and salvage/pollution response."
    },

    # =========================================================================
    # Category 4: Ship Stability, Trim, Stress, GM, Free Surface & Ballast Water (9 questions)
    # =========================================================================
    {
        "category": "Ship Stability, Trim, Stress, GM, Free Surface & Ballast Water",
        "question_text": "On a 10,000 TEU container vessel, you have two wide double-bottom ballast tanks slack (partially filled) while conducting ballast exchange at sea. How does the Free Surface Effect (FSE) affect the vessel's transverse stability?",
        "options": [
            "It creates a virtual rise in the center of gravity (G), reducing fluid Metacentric Height (GM_fluid = GM_solid - FSC), proportional to the tank surface's transverse moment of inertia (i = l × b³ / 12).",
            "It lowers the center of gravity because water settles to the bottom of the tank, increasing GM.",
            "FSE depends only on the depth of water in the tank, not the tank's breadth.",
            "FSE affects longitudinal trim only and has zero impact on transverse heel."
        ],
        "correct_index": 0,
        "reference": "IMO 2008 Intact Stability Code (MSC.267(85)) Part A & B",
        "explanation": "Free Surface Correction (FSC = Σ(ρ_tank × i) / Δ) reduces effective GM. Because moment of inertia 'i' scales with breadth cubed (b³), wide slack tanks severely degrade stability.",
        "trap_explanation": "The volume of water in a slack tank doesn't eliminate FSE—even 5% or 95% depth produces the full width-cubed free surface moment."
    },
    {
        "category": "Ship Stability, Trim, Stress, GM, Free Surface & Ballast Water",
        "question_text": "During loading, your container ship exhibits a small negative initial GM (-0.08m) and rests at an Angle of Loll of 6° to port. The Chief Officer suggests filling a starboard double-bottom ballast tank immediately to upright the ship. Why is this dangerous?",
        "options": [
            "Filling the opposite (starboard) tank introduces extra free surface initially and can cause the ship to violently flop over to a larger angle of loll on the starboard side, risking capsizing or stack collapse. You must first press up/fill low centerline or port-side low tanks / lower weights to restore positive GM.",
            "It is completely safe and standard practice to fill the high-side tank first.",
            "Angle of loll is identical to list from off-center cargo, so high-side ballasting always uprights smoothly.",
            "Opening cross-flooding valves between wing tanks immediately restores positive GM."
        ],
        "correct_index": 0,
        "reference": "IMO 2008 IS Code; Admiralty Manual of Seamanship / Ship Stability for Masters",
        "explanation": "At an angle of loll (negative GM), the ship is in unstable equilibrium upright. Ballasting the high side shifts weight while keeping FSE active, throwing the vessel across upright to a violent loll on the other side.",
        "trap_explanation": "Confusing Angle of Loll (negative GM) with off-center List (positive GM) is a classic fatal stability error."
    },
    {
        "category": "Ship Stability, Trim, Stress, GM, Free Surface & Ballast Water",
        "question_text": "What is the primary longitudinal hull girder stress risk on a Panamax/Post-Panamax container ship when heavy containers are concentrated at the forward and aft ends while midship bays are lightly loaded or empty?",
        "options": [
            "Excessive Hogging Bending Moment (deck in tension, bottom shell in compression), potentially exceeding permissible Still Water Bending Moment (SWBM) limits.",
            "Excessive Sagging Bending Moment (deck in compression, bottom shell in tension).",
            "Torsional moment reduction to zero.",
            "Increased reserve buoyancy amidships."
        ],
        "correct_index": 0,
        "reference": "SOLAS Ch. XII / Ch. II-1; Class Loading Computer Manual",
        "explanation": "Heavy ends + light midships creates buoyancy surplus amidships and weight surplus at ends = Hogging (deck stretched in tension). Container ships have large deck openings, making high tensile deck/hatch-coaming stress critical.",
        "trap_explanation": "Heavy midships + empty ends causes Sagging; container ships are characteristically prone to Hogging and Torsional stresses."
    },
    {
        "category": "Ship Stability, Trim, Stress, GM, Free Surface & Ballast Water",
        "question_text": "Under the 2008 Intact Stability Code (Part A, Ch. 2.2), what is the minimum required Metacentric Height (GM0) for a standard cargo/container ship in all loading conditions?",
        "options": [
            "Not less than 0.15 meters (plus meeting all GZ curve area, angle of max GZ ≥ 25°/30°, and Weather Criterion requirements).",
            "Not less than 1.50 meters at all times.",
            "Not less than 0.05 meters provided twistlocks are locked.",
            "There is no minimum GM0 if the ship has bilge keels."
        ],
        "correct_index": 0,
        "reference": "IMO 2008 Intact Stability Code (MSC.267(85)) Ch. 2.2.4",
        "explanation": "The IS Code mandates GM0 ≥ 0.15 m along with minimum righting lever GZ ≥ 0.20 m at ≥ 30°, max GZ preferably at ≥ 30° (not less than 25°), and GZ curve areas (0-30° ≥ 0.055 m·rad, 0-40° ≥ 0.090 m·rad, 30-40° ≥ 0.030 m·rad).",
        "trap_explanation": "Meeting GM0 ≥ 0.15m alone is insufficient if the Weather Criterion (severe wind and rolling) or GZ area criteria fail—especially for high-windage container ships!"
    },
    {
        "category": "Ship Stability, Trim, Stress, GM, Free Surface & Ballast Water",
        "question_text": "Under the Ballast Water Management (BWM) Convention (D-2 Standard), which statement applies to your container ship operating internationally today (post-September 2024 compliance deadline)?",
        "options": [
            "All applicable ships must meet the D-2 biological discharge standard via an approved Ballast Water Management System (BWMS), maintain an approved BWM Plan, record operations in the BWRB (electronic or hardcopy per MEPC.369(80)), and hold an International BWM Certificate.",
            "D-1 mid-ocean exchange (95% volumetric exchange) remains permanently acceptable instead of installing a BWMS.",
            "Container ships operating solely between Asia and Europe are exempt from the BWM Convention.",
            "Port reception facilities must pump out all ballast water free of charge before discharge."
        ],
        "correct_index": 0,
        "reference": "IMO BWM Convention (2004), Reg. B-3, D-2; Res. MEPC.369(80)",
        "explanation": "Since 8 September 2024, the D-1 to D-2 phase-in completed globally: ships must comply with Regulation D-2 (using a type-approved BWMS) unless exempt under specific Reg. A-4/A-3 exceptions, and log every operation accurately in the revised BWRB.",
        "trap_explanation": "Assuming D-1 exchange alone is still valid for routine international voyages leads to immediate PSC detention."
    },
    {
        "category": "Ship Stability, Trim, Stress, GM, Free Surface & Ballast Water",
        "question_text": "On an asymmetric container stowage plan (e.g., heavy cargo on port side bays, light on starboard), why must torsional stress be monitored on the Class Loading Computer?",
        "options": [
            "Wide deck openings (hatchless/open-top structure) reduce torsional rigidity; asymmetrical transverse weight induces warping stresses at hatch corners, risking fatigue cracking.",
            "Torsional stress only occurs when the rudder is put hard over at sea.",
            "Asymmetrical stowage only creates a 1° heel and cannot damage hull structure.",
            "Double-hull wing tanks completely eliminate torsional moments."
        ],
        "correct_index": 0,
        "reference": "IACS UR S11 / Class Container Ship Structural Rules; Loading Manual",
        "explanation": "Because container ships lack continuous upper decks across wide hatch openings, off-center weights produce warping/torsional moments concentrated at hatch coaming corners.",
        "trap_explanation": "Even if SWBM and Shear Force are within 100% limits, exceeding Torsion (TM) limits can crack upper deck plating and hatch corners."
    },
    {
        "category": "Ship Stability, Trim, Stress, GM, Free Surface & Ballast Water",
        "question_text": "Your vessel's BWMS fails due to a UV lamp ballast fault in a high-turbidity river port while deballasting is required to clear air-draft under a bridge. What is the correct regulatory procedure?",
        "options": [
            "Consult the ship's BWM Plan Contingency Measures, immediately notify both the Port State Authority and Flag State BEFORE discharging untreated ballast, agree authorized contingency actions (e.g., exchange/port facility/approved bypass), and record full details in the BWRB.",
            "Bypass the BWMS quietly using the emergency gravity valve and log it as 'Treated via UV' in the BWRB.",
            "Pump untreated ballast overboard at night while moving out of port.",
            "Ignore the bridge air draft and proceed under the bridge."
        ],
        "correct_index": 0,
        "reference": "IMO Resolution MEPC.252(67) & BWM.2/Circ.62 (Contingency Measures)",
        "explanation": "Falsifying the BWRB is a criminal offense and MARPOL/BWM violation. Approved contingency protocols require proactive notification to Port & Flag authorities prior to any non-D-2 discharge.",
        "trap_explanation": "Unreported bypasses are frequently detected via BWMS internal data logs (PLC timestamps/flow meters) during PSC inspections."
    },
    {
        "category": "Ship Stability, Trim, Stress, GM, Free Surface & Ballast Water",
        "question_text": "If a container vessel is trimmed by the head (bow deeper than stern) in heavy weather while lightly ballasted, what twin operational hazards arise?",
        "options": [
            "Propeller racing / loss of immersion (stern emergence), reduced rudder effectiveness, plus green-water shipping forward and slamming damage.",
            "Higher propeller efficiency and zero bow slamming.",
            "Automatic increase in intact GM by 50%.",
            "Elimination of squat in shallow water."
        ],
        "correct_index": 0,
        "reference": "Ship's Stability Booklet; IMO MSC.1/Circ.1228",
        "explanation": "Trim by the head reduces stern draft (exposing propeller blades and reducing rudder control) while burying the bow into oncoming seas, increasing slamming/green water risks.",
        "trap_explanation": "While slight bow trim can occasionally be used in smooth water for hydrodynamic efficiency on some hull forms, in heavy weather stern immersion and bow freeboard are essential."
    },
    {
        "category": "Ship Stability, Trim, Stress, GM, Free Surface & Ballast Water",
        "question_text": "When performing the 'Inclining Experiment' or verifying Lightship parameters after a major scrubber/BWMS retrofit on a container ship, why is an updated Stability Booklet required?",
        "options": [
            "Under SOLAS Ch. II-1 Reg. 5, if lightship displacement changes by >2% or LCG shifts by >1% of LBP (or VCG shifts >1%), a new inclining test and Flag-approved updated stability booklet/loading computer are mandatory.",
            "Retrofits never affect stability because equipment is installed inside the engine room.",
            "Only passenger ships require re-inclining after structural additions.",
            "The Chief Engineer can manually edit the loading computer lightship table without Class approval."
        ],
        "correct_index": 0,
        "reference": "SOLAS Ch. II-1 Reg. 5; 2008 IS Code Part B Ch. 8",
        "explanation": "Adding heavy exhaust scrubbers high in the casing raises KG and alters lightship displacement. SOLAS II-1/5 specifies thresholds requiring formal re-inclining and Flag/RO re-approval.",
        "trap_explanation": "Unauthorized modifications to the loading computer lightship constants invalidate the Certificate of Class and Load Line Certificate."
    },

    # =========================================================================
    # Category 5: SOLAS, MARPOL (I-VI, EEXI/CII, EU ETS), ISM, ISPS, MLC (10 questions)
    # =========================================================================
    {
        "category": "SOLAS, MARPOL, ISM, ISPS & MLC",
        "question_text": "Under MARPOL Annex VI (CII — Carbon Intensity Indicator, Reg. 28), your container ship receives a preliminary 'D' rating for three consecutive years (or a single 'E' rating). What is the mandatory ISM/MARPOL requirement?",
        "options": [
            "Develop a Plan of Corrective Actions within the Ship Energy Efficiency Management Plan (SEEMP Part III) verified by the Administration/RO within 1 month after reporting the attained CII (or before issuing the Statement of Compliance).",
            "Immediately scrap the vessel or lay it up permanently.",
            "Switch all navigation lights off at night to reduce electrical load.",
            "Submit an exemption request to the local Pilot station."
        ],
        "correct_index": 0,
        "reference": "MARPOL Annex VI Reg. 28 (Res. MEPC.328(76)); SEEMP Part III",
        "explanation": "A ship rated 'D' for 3 consecutive years or 'E' for 1 year must update SEEMP Part III with a verified Corrective Action Plan showing how it will achieve C or better.",
        "trap_explanation": "The vessel is not automatically banned from trading on the first D, but failing to verify the SEEMP Part III Corrective Action Plan prevents issuance of the Statement of Compliance."
    },
    {
        "category": "SOLAS, MARPOL, ISM, ISPS & MLC",
        "question_text": "Under the ISM Code (Section 5.2), how is the Master's Overriding Authority legally defined?",
        "options": [
            "The Company shall clearly establish in the SMS that the Master has the overriding authority and responsibility to make decisions with respect to safety and pollution prevention and to request the Company's assistance as necessary.",
            "The Master may override safety regulations whenever Charterers issue a commercial Letter of Indemnity.",
            "Overriding Authority applies only when the Designated Person Ashore (DPA) gives written consent first.",
            "Overriding Authority grants the Master power to change crew wage contracts without Flag approval."
        ],
        "correct_index": 0,
        "reference": "ISM Code Part A, Section 5.2 (MSC-MEPC.7/Circ.8)",
        "explanation": "ISM Code 5.2 protects the Master from commercial pressure: the Master holds absolute overriding authority and responsibility for safety and pollution prevention without needing prior permission from shore.",
        "trap_explanation": "Never confuse Overriding Authority with ignoring statutory rules for commercial convenience—it exists specifically to empower the Master to say 'NO' to unsafe commercial demands."
    },
    {
        "category": "SOLAS, MARPOL, ISM, ISPS & MLC",
        "question_text": "Under EU Emissions Trading System (EU ETS) Maritime rules (2024–2026 phase-in), how are CO2 emissions calculated for a container ship calling at Rotterdam from Singapore and then sailing to Hamburg?",
        "options": [
            "50% of emissions on voyages between a non-EU port (Singapore) and an EU port (Rotterdam), plus 100% of emissions on intra-EU voyages (Rotterdam–Hamburg) and 100% of emissions while at berth in EU ports, with 2026 requiring 100% surrender of verified emissions.",
            "Only 10% of emissions while moored alongside in EU ports.",
            "100% of the entire Singapore–Rotterdam–Hamburg voyage emissions from Singapore departure.",
            "Container ships above 5,000 GT are permanently exempt from EU ETS."
        ],
        "correct_index": 0,
        "reference": "EU Directive 2023/959 (EU ETS Maritime) & EU MRV Regulation",
        "explanation": "EU ETS covers ships ≥5,000 GT: 50% of extra-EU inbound/outbound legs, 100% of intra-EU legs, and 100% at berth in EU ports (phasing in 40% in 2024, 70% in 2025, 100% from 2026).",
        "trap_explanation": "Failing to log accurate EU MRV port arrival/departure bunker ROBs and cargo/distance data distorts EU Allowance (EUA) surrenders and risks EU port expulsion orders."
    },
    {
        "category": "SOLAS, MARPOL, ISM, ISPS & MLC",
        "question_text": "Under MLC 2006 (Standard A2.3), what are the maximum hours of work or minimum hours of rest for seafarers on board?",
        "options": [
            "Minimum 10 hours of rest in any 24-hour period (divided into at most 2 periods, one at least 6 hours) and 77 hours in any 7-day period (or max 14h work in 24h / 72h in 7 days).",
            "Minimum 8 hours of rest in any 24-hour period and 60 hours in 7 days.",
            "Masters and Chief Engineers are exempt from recording rest hours.",
            "Rest periods may be split into four 2.5-hour blocks during port turnarounds."
        ],
        "correct_index": 0,
        "reference": "MLC 2006 Regulation 2.3, Standard A2.3; STCW Code A-VIII/1",
        "explanation": "MLC/STCW requires ≥10h rest in any 24h (max 2 periods, one ≥6h, interval between consecutive rest ≤14h) and ≥77h rest in any 7-day period. Watchkeepers and all seafarers including the Master must maintain accurate records.",
        "trap_explanation": "Splitting rest into 3+ periods or falsifying rest hour sheets during busy coastal container feeder runs is a top PSC detainable deficiency."
    },
    {
        "category": "SOLAS, MARPOL, ISM, ISPS & MLC",
        "question_text": "Under MARPOL Annex I, your Chief Engineer requests permission to pump out machinery space bilges via the Oily Water Separator (OWS) at 15 NM from land. Which conditions MUST all be met?",
        "options": [
            "Ship is proceeding en route, oil content of effluent without dilution does not exceed 15 ppm, OWS + 15ppm alarm + automatic stopping device are operating properly, and (in Special Areas) the stricter Annex I Reg. 15.3 filtering/alarm/auto-stop requirements are satisfied.",
            "Only that the ship is more than 12 NM from land and the discharge occurs at night.",
            "Using clean seawater to dilute 40 ppm bilge water down to 14 ppm before the 15 ppm monitor.",
            "Any discharge is legal inside Special Areas if logged in the Oil Record Book."
        ],
        "correct_index": 0,
        "reference": "MARPOL Annex I Regulation 15 & Regulation 34",
        "explanation": "Annex I Reg. 15 mandates: proceeding en route, approved filtering equipment operating, ≤15 ppm WITHOUT dilution, and automatic stopping device in Special Areas (note: Antarctic Area completely prohibits any oily discharge).",
        "trap_explanation": "Flushing or diluting the 15 ppm bilge alarm sensor with fresh water ('magic pipe' / dilution trick) is a severe criminal offense prosecuted globally."
    },
    {
        "category": "SOLAS, MARPOL, ISM, ISPS & MLC",
        "question_text": "Under the ISPS Code, the Port Facility Security Officer (PFSO) informs you that the port has just raised its security level to Security Level 2, while your ship's Flag State maintains Security Level 1. What must the Master do?",
        "options": [
            "Implement Ship Security Plan (SSP) measures corresponding to Security Level 2 (the higher level) immediately, sign a Declaration of Security (DoS) if requested/required, and notify the CSO and Flag Administration.",
            "Maintain Security Level 1 because Flag State levels always take precedence over Port Facility levels.",
            "Lower the gangway and suspend all visitor ID checks to speed up cargo ops.",
            "Refuse cargo operations until the Flag State sends a naval escort."
        ],
        "correct_index": 0,
        "reference": "ISPS Code Part A, Sections 4.10, 5 & 7",
        "explanation": "A ship must always operate at the HIGHER of its Flag-set security level or the Port Facility's security level. Raising to Level 2 triggers enhanced access control, restricted-area sweeps, and DoS coordination.",
        "trap_explanation": "Operating at Level 1 in a Level 2 port breaches SOLAS Ch. XI-2 and can result in denial of berth or ISPS detention."
    },
    {
        "category": "SOLAS, MARPOL, ISM, ISPS & MLC",
        "question_text": "Under MARPOL Annex V (Garbage Prevention), when may food waste (comminuted/ground to pass through a 25mm screen) be discharged overboard outside Special Areas?",
        "options": [
            "Only when the ship is en route and as far as practicable from the nearest land, but in any case not less than 3 nautical miles from the nearest land (12 NM if NOT comminuted; Special Areas require ≥12 NM AND comminuted).",
            "At any distance provided the ship is outside port breakwaters.",
            "Never—all food waste must be incinerated or landed ashore worldwide.",
            "Only beyond 50 nautical miles from the nearest land."
        ],
        "correct_index": 0,
        "reference": "MARPOL Annex V Regulations 4 & 6 (MEPC.201(62))",
        "explanation": "Outside Special Areas: comminuted food waste ≥3 NM en route; unground food waste ≥12 NM en route. Inside Special Areas (e.g., Mediterranean, Baltic, Red Sea): ONLY comminuted food waste at ≥12 NM en route.",
        "trap_explanation": "Mixing plastics or cooking oil with food waste invalidates overboard discharge—everything mixed with a more strictly regulated garbage category takes the stricter rule."
    },
    {
        "category": "SOLAS, MARPOL, ISM, ISPS & MLC",
        "question_text": "Under IMO Resolution MSC.428(98) (Maritime Cyber Risk Management in Safety Management Systems), what must be verified during ISM external audits?",
        "options": [
            "That cyber risks (IT and OT systems such as ECDIS, VDR, cargo loading computers, engine PLC) are formally assessed and addressed within the Company's Safety Management System (SMS), including USB/patch controls and incident response.",
            "That the ship installs a commercial antivirus on the Master's personal smartphone only.",
            "That ECDIS is permanently connected to the public crew Wi-Fi for live chart updates.",
            "Cyber risk management is voluntary guidance with no link to the ISM Document of Compliance."
        ],
        "correct_index": 0,
        "reference": "IMO Resolution MSC.428(98); MSC-FAL.1/Circ.3",
        "explanation": "Since the first annual DOC verification after 1 Jan 2021, Administrations require cyber risk management to be embedded in the approved SMS under ISM objectives.",
        "trap_explanation": "Plugging unverified personal USBs into ECDIS or connecting bridge/engine OT networks to crew Wi-Fi is a common SMS non-conformity."
    },
    {
        "category": "SOLAS, MARPOL, ISM, ISPS & MLC",
        "question_text": "Under MARPOL Annex VI Regulation 14, outside Emission Control Areas (ECAs), what is the global sulfur cap for marine fuel oil (unless using an approved EGCS/scrubber)?",
        "options": [
            "0.50% m/m (and 0.10% m/m inside designated ECAs; carriage ban applies to >0.50% HSFO without a scrubber).",
            "1.50% m/m globally and 0.50% m/m inside ECAs.",
            "3.50% m/m outside ECAs.",
            "0.05% m/m globally for all container ships."
        ],
        "correct_index": 0,
        "reference": "MARPOL Annex VI Regulation 14.1 & 14.4",
        "explanation": "IMO 2020 mandates 0.50% m/m global sulfur limit (0.10% m/m in ECAs including Baltic, North Sea, North America, US Caribbean, and Mediterranean SOx ECA from May 2025). Carriage of non-compliant fuel >0.50% for propulsion is prohibited without an approved scrubber.",
        "trap_explanation": "Remembering the carriage ban is crucial: even having >0.50% fuel in bunker tanks without an operational scrubber violates Annex VI."
    },
    {
        "category": "SOLAS, MARPOL, ISM, ISPS & MLC",
        "question_text": "Who is the Designated Person Ashore (DPA) under Section 4 of the ISM Code, and what is their primary statutory function?",
        "options": [
            "A shore-based person(s) providing a direct link between the Company and those on board, having direct access to the highest level of management to monitor safety/pollution aspects and ensure adequate resources and shore-based support.",
            "The Port Agent appointed at each container terminal to handle crew sign-off.",
            "The Master's deputy on board, usually the Chief Officer.",
            "A Flag State surveyor who lives permanently aboard the vessel."
        ],
        "correct_index": 0,
        "reference": "ISM Code Part A, Section 4",
        "explanation": "The DPA ensures safe operation of each ship, monitors SMS compliance, and has direct access to top executive management so safety resource requests cannot be buried by commercial departments.",
        "trap_explanation": "The DPA is shore-based (never a shipboard officer) and is not a government inspector."
    },

    # =========================================================================
    # Category 6: Emergency Response (8 questions)
    # =========================================================================
    {
        "category": "Emergency Response",
        "question_text": "A serious fire breaks out in the main engine room of your 11,000 TEU container vessel at sea. Boundary cooling fails to contain escalating temperatures and the Chief Engineer confirms the fire is out of control. Before releasing the fixed CO2 total-flooding system, what sequence is mandatory?",
        "options": [
            "Evacuate ALL personnel from the engine room and verify an accurate headcount/muster; stop all ventilation fans, close fire dampers/skylights/fuel quick-closing valves and all boundary openings; sound the pre-discharge CO2 alarm; wait the prescribed delay; then release the required CO2 banks simultaneously.",
            "Release 50% of the CO2 bottles immediately while engineers are still trying to fight the fire with portable foam.",
            "Keep the engine room exhaust fans running to extract smoke while releasing CO2.",
            "Open the engine room watertight door 15 minutes after release to check if flames are out."
        ],
        "correct_index": 0,
        "reference": "SOLAS Ch. II-2 Reg. 10.4; FSS Code Ch. 5",
        "explanation": "CO2 is lethal at extinguishing concentrations (~34%). Complete evacuation + headcount, total ventilation/fuel/flap shutdown, and full simultaneous release are mandatory; premature re-entry causes re-flash and asphyxiation.",
        "trap_explanation": "Partial 'trial' CO2 discharge wastes gas and fails to achieve extinguishing concentration; keeping fans running blows CO2 straight out of the space."
    },
    {
        "category": "Emergency Response",
        "question_text": "An able seaman is discovered collapsed inside a forepeak ballast tank hatch during routine inspection. What is the immediate mandatory action by the crew at the scene?",
        "options": [
            "Raise the Enclosed Space Rescue Alarm immediately, DO NOT enter without SCBA, rescue harness, lifeline, gas test, and backup standby team fully briefed under the Enclosed Space Rescue Plan.",
            "Climb down quickly while holding your breath to pull the casualty out before oxygen runs out.",
            "Throw a fire hose inside to wash the casualty awake.",
            "Wait 30 minutes before calling the bridge to see if he recovers."
        ],
        "correct_index": 0,
        "reference": "SOLAS Ch. III Reg. 19.3.6; IMO Resolution A.1050(27)",
        "explanation": "More than half of enclosed-space fatalities are would-be rescuers rushing in without SCBA into oxygen-depleted or toxic atmospheres. Never enter without breathing apparatus, rescue gear, and an organized rescue team.",
        "trap_explanation": "Holding breath in an oxygen-depleted tank causes instantaneous loss of consciousness within 1–2 involuntary breaths."
    },
    {
        "category": "Emergency Response",
        "question_text": "Your container vessel grounds softly on a sand/mud shoal at 8 knots near an estuary approach. What are the Master's immediate actions within the first 5 minutes?",
        "options": [
            "Stop engines (do NOT immediately put engines full astern), sound General Emergency Alarm, close watertight doors, check hull integrity/tank soundings/bilges, assess draft/tide/list/pollution, take surrounding soundings, and notify Company/Coast Guard/VTS.",
            "Immediately order Full Astern for 20 minutes to pull the vessel off before the Pilot notices.",
            "Pump out all double-bottom fuel and ballast tanks immediately to lighten the ship.",
            "Launch all lifeboats and abandon ship immediately."
        ],
        "correct_index": 0,
        "reference": "SOLAS Ch. V / ISM Shipboard Emergency Contingency Plan; IAMSAR Vol. III",
        "explanation": "Immediate blind Full Astern can tear open bottom plating, suck sand into sea chests blocking cooling water, or cause loss of stability/capsizing if the ship was held upright by the ground.",
        "trap_explanation": "Always assess tank damage, tide (falling vs rising), stability, and hull stress before attempting refloating; abandoning a stable grounded vessel prematurely risks lives unnecessarily."
    },
    {
        "category": "Emergency Response",
        "question_text": "Following a collision with another vessel in coastal waters, both ships remain locked together (bow embedded in your cargo hold wing). Should you immediately go Full Astern to separate the ships?",
        "options": [
            "No — keep engines stopped and assess damage, flooding, fire risk, and stability first; the embedded bow may be acting as a plug limiting progressive flooding until watertight integrity and rescue readiness are confirmed.",
            "Yes — separate at maximum power immediately to minimize hull contact scratches.",
            "Yes — so your ship can resume voyage if the other vessel sinks.",
            "Order both ships' crews to jump onto the forecastle between the hulls."
        ],
        "correct_index": 0,
        "reference": "SOLAS Ch. V; ICS Bridge Procedures Guide (Collision Checklist)",
        "explanation": "Separating locked vessels before assessing internal flooding, fire, and passenger/crew safety can trigger catastrophic rapid flooding and capsizing. Also legally, SOLAS Ch. V Reg. 33 requires rendering assistance if safe to do so.",
        "trap_explanation": "Leaving the scene of a collision without exchanging particulars and ensuring the other vessel needs no assistance is a severe maritime offense."
    },
    {
        "category": "Emergency Response",
        "question_text": "Under SOLAS Ch. III Reg. 19, how often must 'Abandon Ship' and 'Fire' drills be conducted on a cargo/container ship, and what is the required free-fall lifeboat launch interval?",
        "options": [
            "Abandon ship and fire drills every 1 month (within 24h of leaving port if >25% of crew haven't participated in the previous month); free-fall lifeboats must be launched (or simulated/lowered per Reg. 19.3.4.4) every 6 months with crew-operated waterborne maneuvering every 3 months for conventional davit boats (every 6 months free-fall launch + 3-month simulated launch).",
            "Drills every 6 months and lifeboat launch once every 5 years.",
            "Weekly fire drills are mandatory on cargo ships just like passenger ships.",
            "Free-fall lifeboats never need physical launching due to risk."
        ],
        "correct_index": 0,
        "reference": "SOLAS Ch. III Reg. 19.3.2 & Reg. 19.3.4",
        "explanation": "Cargo ships require monthly abandon-ship and fire drills. Free-fall lifeboats must be launched free-fall (or lowered into water via secondary means if free-fall every 6 months, with simulated launching at 3-month intervals and free-fall launch at least every 6 months).",
        "trap_explanation": "Weekly drills apply to passenger ships (Reg. 19.2), whereas cargo ships follow monthly intervals (with the 25% crew-change 24-hour rule)."
    },
    {
        "category": "Emergency Response",
        "question_text": "A Man Overboard (MOB) occurs from the bridge wing in daytime at 18 knots in moderate sea. You are on the bridge and immediately witness the fall. Which maneuver returns the vessel fastest to the casualty along the reciprocal track?",
        "options": [
            "Williamson Turn (hard rudder toward side of fall until heading changes 60°, then hard over opposite rudder until 20° short of reciprocal course, then steady on reciprocal) — or Anderson (Single) Turn if immediate visual contact is maintained and sea room allows.",
            "Scharnow Turn, because it is fastest for an immediate-action MOB.",
            "Continue straight ahead for 10 minutes before turning.",
            "Put engines full astern without touching the rudder."
        ],
        "correct_index": 0,
        "reference": "IAMSAR Manual Volume III (Recovery Turns)",
        "explanation": "For immediate action, Anderson Turn (fastest if visual contact kept) or Williamson Turn (places ship squarely back on reciprocal wake, ideal if visibility may be lost). Scharnow Turn is ONLY for delayed-action MOB because it moves the turn aft of the initial point.",
        "trap_explanation": "Using a Scharnow Turn for an immediate-action MOB turns the ship inside the casualty's location rather than back through the drop point."
    },
    {
        "category": "Emergency Response",
        "question_text": "During an Abandon Ship situation, at what moment should the EPIRB (406 MHz) and SARTs (9 GHz) be activated and taken into survival craft?",
        "options": [
            "Take SARTs and VHF GMDSS handhelds into the survival craft and activate them once clear/aboard; activate the EPIRB manually if abandoning (or verify hydrostatic release free-float), ensuring distress alert includes MMSI/position via DSC/Inmarsat first.",
            "Leave all GMDSS handhelds and SARTs charging on the bridge console.",
            "Throw the EPIRB into the engine room bilge so it floats out later.",
            "Activate the SART only after battery reaches 10%."
        ],
        "correct_index": 0,
        "reference": "SOLAS Ch. III & Ch. IV; IAMSAR Vol. III",
        "explanation": "SARTs (or AIS-SARTs) are stowed near bridge exits specifically to be carried into survival craft and mounted as high as possible; EPIRB activates automatically on float-free or manually in craft.",
        "trap_explanation": "Forgetting SARTs and GMDSS VHF portables during abandonment drastically reduces SAR homing capability (SART paints 12-dot line on 3cm X-band radar)."
    },
    {
        "category": "Emergency Response",
        "question_text": "Your container ship suffers a total blackout (loss of main and auxiliary power) while approaching a congested coastal TSS in 30-knot onshore winds. Within how many seconds must the Emergency Generator start and supply essential loads under SOLAS?",
        "options": [
            "Automatically within 45 seconds of main power loss (supplying emergency lighting, steering gear backup/essential nav/GMDSS/fire pump per SOLAS Ch. II-1 Reg. 43).",
            "Within 15 minutes after manual cranking by the Duty Engineer.",
            "Within 5 minutes if batteries are above 50%.",
            "Emergency generators only supply galley equipment."
        ],
        "correct_index": 0,
        "reference": "SOLAS Ch. II-1 Reg. 43 & Reg. 44",
        "explanation": "SOLAS II-1/43 requires the emergency source of electrical power on cargo ships to come online automatically within 45 seconds and sustain emergency services for at least 18 hours (3 hours for lighting in certain spaces / 18h core nav/comm).",
        "trap_explanation": "Note: Emergency steering gear power supply requirements depend on rudder stock size (Reg. 29), and Master must verify during routine drills that auto-start <45s works reliably."
    },

    # =========================================================================
    # Category 7: Port State Control (PSC), Mooring/Anchoring, PMS & Eng Basics (6 questions)
    # =========================================================================
    {
        "category": "Port State Control, Mooring/Anchoring, PMS & Engineering Basics",
        "question_text": "During a Paris MoU / Tokyo MoU Port State Control inspection, which finding is most likely to trigger an immediate 'Code 30 — Detention' rather than a 'Code 17 — Rectify before departure'?",
        "options": [
            "Failure of the emergency fire pump to build required pressure, non-functioning oily water separator 15ppm auto-stop, or invalid/expired statutory certificates (e.g. Cargo Ship Safety Equipment Certificate).",
            "A single expired medical kit bandage in the bridge first-aid locker.",
            "Faded crew cabin door nameplate.",
            "Minor surface rust on a spare mooring rope drum cover."
        ],
        "correct_index": 0,
        "reference": "IMO Resolution A.1155(32) Procedures for Port State Control",
        "explanation": "Deficiencies rendering the vessel unseaworthy or posing immediate threat to life/environment (missing essential fire/lifesaving gear, OWS failure, expired statutory certificates, serious ISM breakdown) trigger Detention (Code 30).",
        "trap_explanation": "A detention damages the vessel's/company's Paris/Tokyo MoU Risk Profile, charterer acceptability, and triggers Flag/RO additional ISM audits."
    },
    {
        "category": "Port State Control, Mooring/Anchoring, PMS & Engineering Basics",
        "question_text": "During berthing of a 12,000 TEU container ship with high-modulus synthetic (HMPE) mooring lines fitted with polyester tails, why are snap-back zone markings on deck critically dangerous to misinterpret?",
        "options": [
            "Because painted 'snap-back zones' can give a false sense of security outside the painted area—under complex fairlead/pedestal layouts the entire mooring deck is a potential snap-back zone when lines are under tension.",
            "Because HMPE lines never snap under overload.",
            "Because polyester tails absorb 100% of energy with zero recoil.",
            "Because snap-back only occurs with steel wire ropes, never synthetic lines."
        ],
        "correct_index": 0,
        "reference": "OCIMF MEG4 (Mooring Equipment Guidelines 4th Ed.); COSWP Ch. 26",
        "explanation": "OCIMF MEG4 and COSWP discourage painted 'snap-back zones' because lines deflecting around rollers/bollards create unpredictable complex snap-back trajectories covering virtually the whole mooring deck. Crew must step well clear whenever lines are tensioned.",
        "trap_explanation": "HMPE actually has low elongation, but failure of its nylon/polyester tail stores massive elastic energy causing lethal snap-back."
    },
    {
        "category": "Port State Control, Mooring/Anchoring, PMS & Engineering Basics",
        "question_text": "When anchoring a 350m loaded container ship (displacement ~140,000 MT) in 45 meters water depth, what is the critical engineering limit of the windlass motor/brake during letting go?",
        "options": [
            "Windlass hydraulic/electric motors are designed to heave the anchor + 3–4 shackles hanging freely—NEVER drop the anchor in free fall from hawsepipe in 45m depth; walk it out under power to near seabed before short drop/brake payout to prevent burning out the brake band or losing the entire cable.",
            "Always let go on the brake from the hawsepipe at full 4 knots astern speed.",
            "Anchor cable should be paid out with a scope of 1.5× water depth in 30-knot winds.",
            "The windlass brake holds only 10% of the cable breaking load."
        ],
        "correct_index": 0,
        "reference": "IACS UR A1; Ship's Mooring & Anchoring Equipment Manual",
        "explanation": "In deep water (>30m), free-falling heavy chain (hundreds of kg/meter) generates uncontrollable kinetic energy that destroys brake linings and shears bitter-end pins. Walking out under gear to ~5–10m above seabed is standard ULCS seamanship.",
        "trap_explanation": "Dropping by brake in 45m+ depth is a leading cause of runaway anchor losses on large container ships."
    },
    {
        "category": "Port State Control, Mooring/Anchoring, PMS & Engineering Basics",
        "question_text": "In the ship's Planned Maintenance System (PMS), what distinguishes 'Critical Equipment' (ISM Code 10.3) from routine maintenance items?",
        "options": [
            "Equipment and technical systems whose sudden operational failure may result in hazardous situations (e.g., steering gear, main propulsion, emergency generator, fire pumps, OWS, ECDIS, lifeboat davits), requiring specific risk-mitigating stand-by readiness, spare-parts min stock, and Flag/Class dispensation if overdue.",
            "Only galley refrigeration and crew gym equipment.",
            "Any item painted red by the Chief Officer.",
            "Items that only require inspection every 5 years during drydock."
        ],
        "correct_index": 0,
        "reference": "ISM Code Section 10.3",
        "explanation": "ISM 10.3 mandates identifying critical equipment whose sudden failure poses a hazard and implementing measures (standby testing, critical spares, strict PMS intervals) to maintain reliability.",
        "trap_explanation": "Having overdue PMS tasks on critical equipment without an approved Risk Assessment / Class-Company postponement is an automatic ISM major non-conformity."
    },
    {
        "category": "Port State Control, Mooring/Anchoring, PMS & Engineering Basics",
        "question_text": "Your container ship experiences a Main Engine Scavenge Air Fire alarm while steaming at 16 knots in open sea. What is the Master-Chief Engineer coordinated response?",
        "options": [
            "Slow down the main engine (avoid sudden full stop which can stick rings/seize pistons unless unsafe), cut cylinder fuel to the affected unit(s), check scavenge box temperature/drains, keep lube oil & cooling water circulating, deploy fixed CO2/steam to scavenge space ONLY if fire escalates, and post fire watches with boundary cooling.",
            "Shut off all main engine lubricating oil and cooling water pumps immediately.",
            "Increase engine RPM to maximum to blow the sparks out through the funnel.",
            "Open the scavenge space inspection doors immediately while the engine is running."
        ],
        "correct_index": 0,
        "reference": "MAN / WinGD Engine Operating Manual; Shipboard Machinery Contingency",
        "explanation": "Cutting fuel to the affected cylinder, reducing speed, maintaining lube oil/cooling to prevent piston seizure/crankcase explosion, and monitoring scavenge temperature prevents escalation into a crankcase explosion.",
        "trap_explanation": "Opening scavenge doors or stopping lube oil/cooling circulation risks catastrophic crankcase explosion."
    },
    {
        "category": "Port State Control, Mooring/Anchoring, PMS & Engineering Basics",
        "question_text": "On a berth equipped with high-holding-power anchors, what is the standard minimum scope of chain to pay out in moderate weather (good holding ground, mud/sand) when anchoring in 25m depth?",
        "options": [
            "Typically 5 to 7 times the water depth (approx. 5–7 shackles for 25m depth, ensuring the cable lies horizontally on the seabed at the anchor ring).",
            "Exactly 1 shackle (27.5m) regardless of water depth.",
            "15 times the water depth in calm harbor anchorages.",
            "Equal to the ship's LOA divided by 10."
        ],
        "correct_index": 0,
        "reference": "Admiralty Manual of Seamanship; OCIMF Anchoring Guidelines",
        "explanation": "An anchor only develops rated holding power when pulled horizontally at the shank/ring. In 25m water depth, 5–7× depth (~125–175m = 5–6+ shackles) ensures horizontal catenary pull (more in heavy wind/poor holding).",
        "trap_explanation": "Too short a scope lifts the shank upward, causing immediate anchor dragging."
    },
]
