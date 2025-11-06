# Simple Expert System for Disease Detection
# Uses symptoms entered by the user to suggest possible diseases
# using a forward chaining approach.

def disease_diagnosis():
    facts = []
    possible_diseases = []

    symptoms = input("Enter your symptoms (comma separated): ").lower().split(",")
    facts.extend([s.strip() for s in symptoms])

    rules = [
        ({"if": ["fever", "cough", "fatigue"], 
         "then": ["Flu", "COVID-19"]}),

        ({"if": ["fever", "headache", "nausea"], 
         "then": ["Malaria"]}),

        ({"if": ["fever", "rash", "joint pain"], 
         "then": ["Dengue"]}),

        ({"if": ["chest pain", "shortness of breath"], 
         "then": ["Heart Disease"]}),

        ({"if": ["thirst", "frequent urination", "fatigue"], 
         "then": ["Diabetes"]}),

        ({"if": ["abdominal pain", "diarrhea", "vomiting"], 
         "then": ["Food Poisoning"]})
    ]

    new_facts = True
    while new_facts:
        new_facts = False
        for rule in rules:
            if all(symptom in facts for symptom in rule["if"]):
                for disease in rule["then"]:
                    if disease not in possible_diseases:
                        possible_diseases.append(disease)
                        new_facts = True

    if possible_diseases:
        print("\nBased on your symptoms, possible diseases are:")
        for i, d in enumerate(possible_diseases, 1):
            print(f"{i}. {d}")
    else:
        print("\nNo specific disease could be identified. Please consult a doctor.")

if __name__ == "__main__":
    disease_diagnosis()
