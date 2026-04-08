"""
====================================================================
  MediAgent — Medical Symptom Checker (Intelligent Agent)
  Alexandria National University — Smart Systems, Assignment 1
====================================================================
  Agent Type : Simple Reflex Agent with Rule Prioritization
  Scenario   : Medical Symptom Checker
  Team       : [Enter your team names here]
====================================================================
"""

# ─────────────────────────────────────────────────────────────────
#  KNOWLEDGE BASE  —  symptom → diagnosis rules
#  Each rule is a tuple: (required_symptoms, optional_symptoms,
#                          diagnosis, urgency, advice)
# ─────────────────────────────────────────────────────────────────
RULES = [
    # ── Rule 1 : COVID-19 ──────────────────────────────────────
    {
        "id": 1,
        "required":  {"fever", "cough"},
        "optional":  {"fatigue", "loss_of_taste", "loss_of_smell",
                      "shortness_of_breath", "headache"},
        "min_optional": 2,
        "diagnosis": "Possible COVID-19 / Viral Respiratory Infection",
        "urgency":   "MODERATE",
        "advice": (
            "Isolate immediately and get a PCR/antigen test. "
            "Stay hydrated and rest. Seek emergency care if breathing "
            "becomes difficult or oxygen saturation drops below 94%%."
        ),
    },
    # ── Rule 2 : Flu (Influenza) ───────────────────────────────
    {
        "id": 2,
        "required":  {"fever", "body_aches"},
        "optional":  {"cough", "fatigue", "headache", "chills", "sore_throat"},
        "min_optional": 2,
        "diagnosis": "Likely Influenza (Flu)",
        "urgency":   "MODERATE",
        "advice": (
            "Rest and increase fluid intake. Over-the-counter antipyretics "
            "(e.g., paracetamol) can help. Consult a doctor if fever exceeds "
            "39.5 °C or persists more than 5 days."
        ),
    },
    # ── Rule 3 : Strep Throat ──────────────────────────────────
    {
        "id": 3,
        "required":  {"sore_throat", "fever"},
        "optional":  {"difficulty_swallowing", "swollen_glands", "headache"},
        "min_optional": 1,
        "diagnosis": "Possible Strep Throat / Bacterial Tonsillitis",
        "urgency":   "MODERATE",
        "advice": (
            "A throat swab culture is recommended. If strep is confirmed, "
            "a course of antibiotics will be prescribed. Gargling with warm "
            "salt water can relieve discomfort."
        ),
    },
    # ── Rule 4 : Common Cold ───────────────────────────────────
    {
        "id": 4,
        "required":  {"runny_nose", "sneezing"},
        "optional":  {"cough", "sore_throat", "mild_fever", "congestion"},
        "min_optional": 1,
        "diagnosis": "Common Cold (Viral Rhinitis)",
        "urgency":   "LOW",
        "advice": (
            "Rest and stay hydrated. Symptoms typically resolve within "
            "7-10 days. Use saline nasal spray for congestion. "
            "No antibiotics needed — this is viral."
        ),
    },
    # ── Rule 5 : Gastroenteritis ───────────────────────────────
    {
        "id": 5,
        "required":  {"nausea", "vomiting"},
        "optional":  {"diarrhea", "stomach_cramps", "fever", "dehydration"},
        "min_optional": 1,
        "diagnosis": "Gastroenteritis (Stomach Flu)",
        "urgency":   "MODERATE",
        "advice": (
            "Avoid solid food for a few hours; sip clear fluids or oral "
            "rehydration solution. Gradually reintroduce bland foods (BRAT diet). "
            "See a doctor if vomiting lasts more than 2 days or you show "
            "signs of severe dehydration."
        ),
    },
    # ── Rule 6 : Allergic Reaction ─────────────────────────────
    {
        "id": 6,
        "required":  {"itching", "rash"},
        "optional":  {"sneezing", "runny_nose", "watery_eyes", "swelling"},
        "min_optional": 1,
        "diagnosis": "Allergic Reaction / Allergic Rhinitis",
        "urgency":   "LOW",
        "advice": (
            "Identify and avoid the allergen if possible. Antihistamines "
            "(e.g., cetirizine) can relieve symptoms. If swelling involves "
            "the throat or lips, call emergency services immediately — "
            "this may indicate anaphylaxis."
        ),
    },
    # ── Rule 7 : Anaphylaxis (EMERGENCY) ───────────────────────
    {
        "id": 7,
        "required":  {"swelling", "difficulty_breathing"},
        "optional":  {"rash", "itching", "low_blood_pressure", "rapid_heartbeat"},
        "min_optional": 1,
        "diagnosis": "⚠️  SUSPECTED ANAPHYLAXIS — MEDICAL EMERGENCY",
        "urgency":   "CRITICAL",
        "advice": (
            "CALL EMERGENCY SERVICES (123 / 911) IMMEDIATELY. "
            "If an epinephrine auto-injector (EpiPen) is available, "
            "use it at once. Lay the person flat with legs elevated. "
            "Do NOT leave them alone."
        ),
    },
    # ── Rule 8 : Migraine ──────────────────────────────────────
    {
        "id": 8,
        "required":  {"severe_headache"},
        "optional":  {"nausea", "vomiting", "sensitivity_to_light",
                      "sensitivity_to_sound", "visual_disturbances"},
        "min_optional": 2,
        "diagnosis": "Migraine Episode",
        "urgency":   "MODERATE",
        "advice": (
            "Rest in a quiet, dark room. OTC pain relievers like ibuprofen "
            "or aspirin can help if taken early. Consult a neurologist "
            "if migraines are frequent or severe."
        ),
    },
    # ── Rule 9 : Hypertensive Crisis ──────────────────────────
    {
        "id": 9,
        "required":  {"severe_headache", "blurred_vision"},
        "optional":  {"chest_pain", "nausea", "shortness_of_breath",
                      "confusion", "nosebleed"},
        "min_optional": 1,
        "diagnosis": "⚠️  POSSIBLE HYPERTENSIVE CRISIS",
        "urgency":   "CRITICAL",
        "advice": (
            "Seek EMERGENCY MEDICAL CARE immediately. "
            "Do NOT attempt to lower blood pressure rapidly at home. "
            "Sit calmly and call an ambulance or proceed to the nearest ER."
        ),
    },
    # ── Rule 10 : Appendicitis ─────────────────────────────────
    {
        "id": 10,
        "required":  {"stomach_cramps", "fever"},
        "optional":  {"nausea", "vomiting", "loss_of_appetite", "rebound_tenderness"},
        "min_optional": 2,
        "diagnosis": "⚠️  POSSIBLE APPENDICITIS",
        "urgency":   "CRITICAL",
        "advice": (
            "Go to the Emergency Room NOW. Do NOT eat, drink, or take "
            "pain medication before evaluation — it can mask symptoms. "
            "Surgery may be required if confirmed."
        ),
    },
]

# ─────────────────────────────────────────────────────────────────
#  COMPLETE SYMPTOM CATALOGUE  (for display)
# ─────────────────────────────────────────────────────────────────
ALL_SYMPTOMS = {
    # Respiratory
    "fever":                "Fever (high body temperature)",
    "cough":                "Cough",
    "shortness_of_breath":  "Shortness of breath / difficulty breathing",
    "runny_nose":           "Runny nose",
    "sneezing":             "Sneezing",
    "sore_throat":          "Sore throat",
    "congestion":           "Nasal / chest congestion",
    # General
    "fatigue":              "Fatigue / extreme tiredness",
    "body_aches":           "Body aches and muscle pain",
    "headache":             "Mild to moderate headache",
    "severe_headache":      "Severe / throbbing headache",
    "chills":               "Chills / shivering",
    "mild_fever":           "Mild fever (≤38 °C)",
    "loss_of_appetite":     "Loss of appetite",
    # ENT
    "loss_of_taste":        "Loss of taste",
    "loss_of_smell":        "Loss of smell",
    "swollen_glands":       "Swollen lymph glands (neck)",
    "difficulty_swallowing":"Difficulty swallowing",
    # GI
    "nausea":               "Nausea",
    "vomiting":             "Vomiting",
    "diarrhea":             "Diarrhea",
    "stomach_cramps":       "Stomach cramps / abdominal pain",
    "dehydration":          "Signs of dehydration",
    "rebound_tenderness":   "Rebound tenderness (right lower abdomen)",
    # Skin / Allergy
    "itching":              "Itching / hives",
    "rash":                 "Skin rash",
    "watery_eyes":          "Watery / itchy eyes",
    "swelling":             "Swelling (face, lips, throat)",
    # Neuro / Cardio
    "blurred_vision":       "Blurred or disturbed vision",
    "sensitivity_to_light": "Sensitivity to light",
    "sensitivity_to_sound": "Sensitivity to sound",
    "visual_disturbances":  "Visual aura / disturbances",
    "confusion":            "Confusion / disorientation",
    "chest_pain":           "Chest pain or pressure",
    "low_blood_pressure":   "Low blood pressure / dizziness",
    "rapid_heartbeat":      "Rapid heartbeat / palpitations",
    "nosebleed":            "Nosebleed",
    "difficulty_breathing": "Severe difficulty breathing",
}

# ─────────────────────────────────────────────────────────────────
#  URGENCY COLOURS  (ANSI escape codes for terminal colour output)
# ─────────────────────────────────────────────────────────────────
URGENCY_STYLE = {
    "LOW":      "\033[92m",   # green
    "MODERATE": "\033[93m",   # yellow
    "CRITICAL": "\033[91m",   # red
}
RESET = "\033[0m"
BOLD  = "\033[1m"
CYAN  = "\033[96m"
BLUE  = "\033[94m"


# ─────────────────────────────────────────────────────────────────
#  INFERENCE ENGINE
# ─────────────────────────────────────────────────────────────────
def match_rules(symptom_set: set) -> list:
    """
    Apply IF-THEN rules to the given symptom set.
    A rule fires when ALL required symptoms are present AND
    at least min_optional optional symptoms are also present.
    Returns a list of matched rules sorted by urgency (CRITICAL first).
    """
    urgency_order = {"CRITICAL": 0, "MODERATE": 1, "LOW": 2}
    matched = []

    for rule in RULES:
        # IF condition : all required symptoms must be present
        if not rule["required"].issubset(symptom_set):
            continue

        # Count matching optional symptoms
        optional_hits = len(rule["optional"] & symptom_set)
        if optional_hits >= rule["min_optional"]:
            matched.append(rule)

    # Sort by urgency so critical diagnoses appear first
    matched.sort(key=lambda r: urgency_order[r["urgency"]])
    return matched


# ─────────────────────────────────────────────────────────────────
#  I/O HELPERS
# ─────────────────────────────────────────────────────────────────
def print_banner():
    print(f"""
{BOLD}{CYAN}╔══════════════════════════════════════════════════════════════╗
║          MediAgent — Intelligent Medical Symptom Checker     ║
║          Alexandria National University · Smart Systems      ║
╚══════════════════════════════════════════════════════════════╝{RESET}
{BOLD}DISCLAIMER:{RESET} This agent is for educational purposes ONLY.
It does NOT replace a licensed medical professional.
""")


def show_symptom_menu():
    """Display numbered symptom catalogue."""
    print(f"\n{BOLD}{BLUE}═══ Available Symptoms ════════════════════════════════════════{RESET}")
    keys = list(ALL_SYMPTOMS.keys())
    for idx, key in enumerate(keys, start=1):
        print(f"  {idx:>2}. {ALL_SYMPTOMS[key]}")
    print(f"{BOLD}{BLUE}═══════════════════════════════════════════════════════════════{RESET}")
    return keys


def collect_patient_info() -> dict:
    """Gather patient metadata from the user."""
    print(f"\n{BOLD}─── Patient Information ──────────────────────────────────────{RESET}")
    name = input("  Patient name (or press Enter to skip): ").strip() or "Anonymous"
    age  = input("  Patient age  (or press Enter to skip): ").strip() or "N/A"
    return {"name": name, "age": age}


def collect_symptoms(symptom_keys: list) -> set:
    """
    Ask the user to enter symptom numbers (comma-separated).
    Returns a set of symptom keys.
    """
    print(f"\n{BOLD}─── Symptom Input ────────────────────────────────────────────{RESET}")
    print("  Enter the NUMBER(s) of the symptoms the patient has,")
    print("  separated by commas.  Example:  1, 3, 7, 12\n")
    raw = input("  Your selection: ").strip()

    selected = set()
    if raw:
        for token in raw.split(","):
            token = token.strip()
            if token.isdigit():
                idx = int(token) - 1
                if 0 <= idx < len(symptom_keys):
                    selected.add(symptom_keys[idx])
                else:
                    print(f"  [WARNING] Index {token} is out of range — skipped.")
    return selected


def print_results(patient: dict, symptoms: set, matches: list):
    """Display the agent's diagnosis report."""
    print(f"\n{BOLD}{CYAN}╔══════════════════════════════════════════════════════════════╗")
    print( "║                       DIAGNOSIS REPORT                      ║")
    print(f"╚══════════════════════════════════════════════════════════════╝{RESET}")

    print(f"\n  {BOLD}Patient :{RESET} {patient['name']}    {BOLD}Age:{RESET} {patient['age']}")
    print(f"  {BOLD}Symptoms entered ({len(symptoms)}):{RESET}")
    for s in sorted(symptoms):
        print(f"    • {ALL_SYMPTOMS.get(s, s)}")

    if not matches:
        # ── Rule : no match ────────────────────────────────────────
        print(f"\n  {BOLD}Result :{RESET} No specific condition was matched with the "
              "provided symptoms.")
        print("  Please consult a healthcare professional for a proper evaluation.")
        return

    print(f"\n  {BOLD}Matched Diagnosis/Diagnoses ({len(matches)}):{RESET}")
    for i, rule in enumerate(matches, start=1):
        colour = URGENCY_STYLE.get(rule["urgency"], "")
        print(f"\n  {BOLD}{'─'*60}{RESET}")
        print(f"  [{i}] {BOLD}{rule['diagnosis']}{RESET}")
        print(f"      Urgency  : {colour}{BOLD}{rule['urgency']}{RESET}")
        # Show matched required and optional symptoms
        req_hit = rule["required"] & symptoms
        opt_hit = rule["optional"] & symptoms
        print(f"      Key indicators : {', '.join(ALL_SYMPTOMS[s] for s in req_hit)}")
        if opt_hit:
            print(f"      Supporting     : {', '.join(ALL_SYMPTOMS[s] for s in opt_hit)}")
        print(f"\n      {BOLD}Recommended Action:{RESET}")
        # Word-wrap advice to 60 chars
        words = rule["advice"].split()
        line, lines = "", []
        for w in words:
            if len(line) + len(w) + 1 > 60:
                lines.append(line)
                line = w
            else:
                line = (line + " " + w).strip()
        if line:
            lines.append(line)
        for ln in lines:
            print(f"      {ln}")

    print(f"\n  {'─'*60}")
    print(f"  {BOLD}NOTE:{RESET} If symptoms are severe or rapidly worsening,")
    print( "  seek emergency care without delay.")


# ─────────────────────────────────────────────────────────────────
#  MAIN LOOP
# ─────────────────────────────────────────────────────────────────
def run_agent():
    print_banner()

    while True:
        # ── Step 1 : Collect patient info ─────────────────────────
        patient = collect_patient_info()

        # ── Step 2 : Display symptom menu ─────────────────────────
        keys = show_symptom_menu()

        # ── Step 3 : Collect symptoms (Percepts) ──────────────────
        symptoms = collect_symptoms(keys)

        if not symptoms:
            print("\n  [INFO] No symptoms selected. Please try again.")
        else:
            # ── Step 4 : Apply inference engine ───────────────────
            matches = match_rules(symptoms)

            # ── Step 5 : Output decisions ─────────────────────────
            print_results(patient, symptoms, matches)

        # ── Continue? ─────────────────────────────────────────────
        print(f"\n{BOLD}─── Run another check? (y/n) ─────────────────────────────────{RESET}")
        again = input("  > ").strip().lower()
        if again != "y":
            print(f"\n{CYAN}Thank you for using MediAgent. Stay healthy! 🏥{RESET}\n")
            break


# ─────────────────────────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    run_agent()
