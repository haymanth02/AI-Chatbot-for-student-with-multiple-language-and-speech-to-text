import pandas as pd
import random
import json
from googletrans import Translator

# ==========================================
# INITIALIZE TRANSLATOR
# ==========================================
translator = Translator()

# ==========================================
# FULL COLLEGE KNOWLEDGE BASE
# (EDIT THIS WITH YOUR REAL DATA)
# ==========================================
college_data = {
    "attendance": "Students must maintain at least 75% attendance to be eligible for semester exams.",
    "fees": "The fee structure varies by department and can be paid online or at the accounts office.",
    "library": "The library is located in Block A and provides books, journals, and digital resources.",
    "hostel": "Hostel facilities are available with separate accommodations for boys and girls.",
    "placements": "The placement cell provides training, internships, and job opportunities with top companies.",
    "exam": "Exams are conducted semester-wise along with internal assessments.",
    "transport": "College buses cover major city areas with fixed routes and timings.",
    "canteen": "The canteen offers hygienic and affordable food for students.",
    "admission": "Admissions are based on merit and entrance exam scores.",
    "scholarship": "Scholarships are provided based on merit, category, and financial need.",
    "wifi": "The campus provides free WiFi access for students.",
    "lab": "Laboratories are equipped with modern equipment for practical learning.",
    "faculty": "Highly qualified and experienced faculty members are available in all departments.",
    "results": "Exam results are published on the college website.",
    "id_card": "Students must carry their ID cards at all times inside campus.",
    "uniform": "Students are required to follow the dress code prescribed by the college.",
    "leave": "Leave requests must be submitted through the department in advance.",
    "internship": "Internship opportunities are provided through the placement cell.",
    "projects": "Final year students must complete a project as part of their curriculum.",
    "events": "The college conducts cultural and technical events every year.",
    "clubs": "Various student clubs are available including coding, cultural, and sports clubs.",
    "sports": "Sports facilities include cricket, football, basketball, and indoor games.",
    "ragging": "Ragging is strictly prohibited and punishable.",
    "certificate": "Certificates can be requested from the administrative office.",
    "bonafide": "Bonafide certificates are issued upon request.",
    "tc": "Transfer certificates are issued after course completion.",
    "revaluation": "Students can apply for revaluation after results are announced.",
    "arrears": "Students with arrears must reappear in supplementary exams.",
    "departments": "The college offers departments like CSE, ECE, MECH, CIVIL, and IT.",
    "timings": "College timings are typically from 9 AM to 4 PM.",
    "holidays": "Holidays are announced as per academic calendar.",
    "placement_training": "Soft skills and aptitude training are provided for placements.",
    "top_companies": "Top companies like TCS, Infosys, and Wipro visit the campus."
}

# ==========================================
# QUESTION PATTERNS
# ==========================================
question_templates = [
    "What is {}?",
    "Explain {}",
    "Tell me about {}",
    "Give details about {}",
    "How does {} work?",
    "Why is {} important?",
    "Where can I find {}?",
    "Can you describe {}?",
    "What should I know about {}?"
]

prefixes = ["", "Please", "Can you", "Kindly", "I want to know"]
suffixes = ["", "in detail", "briefly", "clearly", "for students"]

# ==========================================
# GENERATE DATASET
# ==========================================
dataset = []

print("🔄 Generating dataset...")

for topic, answer in college_data.items():
    for template in question_templates:
        base_question = template.format(topic)

        for _ in range(4):  # increase for bigger dataset
            question = f"{random.choice(prefixes)} {base_question} {random.choice(suffixes)}".strip()

            # ==========================================
            # TRANSLATE TO TAMIL
            # ==========================================
            try:
                question_tamil = translator.translate(question, src='en', dest='ta').text
                answer_tamil = translator.translate(answer, src='en', dest='ta').text
            except:
                question_tamil = ""
                answer_tamil = ""

            dataset.append({
                "question_en": question,
                "question_ta": question_tamil,
                "answer_en": answer,
                "answer_ta": answer_tamil,
                "category": topic
            })

# ==========================================
# SAVE DATASET
# ==========================================
df = pd.DataFrame(dataset)

df.to_csv("college_chatbot_multilingual.csv", index=False)

with open("college_chatbot_multilingual.json", "w", encoding="utf-8") as f:
    json.dump(dataset, f, indent=4, ensure_ascii=False)

print("✅ Dataset Generated Successfully!")
print("📊 Total samples:", len(dataset))
print("📁 Files saved:")
print(" - college_chatbot_multilingual.csv")
print(" - college_chatbot_multilingual.json")