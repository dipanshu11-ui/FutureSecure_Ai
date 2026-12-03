import streamlit as st
import io, re, random
from datetime import datetime

# ============ SETUP ============
st.set_page_config(page_title="FutureSecure AI", layout="wide")
st.title("🚀 FutureSecure AI - Fin
# User
name = st.session_state.user_name
st.sidebar.write(f"Hi {name} 👋")

# Course Select - Video wala hi
course = st.sidebar.selectbox("Course Chuno:", [
    "Class 10", "Class 12", "B.Tech CSE", "B.Tech EC", "B.Tech ME",
    "B.Tech CE", "B.Tech EE", "BCA / MCA", "B.Com", "BA",
    "Nursing", "Law", "Govt Exam", "Other"
])
st.sidebar.success(f"Selected: {course}")

# Menu - Video wala hi
menu = st.sidebar.radio("Menu:", [
    "Dashboard", "Self Study", "Smart Lectures", "AI Guess Paper",
    "Readiness Score", "Focus Timer", "Timetable", "Notes & To-Do",
    "Career", "Placement", "Study Journal", "PYQ Analytics",
    "Chatbot", "Interview - Field Wise", "Resume + ATS Checker"
])

# ============ 1. DASHBOARD ============
if menu == "Dashboard":
    st.header(f"Dashboard - {course}")
    c1,c2,c3 = st.columns(3)
    c1.metric("Study Streak", "7 Days 🔥")
    c2.metric("Readiness", "78%")
    c3.metric("Focus Today", "2.5 Hrs")
    st.info("Aaj ka Goal: 2 Chapter + 1 Mock Interview + Resume Check")

# ============ 2. SELF STUDY ============
elif menu == "Self Study":
    st.header("3. Chapter Likho - Koi Bhi Chapter")
    chapter = st.text_input("Chapter ka naam likho:", placeholder="jaise Process Coordination, Electrostatics...")
    if st.button("Lecture Banao"):
        if chapter:
            st.success(f"✅ {chapter} ka Lecture Ready Hai!")
            st.write(f"*{chapter} - Summary:* Ye chapter {course} ka important chapter hai. Iske 5 main points yaad karo, 10 MCQ practice karo, aur 2 baar revision karo.")
            st.write("*Important Points:*\n1. Definition yaad karo\n2. Diagram banao\n3. Formula likho\n4. PYQ dekho\n5. Self Test do")
        else:
            st.warning("Pehle Chapter likho!")

# ============ 3. SMART LECTURES ============
elif menu == "Smart Lectures":
    st.header("Smart Lectures")
    st.video("https://www.youtube.com/watch?v=2ePf9rue1Ao")
    st.write("Upar wali video dekh ke notes banao.")

# ============ 4. AI GUESS PAPER ============
elif menu == "AI Guess Paper":
    st.header("AI Guess Paper")
    if st.button("Guess Paper Banao"):
        st.write(f"*{course} - Guess Paper:*")
        st.write("1. Define + Example (10 marks)\n2. Difference between 2 topics (10 marks)\n3. Numerical / Case Study (10 marks)\n4. Short Notes - Any 3 (15 marks)\n5. MCQ - 20 Questions")

# ============ 5. READINESS ============
elif menu == "Readiness Score":
    st.header("Readiness Score")
    s = st.slider("Kitna Syllabus Hua?", 0, 100, 78)
    st.progress(s/100)
    st.write(f"Tum {s}% Ready Ho - {'🔥 Topper Level' if s>80 else '⚠️ Thoda aur mehnat karo'}")

# ============ 6. FOCUS TIMER ============
elif menu == "Focus Timer":
    st.header("Focus Timer - Pomodoro")
    mins = st.number_input("Kitne Minute Focus Karna Hai?", value=25)
    if st.button("Timer Start"):
        st.success(f"{mins} minute ka timer shuru! Phone side me rakho.")

# ============ 7. TIMETABLE ============
elif menu == "Timetable":
    st.header("Timetable")
    st.table({"Time": ["6-8 AM", "10-12 PM", "4-6 PM", "8-10 PM"], "Kaam": ["Revision", "New Chapter", "MCQ Practice", "Interview / Resume"]})

# ============ 8. NOTES ============
elif menu == "Notes & To-Do":
    st.header("Notes & To-Do")
    note = st.text_input("Naya Note / Task Likho:")
    if st.button("Add Karo"):
        st.success(f"Added: {note}")

# ============ 9. CAREER ============
elif menu == "Career":
    st.header(f"Career Roadmap - {course}")
    st.write("Step 1: Basics Strong Karo\nStep 2: 2 Projects Banao\nStep 3: Internship / Certificate\nStep 4: Interview Prep\nStep 5: Placement")

# ============ 10. PLACEMENT ============
elif menu == "Placement":
    st.header("Placement Predict")
    cgpa = st.number_input("CGPA:", value=8.0)
    skills = st.text_input("Skills:", value="Python, Java")
    if st.button("Predict Karo"):
        chance = min(95, int(cgpa*10 + len(skills.split(','))*5))
        st.success(f"Placement Chance: {chance}% 🎯")
        st.progress(chance/100)

# ============ 11. STUDY JOURNAL ============
elif menu == "Study Journal":
    st.header("Study Journal")
    st.text_area("Aaj kya padha? Likho:")
    if st.button("Save Journal"): st.success("Journal Save Ho Gaya!")

# ============ 12. PYQ ANALYTICS ============
elif menu == "PYQ Analytics":
    st.header("PYQ Analytics")
    st.bar_chart({"2021": 20, "2022": 35, "2023": 45, "2024": 60, "2025": 80})

# ============ 13. CHATBOT ============
elif menu == "Chatbot":
    st.header("🤖 FutureSecure Chatbot")
    q = st.text_input("Kuch bhi pucho:")
    if st.button("Pucho"):
        st.write(f"*Bot:* {q} ka matlab hai - Isko achhe se samjho, example ke saath yaad karo. {course} me ye bahut important hai!")

# ============ 14. INTERVIEW - FIELD WISE + VOICE ============
elif menu == "Interview - Field Wise":
    st.header(f"🎙️ Interview - {course} - Real Chatbot")
    QUESTIONS = {
        "B.Tech CSE": ["OOP kya hai? Example do.", "DSA me Array vs Linked List?", "DBMS me JOIN kya hai?", "Python vs Java difference?", "Apna Project Explain karo."],
        "B.Tech EC": ["Semiconductor kya hai?", "Digital vs Analog Signal?", "Microcontroller vs Microprocessor?", "Op-Amp kya karta hai?", "Apna EC Project batao."],
        "B.Tech ME": ["Thermodynamics ke Laws batao.", "IC Engine kaise kaam karta hai?", "Stress vs Strain?", "CNC Machine kya hai?", "Apna Project batao."],
        "B.Tech CE": ["Cement ke types?", "Surveying kya hai?", "Beam ke types?", "Concrete Mix Design?", "Site ka experience batao."],
        "B.Tech EE": ["Ohm's Law batao.", "Transformer ka principle?", "AC vs DC?", "Motor ke types?", "Power System kya hai?"],
        "BCA / MCA": ["DBMS kya hai?", "C me Pointer kya hai?", "HTML vs CSS?", "SDLC ke phases?", "Apna Project batao."],
        "B.Com": ["Balance Sheet kya hai?", "GST kya hai?", "Debit vs Credit?", "Accounting ke Principles?", "Tally me kaam kiya hai?"],
        "BA": ["Apne Subject ke bare me batao.", "History ka important event?", "Communication Skills kyu jaruri hai?", "Current Affairs ka question?", "Future Plan kya hai?"],
        "Nursing": ["Vital Signs kya hai?", "BP kaise check karte hai?", "First Aid ke steps?", "Injection ke types?", "Patient Care me kya dhyan rakhte ho?"],
        "Law": ["Fundamental Rights kya hai?", "IPC vs CrPC?", "Contract kya hota hai?", "Case Law kya hai?", "Court ka experience?"],
        "Govt Exam": ["Current Affairs - Aaj ki news?", "Reasoning ka question - Series?", "Maths - Percentage?", "Polity - Article 370?", "Apna introduction do."],
        "Class 10": ["Photosynthesis kya hai?", "Pythagoras Theorem?", "Tense ke types?", "India ka Capital?", "Apna favourite subject kyu?"],
        "Class 12": ["Integration kya hai?", "Organic Chemistry?", "Physics - Ohm's Law?", "Economics - Demand?", "12th ke baad kya karna hai?"],
        "Other": ["Apne bare me batao.", "Tumhari Strength kya hai?", "Why should we hire you?", "Pressure me kaise kaam karte ho?", "5 saal baad kaha dekhte ho?"],
    }
    qs = QUESTIONS.get(course, QUESTIONS["Other"])
    if "q_i" not in st.session_state: st.session_state.q_i=0; st.session_state.chat=[]; st.session_state.score=0
    if st.button("🔄 Naya Interview"):
        st.session_state.q_i=0; st.session_state.chat=[]; st.session_state.score=0; st.rerun()
    q = qs[st.session_state.q_i]
    st.subheader(f"Interviewer: {q}")
    # Voice - Interviewer ki awaaz
    if st.button("🔊 Interviewer Ki Awaaz Suno"):
        try:
            from gtts import gTTS
            tts=gTTS(text=q, lang='en'); buf=io.BytesIO(); tts.write_to_fp(buf); buf.seek(0)
            st.audio(buf, format='audio/mp3')
        except: st.info("gTTS install karo: pip install gTTS")
    for m in st.session_state.chat:
        st.markdown(f"*{'Tu' if m['role']=='user' else 'Interviewer 🤖'}:* {m['text']}")
    ans = st.text_area("Tera Answer (Bolke ya Likh ke):", placeholder="Yaha answer likho...")
    # Mic
    try:
        from streamlit_mic_recorder import mic_recorder
        audio = mic_recorder(start_prompt="🎤 Mic Dabake Bolo", stop_prompt="Roko", key="mic1")
        if audio: st.audio(audio['bytes'])
    except: pass
    if st.button("✅ Answer Bhejo"):
        if len(ans.split())<5:
            fb="Thoda aur detail me batao, example ke saath."; s=4
        elif len(ans.split())<25:
            fb="Good! Ab ek example add kar do toh perfect."; s=7
        else:
            fb="Excellent! Bilkul interview-ready answer hai."; s=10
        st.session_state.chat.append({"role":"user","text":ans})
        st.session_state.chat.append({"role":"bot","text":f"{fb} (Score {s}/10)"})
        st.session_state.score+=s
        st.success(f"{fb} Score: {s}/10")
        if st.session_state.q_i < len(qs)-1:
            st.session_state.q_i+=1; st.rerun()
        else:
            st.balloons(); st.success(f"Interview Khatam! {course} Score: {st.session_state.score}/{len(qs)*10}")
    st.write(f"*Total Score:* {st.session_state.score}")

# ============ 15. RESUME + ATS ============
elif menu == "Resume + ATS Checker":
    st.header("📄 Resume + ATS Checker")
    st.write(f"Job Field: {course}")
    KEYWORDS = {
        "B.Tech CSE": ["python","java","dsa","react","sql","git","api","machine learning"],
        "B.Tech EC": ["embedded","vlsi","matlab","circuit","pcb","microcontroller","signal"],
        "B.Tech ME": ["autocad","solidworks","thermodynamics","manufacturing","cnc","design"],
        "B.Tech CE": ["autocad","surveying","concrete","structural","estimation","site"],
        "B.Tech EE": ["circuit","transformer","power","matlab","plc","electrical","control"],
        "BCA / MCA": ["python","java","sql","html","css","javascript","dbms","web"],
        "B.Com": ["tally","excel","gst","accounting","finance","tax","audit"],
        "BA": ["communication","writing","research","english","teaching","content"],
        "Nursing": ["patient","clinical","nursing","first aid","hospital","care","vital"],
        "Law": ["legal","contract","court","research","ipc","advocate","drafting"],
        "Govt Exam": ["reasoning","aptitude","current affairs","maths","english","general knowledge"],
        "Class 10": ["maths","science","english","computer","sports","project"],
        "Class 12": ["physics","chemistry","maths","biology","computer","english"],
        "Other": ["communication","teamwork","leadership","computer","english","project"],
    }
    up = st.file_uploader("Resume Upload Karo (PDF)", type=["pdf"])
    if up:
        try:
            from PyPDF2 import PdfReader
            reader=PdfReader(up); text=""
            for p in reader.pages: text+=p.extract_text() or ""
            tl=text.lower()
            st.text_area("Resume Text:", text[:2000], height=120)
            keys=KEYWORDS.get(course, KEYWORDS["Other"])
            found=[k for k in keys if k in tl]; missing=[k for k in keys if k not in tl]
            score=int(len(found)/len(keys)*100)
            c1,c2=st.columns(2); c1.metric("ATS SCORE", f"{score}/100"); c2.metric("Keywords", f"{len(found)}/{len(keys)}")
            if score>=80: st.success("🔥 Excellent! Direct Shortlist Hoga")
            elif score>=50: st.warning("⚠️ Thik Hai, Thoda Aur Improve Karo")
            else: st.error("❌ ATS Fail Hoga - Sudharo")
            st.write("✅ Mile:", ", ".join(found) if found else "Koi nahi")
            st.write("❌ Missing - Inko Add Karo:", ", ".join(missing))
            st.write("---")
            if len(text.split())<200: st.write("❌ Resume chhota hai - 300+ words rakho")
            else: st.write("✅ Length thik hai")
            if "@" in text: st.write("✅ Email mila")
            else: st.write("❌ Email nahi mila")
            if "linkedin" in tl: st.write("✅ LinkedIn mila")
            else: st.write("❌ LinkedIn add karo")
            if "project" in tl: st.write("✅ Project hai")
            else: st.write("❌ Project add karo")
        except Exception as e: st.error(f"Error: {e}")
