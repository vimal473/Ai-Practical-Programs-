# Practical 11: Expert System for Medical Diagnosis (educational demo only)
# Knowledge base: disease -> symptoms. Inference: match score of reported symptoms.
# NOT a substitute for a real doctor.

KNOWLEDGE_BASE = {
    "Common Cold":   {"runny_nose", "sneezing", "sore_throat", "cough", "mild_fever"},
    "Influenza":     {"high_fever", "body_ache", "fatigue", "cough", "headache", "chills"},
    "COVID-19":      {"fever", "dry_cough", "loss_of_smell", "fatigue", "breathlessness"},
    "Malaria":       {"high_fever", "chills", "sweating", "headache", "nausea"},
    "Dengue":        {"high_fever", "severe_headache", "joint_pain", "rash", "eye_pain"},
    "Typhoid":       {"prolonged_fever", "abdominal_pain", "weakness", "headache", "loss_of_appetite"},
    "Migraine":      {"severe_headache", "nausea", "light_sensitivity", "visual_disturbance"},
    "Gastroenteritis": {"vomiting", "diarrhoea", "abdominal_pain", "nausea", "mild_fever"},
}

ADVICE = {
    "Common Cold": "Rest, fluids, steam inhalation.",
    "Influenza": "Rest, fluids, paracetamol; see a doctor if severe.",
    "COVID-19": "Isolate, get tested, monitor oxygen level.",
    "Malaria": "Get a blood smear / RDT test immediately.",
    "Dengue": "Get a platelet count / NS1 test; drink plenty of fluids.",
    "Typhoid": "Widal / blood culture test; consult a doctor.",
    "Migraine": "Rest in a dark, quiet room; consult a neurologist if frequent.",
    "Gastroenteritis": "Take ORS and fluids; see a doctor if it persists.",
}

ALL_SYMPTOMS = sorted({s for syms in KNOWLEDGE_BASE.values() for s in syms})

def diagnose(symptoms):
    results = []
    for disease, required in KNOWLEDGE_BASE.items():
        matched = symptoms & required
        if matched:
            score = len(matched) / len(required) * 100
            results.append((score, disease, matched))
    return sorted(results, reverse=True)

if __name__ == "__main__":
    print("=== Medical Diagnosis Expert System (demo) ===")
    print("Answer y/n for each symptom.\n")
    symptoms = set()
    for s in ALL_SYMPTOMS:
        if input(f"Do you have {s.replace('_', ' ')}? (y/n): ").strip().lower().startswith('y'):
            symptoms.add(s)
    print("\n--- Diagnosis ---")
    res = diagnose(symptoms)
    if not res:
        print("No matching disease found in the knowledge base.")
    else:
        for score, disease, matched in res[:3]:
            print(f"{disease}: {score:.0f}% match  (matched: {', '.join(sorted(matched))})")
        top = res[0]
        print(f"\nMost likely: {top[1]}")
        print("Advice:", ADVICE[top[1]])
    print("\nDisclaimer: This is an educational program. Consult a qualified doctor.")
