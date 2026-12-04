
from extension import db
from app.models.expert_model import Category, Knowledge
from run import app


knowledge_data = [
    # GENERAL HEALTH
    {
        "category": "General Health",
        "title": "How to Maintain Good Overall Health",
        "content": (
            "Maintaining good health involves eating a balanced diet, "
            "drinking sufficient water, exercising regularly, sleeping "
            "adequately, managing stress, and attending appropriate "
            "preventive medical checkups. Avoid smoking and limit "
            "alcohol consumption. Seek professional advice when "
            "experiencing persistent or concerning symptoms."
        ),
        "keywords": "healthy lifestyle, good health, wellness, maintain health, health tips"
    },
    {
        "category": "General Health",
        "title": "Why Regular Health Checkups Are Important",
        "content": (
            "Regular health checkups can help identify certain health "
            "conditions before symptoms become noticeable. A healthcare "
            "professional may assess blood pressure, weight, medical "
            "history, and recommend appropriate screening tests based "
            "on age, risk factors, and personal circumstances."
        ),
        "keywords": "health checkup, medical examination, screening, preventive care"
    },

    # COMMON ILLNESSES
    {
        "category": "Symptoms and Illness",
        "title": "Understanding Common Cold Symptoms",
        "content": (
            "The common cold is a viral respiratory infection that may "
            "cause a runny nose, sneezing, sore throat, cough, and "
            "mild fatigue. Rest, fluids, and symptom relief may help. "
            "Seek medical advice if symptoms worsen, persist, or "
            "include difficulty breathing or other concerning signs."
        ),
        "keywords": "common cold, runny nose, sneezing, cough, sore throat"
    },
    {
        "category": "Symptoms and Illness",
        "title": "Understanding Fever and What to Do",
        "content": (
            "Fever is an increase in body temperature that can occur "
            "with infections and other illnesses. Rest, drink fluids, "
            "and monitor symptoms. Seek medical advice for persistent "
            "or worsening fever. Infants, people with serious medical "
            "conditions, and people with warning signs need prompt "
            "medical assessment. Confusion, seizures, or difficulty "
            "breathing require emergency care."
        ),
        "keywords": "fever, high temperature, temperature, chills, febrile"
    },
    {
        "category": "Symptoms and Illness",
        "title": "Understanding Headaches",
        "content": (
            "Headaches can have many causes, including dehydration, "
            "stress, lack of sleep, migraine, or illness. Rest, fluids, "
            "and identifying triggers may help some headaches. A sudden "
            "severe headache, headache with weakness, confusion, fever "
            "and stiff neck, or headache following a serious injury "
            "requires urgent medical evaluation."
        ),
        "keywords": "headache, migraine, head pain, severe headache"
    },
    {
        "category": "Symptoms and Illness",
        "title": "Understanding Stomach Pain",
        "content": (
            "Stomach or abdominal pain can result from indigestion, "
            "infection, constipation, or many other conditions. The "
            "location, duration, and severity can help a clinician "
            "evaluate the cause. Severe or worsening pain, a rigid "
            "abdomen, vomiting blood, fainting, or blood in stool "
            "requires urgent medical attention."
        ),
        "keywords": "stomach pain, abdominal pain, stomachache, indigestion"
    },
    {
        "category": "Symptoms and Illness",
        "title": "Understanding Diarrhea and Dehydration",
        "content": (
            "Diarrhea causes frequent loose stools and can lead to "
            "dehydration. Oral rehydration solution can help replace "
            "lost water and electrolytes. Seek medical attention "
            "for blood in stool, severe abdominal pain, persistent "
            "vomiting, signs of dehydration, or symptoms that "
            "are severe or prolonged."
        ),
        "keywords": "diarrhea, loose stool, dehydration, oral rehydration, stomach infection"
    },
    {
        "category": "Symptoms and Illness",
        "title": "Understanding Cough and Breathing Symptoms",
        "content": (
            "A cough may occur with respiratory infections, allergies, "
            "asthma, or other conditions. Rest and adequate fluids "
            "may provide comfort. A persistent cough should be assessed "
            "by a healthcare professional. Severe breathing difficulty, "
            "blue or gray lips, or chest pain requires emergency care."
        ),
        "keywords": "cough, breathing problems, respiratory infection, shortness of breath"
    },

    # FIRST AID AND EMERGENCIES
    {
        "category": "First Aid and Emergencies",
        "title": "What to Do During a Medical Emergency",
        "content": (
            "If someone has a life-threatening condition, contact "
            "local emergency services immediately. Follow dispatcher "
            "instructions. Do not move someone with a suspected serious "
            "spinal injury unless there is immediate danger. If the "
            "person is unresponsive and not breathing normally, begin "
            "CPR and use an AED if available, following training "
            "or dispatcher guidance."
        ),
        "keywords": "medical emergency, emergency help, urgent care, CPR, unconscious"
    },
    {
        "category": "First Aid and Emergencies",
        "title": "Basic First Aid for Minor Burns",
        "content": (
            "For a minor thermal burn, cool the affected area under "
            "cool running water for 20 minutes. Remove jewelry or "
            "tight items before swelling develops, if safe. Do not "
            "apply ice, butter, or toothpaste. Cover loosely with "
            "a clean non-stick dressing. Serious, large, chemical, "
            "electrical, facial, or deep burns require urgent medical care."
        ),
        "keywords": "burn, first aid burn, scald, hot water burn"
    },
    {
        "category": "First Aid and Emergencies",
        "title": "Recognizing Signs of a Stroke",
        "content": (
            "Stroke warning signs can include sudden facial drooping, "
            "weakness or numbness on one side, difficulty speaking, "
            "vision changes, loss of balance, or a sudden severe "
            "headache. Call emergency services immediately. Note "
            "when symptoms began. Do not wait for symptoms to resolve "
            "or give food, drink, or medication."
        ),
        "keywords": "stroke, face drooping, weakness, speech difficulty, FAST"
    },
    {
        "category": "First Aid and Emergencies",
        "title": "Recognizing Signs of a Heart Attack",
        "content": (
            "Heart attack warning signs may include chest pressure "
            "or pain, discomfort in the arm, back, neck or jaw, "
            "shortness of breath, sweating, nausea, or dizziness. "
            "Symptoms can vary. Seek emergency medical assistance "
            "immediately and follow dispatcher instructions. "
            "Do not drive yourself if emergency help is available."
        ),
        "keywords": "heart attack, chest pain, cardiac emergency, heart symptoms"
    },

    # MEDICAL CARE
    {
        "category": "Medical Care",
        "title": "When Should You Visit a Doctor",
        "content": (
            "Consider visiting a healthcare professional for symptoms "
            "that persist, worsen, recur, interfere with daily life, "
            "or cause concern. Seek urgent care for severe pain, "
            "significant dehydration, high-risk symptoms, or rapid "
            "deterioration. Emergency symptoms such as severe "
            "breathing difficulty, stroke signs, or major bleeding "
            "require immediate emergency assistance."
        ),
        "keywords": "visit doctor, see a doctor, medical consultation, when to seek medical care"
    },
    {
        "category": "Medical Care",
        "title": "How to Prepare for a Doctor Appointment",
        "content": (
            "Before a medical appointment, write down your symptoms, "
            "when they began, their severity, and what makes them "
            "better or worse. Bring your medication list, allergies, "
            "medical history, and relevant test results. Prepare "
            "questions and explain your concerns honestly."
        ),
        "keywords": "doctor appointment, medical consultation, prepare for doctor, symptoms list"
    },
    {
        "category": "Medical Care",
        "title": "How to Describe Symptoms to a Doctor",
        "content": (
            "Describe where symptoms occur, when they started, "
            "how often they happen, their severity, and whether "
            "they are changing. Mention associated symptoms, "
            "medications, allergies, and relevant medical history. "
            "Avoid withholding information that may affect care."
        ),
        "keywords": "describe symptoms, explain symptoms, doctor communication, medical history"
    },

    # MEDICATION SAFETY
    {
        "category": "Medication Safety",
        "title": "How to Use Medication Safely",
        "content": (
            "Use medication according to instructions from a qualified "
            "healthcare professional or the product label. Check the "
            "correct medicine, dose, timing, and route. Do not share "
            "prescription medication, exceed recommended doses, or "
            "combine medicines without checking for interactions. "
            "Ask a pharmacist if you are unsure."
        ),
        "keywords": "medication safety, medicine dosage, taking medicine, drug interactions"
    },
    {
        "category": "Medication Safety",
        "title": "Why You Should Not Take Antibiotics Without Medical Advice",
        "content": (
            "Antibiotics treat certain bacterial infections, not "
            "viral illnesses such as most colds and flu. Taking "
            "antibiotics unnecessarily can cause side effects and "
            "contribute to antibiotic resistance. Use antibiotics "
            "only when prescribed or directed by an appropriate "
            "healthcare professional, and follow their instructions."
        ),
        "keywords": "antibiotics, antibiotic resistance, bacterial infection, unnecessary antibiotics"
    },

    # NUTRITION
    {
        "category": "Nutrition and Diet",
        "title": "How to Maintain a Balanced Diet",
        "content": (
            "A balanced diet generally includes vegetables, fruits, "
            "whole grains, protein sources, and appropriate amounts "
            "of healthy fats. Limit excessive salt, added sugars, "
            "and highly processed foods. Nutritional needs vary "
            "according to age, health, activity, and medical conditions."
        ),
        "keywords": "balanced diet, healthy eating, nutrition, healthy food, diet"
    },
    {
        "category": "Nutrition and Diet",
        "title": "How to Stay Hydrated",
        "content": (
            "Drink fluids regularly throughout the day. Water is "
            "usually a good choice. Fluid needs depend on activity, "
            "climate, age, and health. Hot weather and exercise "
            "may increase needs. People with heart or kidney "
            "conditions may have prescribed fluid restrictions "
            "and should follow medical advice."
        ),
        "keywords": "hydration, drink water, dehydration prevention, fluids"
    },
    {
        "category": "Nutrition and Diet",
        "title": "Understanding Healthy Weight Management",
        "content": (
            "Healthy weight management focuses on sustainable "
            "habits such as balanced nutrition, physical activity, "
            "sleep, and behavioral support. Avoid extreme diets "
            "and unverified weight-loss products. A healthcare "
            "professional or registered dietitian can help create "
            "a plan suited to individual health needs."
        ),
        "keywords": "weight management, healthy weight, weight loss, obesity prevention"
    },

    # MENTAL HEALTH
    {
        "category": "Mental Health",
        "title": "How to Manage Everyday Stress",
        "content": (
            "Stress management strategies may include regular "
            "physical activity, adequate sleep, relaxation exercises, "
            "breaking tasks into smaller steps, social support, "
            "and taking restorative breaks. If stress becomes "
            "persistent or interferes with daily life, consider "
            "speaking with a qualified mental health professional."
        ),
        "keywords": "stress, stress management, anxiety, relaxation, emotional wellness"
    },
    {
        "category": "Mental Health",
        "title": "Understanding Depression",
        "content": (
            "Depression is a mental health condition that may involve "
            "persistent low mood, loss of interest, changes in sleep "
            "or appetite, fatigue, difficulty concentrating, or "
            "feelings of hopelessness. It is treatable. A healthcare "
            "professional can assess symptoms and discuss treatment "
            "options. If someone may harm themselves, seek immediate "
            "crisis or emergency support and stay with them if safe."
        ),
        "keywords": "depression, low mood, sadness, mental illness, hopelessness"
    },
    {
        "category": "Mental Health",
        "title": "How to Support Someone Experiencing Mental Health Difficulties",
        "content": (
            "Listen without judgment, acknowledge the person's "
            "feelings, and ask how you can help. Encourage "
            "professional support when appropriate. Avoid dismissing "
            "their concerns or promising secrecy when there is "
            "immediate danger. If they are at risk of harming "
            "themselves or others, seek urgent professional help."
        ),
        "keywords": "mental health support, helping someone, emotional support, psychological help"
    },

    # SLEEP AND EXERCISE
    {
        "category": "Sleep and Exercise",
        "title": "How to Improve Sleep Quality",
        "content": (
            "Improve sleep by keeping a consistent sleep schedule, "
            "creating a quiet and comfortable bedroom, limiting "
            "caffeine late in the day, and reducing stimulating "
            "activities before bedtime. Persistent insomnia, "
            "loud snoring with breathing pauses, or daytime "
            "sleepiness should be discussed with a clinician."
        ),
        "keywords": "sleep, insomnia, sleep quality, better sleep, sleep habits"
    },
    {
        "category": "Sleep and Exercise",
        "title": "Benefits of Regular Physical Activity",
        "content": (
            "Regular physical activity can support cardiovascular "
            "health, strength, mobility, mood, and sleep. Adults "
            "are generally encouraged to work toward at least "
            "150 minutes of moderate aerobic activity per week "
            "and muscle strengthening on two days, adapted to "
            "their abilities and medical circumstances. Begin "
            "gradually if inactive."
        ),
        "keywords": "exercise, physical activity, fitness, workout, healthy lifestyle"
    },

    # PREVENTIVE HEALTH
    {
        "category": "Preventive Health",
        "title": "How Vaccination Helps Prevent Disease",
        "content": (
            "Vaccines train the immune system to recognize "
            "specific infections and reduce the risk of illness "
            "and complications. Recommended vaccines depend "
            "on age, medical history, occupation, travel, and "
            "local guidance. Consult a healthcare professional "
            "or vaccination clinic about appropriate immunizations."
        ),
        "keywords": "vaccination, vaccines, immunization, disease prevention"
    },
    {
        "category": "Preventive Health",
        "title": "How to Prevent the Spread of Common Infections",
        "content": (
            "Reduce infection spread by washing hands regularly, "
            "covering coughs and sneezes, improving ventilation, "
            "staying home when ill when possible, and following "
            "recommended vaccination guidance. Seek medical "
            "advice when symptoms are severe or you are at "
            "higher risk of complications."
        ),
        "keywords": "infection prevention, hygiene, handwashing, contagious disease"
    },
]


def seed_knowledge():
    with app.app_context():
        created = 0

        for item in knowledge_data:
            category = Category.query.filter_by(
                name=item["category"]
            ).first()

            if category is None:
                category = Category(name=item["category"])
                db.session.add(category)
                db.session.flush()

            existing = Knowledge.query.filter_by(
                title=item["title"],
                category_id=category.id
            ).first()

            if existing:
                continue

            knowledge = Knowledge(
                title=item["title"],
                content=item["content"],
                keywords=item["keywords"],
                category_id=category.id
            )

            db.session.add(knowledge)
            created += 1

        db.session.commit()

        print(f"Health knowledge seeding complete. Created {created} records.")


if __name__ == "__main__":
    seed_knowledge()
