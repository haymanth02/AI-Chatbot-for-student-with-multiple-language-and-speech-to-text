from flask import Flask, render_template, request, jsonify, redirect, url_for, session
import pandas as pd
from difflib import get_close_matches
from googletrans import Translator

app = Flask(__name__)
app.secret_key = "my_secret_key_123"  # Required for sessions

# ==========================
# MOCK USER DATABASE (For demonstration)
# ==========================
# In a real app, this would be a real database like SQL
users_db = {
    "test@test.com": "123"  # Default user for testing
}

# ==========================
# LOAD DATASET
# ==========================
df = pd.read_csv("college_chatbot_multilingual.csv")
df['question_en'] = df['question_en'].astype(str).str.lower()
translator = Translator()

# ==========================
# CHATBOT FUNCTION
# ==========================
def get_response(user_input, lang):
    try:
        if lang == "ta":
            user_input_en = translator.translate(user_input, src='ta', dest='en').text
        elif lang == "hi":
            user_input_en = translator.translate(user_input, src='hi', dest='en').text
        else:
            user_input_en = user_input
    except:
        user_input_en = user_input

    user_input_en = user_input_en.lower()

    for i, row in df.iterrows():
        if row['category'] in user_input_en:
            answer_en = row['answer_en']
            break
    else:
        questions = df['question_en'].tolist()
        match = get_close_matches(user_input_en, questions, n=1, cutoff=0.5)
        if match:
            answer_en = df[df['question_en'] == match[0]]['answer_en'].values[0]
        else:
            answer_en = "Sorry, I don't have that information."

    try:
        if lang == "ta":
            return translator.translate(answer_en, dest='ta').text
        elif lang == "hi":
            return translator.translate(answer_en, dest='hi').text
        else:
            return answer_en
    except:
        return answer_en

# ==========================
# ROUTES
# ==========================

# 1. Landing Page
@app.route("/")
def home():
    return render_template("home.html")

# 2. Login Page (GET to show form, POST to process login)
@app.route("/login", methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Check if user exists and password matches
        if email in users_db and users_db[email] == password:
            session['user'] = email  # Set session
            return redirect(url_for('chat_interface'))
        else:
            return render_template("login.html", error="Invalid email or password.")
            
    return render_template("login.html")

# 3. Signup Page
@app.route("/signup", methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        if email in users_db:
            return render_template("signup.html", error="Email already exists.")
        
        users_db[email] = password  # Save new user
        return redirect(url_for('login'))
        
    return render_template("signup.html")

# 4. Logout
@app.route("/logout")
def logout():
    session.pop('user', None)
    return redirect(url_for('home'))

# 5. Chatbot Interface (PROTECTED)
@app.route("/chat-interface")
def chat_interface():
    # If user is not logged in, force redirect to login
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template("index.html")

# 6. Chat API
@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_input = data.get("message", "")
    lang = data.get("lang", "en")
    response = get_response(user_input, lang)
    return jsonify({"response": response})


# ... existing imports and code ...

# ==========================
# NEW ROUTES FOR EXTRA PAGES
# ==========================

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/faq")
def faq():
    return render_template("faq.html")

# ... existing routes ...
# ==========================
# RUN
# ==========================
if __name__ == "__main__":
    app.run(debug=True)