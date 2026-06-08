import streamlit as st

# -------------------------------
# 🌐 Multi-language Support
# -------------------------------
LANGUAGES = {
    "English": {
        "title": "🚨 ResQAI 360 - Emergency Response",
        "tips": [
            "Stay calm and alert",
            "Call emergency services immediately",
            "Keep exits clear",
            "Have a first aid kit",
            "Share your location with trusted contacts",
            "Lock doors and windows",
            "Avoid unsafe areas at night",
            "Prepare an emergency kit with water and food"
        ],
        "categories": ["Fire", "Medical", "Crime", "Disaster", "Safety Tips"],
        "quiz_title": "Emergency Preparedness Quiz",
        "trusted_contacts": "Trusted Contacts",
        "add_contact": "Add Contact",
        "contacts_list": "Your Saved Contacts",
        "quick_numbers": {
            "Police": "100",
            "Fire Brigade": "101",
            "Ambulance": "102",
            "Women Helpline": "1091",
            "Child Helpline": "1098",
            "Disaster Helpline": "108"
        }
    },
    "Hindi": {
        "title": "🚨 ResQAI 360 - आपातकालीन सहायता",
        "tips": [
            "शांत रहें और सतर्क रहें",
            "तुरंत आपातकालीन सेवाओं को कॉल करें",
            "निकास साफ रखें",
            "प्राथमिक चिकित्सा किट रखें",
            "अपना स्थान विश्वसनीय संपर्कों के साथ साझा करें",
            "दरवाजे और खिड़कियाँ बंद रखें",
            "रात में असुरक्षित क्षेत्रों से बचें",
            "पानी और भोजन के साथ आपातकालीन किट तैयार करें"
        ],
        "categories": ["आग", "चिकित्सा", "अपराध", "आपदा", "सुरक्षा सुझाव"],
        "quiz_title": "आपातकालीन तैयारी क्विज़",
        "trusted_contacts": "विश्वसनीय संपर्क",
        "add_contact": "संपर्क जोड़ें",
        "contacts_list": "आपके सहेजे गए संपर्क",
        "quick_numbers": {
            "पुलिस": "100",
            "दमकल": "101",
            "एम्बुलेंस": "102",
            "महिला हेल्पलाइन": "1091",
            "बाल हेल्पलाइन": "1098",
            "आपदा हेल्पलाइन": "108"
        }
    }
    # You can add Bengali, Tamil, Spanish, French here as in earlier drafts
}

# -------------------------------
# 📝 Emergency Advice
# -------------------------------
ADVICE = {
    "Fire": ["Call Fire Brigade (101)", "Use extinguisher if safe", "Evacuate immediately", "Cover nose with cloth"],
    "Medical": ["Call Ambulance (102)", "Provide first aid", "Stay with patient", "Keep medical history handy"],
    "Crime": ["Call Police (100)", "Stay safe, avoid confrontation", "Note details for report", "Alert trusted contacts"],
    "Disaster": ["Follow government alerts", "Move to safe zone", "Keep emergency kit ready", "Stay connected via radio"]
   }

# -------------------------------
# 🎯 Quiz Section
# -------------------------------
QUIZ = [
    {"q": "What number do you dial for fire emergency in India?", "options": ["100", "101", "102"], "answer": "101"},
    {"q": "What should you do first in a medical emergency?", "options": ["Run away", "Call ambulance", "Ignore"], "answer": "Call ambulance"},
    {"q": "Which kit is essential at home?", "options": ["First aid kit", "Cooking kit", "Tool kit"], "answer": "First aid kit"},
    {"q": "What is the police emergency number in India?", "options": ["100", "101", "102"], "answer": "100"},
    {"q": "What should you do during an earthquake?", "options": ["Stay indoors under table", "Run outside immediately", "Ignore"], "answer": "Stay indoors under table"},
    {"q": "Which color is often used for fire alerts?", "options": ["Red", "Blue", "Green"], "answer": "Red"},
    {"q": "What is the ambulance number in India?", "options": ["101", "102", "108"], "answer": "102"},
    {"q": "What should you avoid during floods?", "options": ["Crossing water", "Listening to alerts", "Carrying essentials"], "answer": "Crossing water"},
    {"q": "Who should you share your location with?", "options": ["Strangers", "Trusted contacts", "Nobody"], "answer": "Trusted contacts"},
    {"q": "What is the best way to stay safe at night?", "options": ["Walk in dark alleys", "Stay in lit areas", "Ignore surroundings"], "answer": "Stay in lit areas"}
]

# -------------------------------
# 📱 Trusted Contacts (Stored in Session)
# -------------------------------
if "contacts" not in st.session_state:
    st.session_state["contacts"] = []

# -------------------------------
# 🚀 App Layout with Tabs
# -------------------------------
st.sidebar.title("🌐 Language")
lang_choice = st.sidebar.radio("Choose Language", list(LANGUAGES.keys()))
lang = LANGUAGES[lang_choice]

st.title(lang["title"])

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "🏠 Home", "🆘 Emergency Advice", "📝 Quiz", "📱 Trusted Contacts", "📊 Preparedness Tracker", "📂 Resource Hub"
])

# Home Tab
with tab1:
    st.subheader("☁️ Safety Tips")
    for tip in lang["tips"]:
        st.write(f"- {tip}")

    st.subheader("📞 Quick Access Numbers")
    for name, num in lang["quick_numbers"].items():
        st.write(f"**{name}:** [{num}](tel:{num})")

# Emergency Advice Tab
with tab2:
    category = st.selectbox("Select Emergency Type", lang["categories"])
    if category in ADVICE:
        st.write("### Advice:")
        for tip in ADVICE[category]:
            st.write(f"- {tip}")

# Quiz Tab
with tab3:
    score = 0
    for i, q in enumerate(QUIZ):
        st.write(f"**Q{i+1}: {q['q']}**")
        ans = st.radio("Choose:", q["options"], key=f"q{i}")
        if ans == q["answer"]:
            score += 1
    st.write(f"✅ Your Score: {score}/{len(QUIZ)}")

# Trusted Contacts Tab
with tab4:
    new_contact = st.text_input(lang["add_contact"])
    if st.button("Save Contact"):
        if new_contact:
            st.session_state["contacts"].append(new_contact)
    st.write(f"### {lang['contacts_list']}")
    for c in st.session_state["contacts"]:
        st.write(f"- {c}")

# Preparedness Tracker Tab
with tab5:
    st.subheader("📊 Preparedness Checklist")
    items = [
        "First aid kit ready",
        "Emergency numbers saved",
        "Flashlight and batteries",
        "Water and food supplies",
        "Trusted contacts updated",
	"Ventillation",
	"Working Radio",
	"Live location shared to trusted people"
    ]
    completed = 0
    for i, item in enumerate(items):
        if st.checkbox(item, key=f"prep{i}"):
            completed += 1
    st.progress(completed / len(items))
    st.write(f"✅ Preparedness: {completed}/{len(items)} items checked")

# Resource Hub Tab
with tab6:
    st.subheader("📂 Resource Hub")
    st.write("- [NDMA India](https://ndma.gov.in)")
    st.write("- [WHO Emergency Preparedness](https://www.who.int/emergencies)")
    st.write("- [Red Cross Safety Resources](https://www.redcross.org/get-help/how-to-prepare-for-emergencies.html)")
   

