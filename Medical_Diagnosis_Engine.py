# =========================================================
# MEDICAL DIAGNOSIS REASONING ENGINE
# =========================================================


# =========================================================
# CO1: Agent Model, Knowledge Representation
# =========================================================

class Disease:

    def __init__(
        self,
        name,
        prior_probability,
        symptoms,
        risk_level,
        preferred_gender,
        age_group,
        medicines
    ):

        self.name = name

        self.prior_probability = prior_probability

        self.symptoms = symptoms

        self.risk_level = risk_level

        self.preferred_gender = preferred_gender

        self.age_group = age_group

        self.medicines = medicines


# =========================================================
# DISEASE KNOWLEDGE BASE
# =========================================================

diseases = [

    Disease(
        "COVID-19",
        0.05,

        {
            "fever": 0.9,
            "cough": 0.85,
            "fatigue": 0.7,
            "headache": 0.5,
            "vomiting": 0.2
        },

        "HIGH",
        "both",
        "adult",

        [
            "Paracetamol 650mg",
            "Vitamin C Tablets",
            "Steam Inhalation",
            "Isolation and Rest"
        ]
    ),

    Disease(
        "Flu",
        0.10,

        {
            "fever": 0.8,
            "cough": 0.7,
            "fatigue": 0.6,
            "headache": 0.6
        },

        "MEDIUM",
        "both",
        "all",

        [
            "Crocin",
            "Benadryl Syrup",
            "Warm Fluids",
            "Bed Rest"
        ]
    ),

    Disease(
        "Malaria",
        0.03,

        {
            "fever": 0.95,
            "vomiting": 0.75,
            "fatigue": 0.8,
            "headache": 0.7
        },

        "HIGH",
        "both",
        "adult",

        [
            "Lariago Tablets",
            "ORS Solution",
            "Dolo 650",
            "Mosquito Protection"
        ]
    ),

    Disease(
        "Pneumonia",
        0.04,

        {
            "fever": 0.85,
            "cough": 0.9,
            "fatigue": 0.65,
            "chest_pain": 0.7
        },

        "HIGH",
        "male",
        "senior",

        [
            "Azithromycin",
            "Nebulizer",
            "Oxygen Support",
            "Hospital Monitoring"
        ]
    ),

    Disease(
        "Dengue",
        0.04,

        {
            "fever": 0.92,
            "headache": 0.8,
            "vomiting": 0.6,
            "body_pain": 0.85
        },

        "HIGH",
        "both",
        "adult",

        [
            "Papaya Leaf Juice",
            "ORS",
            "Fluid Intake",
            "Platelet Monitoring"
        ]
    ),

    Disease(
        "Typhoid",
        0.03,

        {
            "fever": 0.88,
            "fatigue": 0.7,
            "vomiting": 0.5,
            "headache": 0.6
        },

        "MEDIUM",
        "both",
        "adult",

        [
            "Ciprofloxacin",
            "Soft Diet",
            "Hydration",
            "Complete Rest"
        ]
    ),

    Disease(
        "Asthma",
        0.02,

        {
            "cough": 0.7,
            "chest_pain": 0.6,
            "fatigue": 0.5
        },

        "MEDIUM",
        "both",
        "all",

        [
            "Asthalin Inhaler",
            "Nebulization",
            "Breathing Exercises",
            "Avoid Dust Exposure"
        ]
    )
]


# =========================================================
# CO2: BFS, Heuristic Design and Evaluation
# =========================================================

def heuristic_score(disease, patient_symptoms):

    score = 0

    for symptom in patient_symptoms:

        if symptom in disease.symptoms:

            score += disease.symptoms[symptom]

    return score


def search_possible_diseases(patient_symptoms):

    results = []

    for disease in diseases:

        score = heuristic_score(
            disease,
            patient_symptoms
        )

        results.append((disease, score))

    results.sort(
        key=lambda x: x[1],
        reverse=True
    )

    return results


# =========================================================
# MATCH COUNT FUNCTION
# =========================================================

def total_matches(disease, patient_symptoms):

    count = 0

    for symptom in patient_symptoms:

        if symptom in disease.symptoms:

            count += 1

    return count


# =========================================================
# CO3: CSP Modeling, Constraint Propagation
# =========================================================

def apply_constraints(
    disease,
    patient_symptoms,
    age,
    gender
):

    if disease.name == "Pneumonia":

        if "cough" not in patient_symptoms:

            return False

    if disease.name == "COVID-19":

        if "cough" not in patient_symptoms:

            return False

    if disease.age_group == "senior":

        if age < 60:

            return False

    if (
        disease.preferred_gender != "both"
        and disease.preferred_gender != gender
    ):

        return False

    return True


# =========================================================
# CO5: Bayes Rule, Bayesian Networks
# =========================================================

def bayesian_inference(
    disease,
    patient_symptoms,
    age,
    gender
):

    probability = disease.prior_probability

    for symptom in patient_symptoms:

        if symptom in disease.symptoms:

            probability *= disease.symptoms[symptom]

    if age >= 60:

        if disease.name == "Pneumonia":

            probability *= 1.5

    if gender == "male":

        if disease.name == "Pneumonia":

            probability *= 1.2

    return probability


# =========================================================
# CO4: Utility Functions, Decision Making
# =========================================================

def intelligent_decision_agent(
    patient_symptoms,
    age,
    gender
):

    possible_diseases = search_possible_diseases(
        patient_symptoms
    )

    final_results = []

    for disease, score in possible_diseases:

        if apply_constraints(
            disease,
            patient_symptoms,
            age,
            gender
        ):

            probability = bayesian_inference(
                disease,
                patient_symptoms,
                age,
                gender
            )

            matches = total_matches(
                disease,
                patient_symptoms
            )

            final_results.append(
                (
                    disease.name,
                    probability,
                    disease.risk_level,
                    matches,
                    disease.medicines
                )
            )

    final_results.sort(
        key=lambda x: x[1],
        reverse=True
    )

    return final_results


# =========================================================
# CO6: Hybrid Architecture, Explainable Reasoning
# =========================================================

def explain_reasoning(
    patient_symptoms,
    age,
    gender,
    results
):

    print("\n================================================")

    print("AI REASONING TRACE")

    print("================================================")

    print("\nPatient Details")

    print(f"Age      : {age}")

    print(f"Gender   : {gender}")

    print("\nSymptoms:")

    for symptom in patient_symptoms:

        print("-", symptom)

    print("\nReasoning Process:")

    print("1. Symptoms collected from user")

    print("2. Heuristic search performed")

    print("3. Constraints applied")

    print("4. Age-based diagnosis checked")

    print("5. Gender-based reasoning applied")

    print("6. Bayesian probabilities calculated")

    print("7. Intelligent decision generated")

    print("\nFinal Diagnosis Results:")

    for disease, probability, risk, matches, medicines in results:

        print(f"\nDisease: {disease}")

        print(
            f"Probability Score: "
            f"{round(probability * 100, 2)}%"
        )

        print(
            f"Total Matches: "
            f"{matches}/{len(patient_symptoms)}"
        )

        print(
            f"Risk Level: {risk}"
        )


# =========================================================
# USER INPUT SECTION
# =========================================================

print("================================================")

print("MEDICAL DIAGNOSIS REASONING ENGINE")

print("================================================")

# ---------------------------------------------------------
# AGE INPUT
# ---------------------------------------------------------

age = int(input("\nEnter Patient Age: "))

# ---------------------------------------------------------
# GENDER INPUT
# ---------------------------------------------------------

gender = input(
    "Enter Gender (male/female): "
).lower()

# ---------------------------------------------------------
# AVAILABLE SYMPTOMS
# ---------------------------------------------------------

print("\nAvailable Symptoms:")

print("1. fever")
print("2. cough")
print("3. fatigue")
print("4. headache")
print("5. vomiting")
print("6. chest_pain")
print("7. body_pain")

# ---------------------------------------------------------
# SYMPTOM INPUT
# ---------------------------------------------------------

user_input = input(
    "\nEnter symptoms separated by commas: "
)

patient_symptoms = [

    symptom.strip().lower()

    for symptom in user_input.split(",")

]


# =========================================================
# EXECUTION PIPELINE
# =========================================================

results = intelligent_decision_agent(
    patient_symptoms,
    age,
    gender
)


# =========================================================
# DISPLAY AI REASONING
# =========================================================

explain_reasoning(
    patient_symptoms,
    age,
    gender,
    results
)


# =========================================================
# FINAL RESULT
# =========================================================

if len(results) > 0:

    best_disease = results[0]

    print("\n================================================")

    print("MOST PROBABLE DISEASE")

    print("================================================")

    print(f"Disease            : {best_disease[0]}")

    print("Diagnosis Result   : POSITIVE")

    print(f"Risk Level         : {best_disease[2]}")

    print(
        f"Probability Score  : "
        f"{round(best_disease[1] * 100, 2)}%"
    )

    print("\nMedicines Prescription:")

    for medicine in best_disease[4]:

        print("-", medicine)

else:

    print("\nNo matching disease found.")