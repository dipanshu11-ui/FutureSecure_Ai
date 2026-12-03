import streamlit as st
import sys, os, importlib.util
sys.path.append(os.path.dirname(__file__))

# Bina __init__.py ke pages load karne wala function
def load_page(name):
    path = os.path.join(os.path.dirname(__file__), "frontend", "pages", f"{name}.py")
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

from database import init_db, register, login
from dashboard import get_dashboard_data
import plotly.express as px

# Pages load karo
career = load_page("career")
placement = load_page("placement")
study_journal = load_page("study_journal")
pyq_analytics = load_page("pyq_analytics")
chatbot = load_page("chatbot")
interview = load_page("interview")
self_study = load_page("self_study")
focus = load_page("focus")
timetable = load_page("timetable")
notes_todo = load_page("notes_todo")
lectures = load_page("lectures")
guess_paper = load_page("guess_paper")
readiness = load_page("readiness")

init_db()
st.set_page_config(page_title="FutureSecure AI", layout="wide")

# GREENISH WHITE THEME
st.markdown("""
<style>
    .stApp { background-color: #F0FDF4; }
    [data-testid="stSidebar"] { background-color: #DCFCE7; }
    [data-testid="stSidebar"] * { color: #14532D !important; }
    .stButton > button { background-color: #22C55E !important; color: white !important; border-radius: 12px !important; border: none !important; font-weight: bold !important; padding: 10px 20px !important; }
    .stButton > button:hover { background-color: #16A34A !important; color: white !important; }
    h1 { color: #14532D !important; }
    h2, h3 { color: #166534 !important; }
    [data-testid="stMetric"] { background-color: white !important; padding: 15px !important; border-radius: 12px !important; border: 1px solid #BBF7D0 !important; }
</style>
""", unsafe_allow_html=True)

st.title("🌿 FutureSecure AI - Sabke Liye Self Study App")
if "user" not in st.session_state: st.session_state.user = None
if not st.session_state.user:
    t1,t2 = st.tabs(["Login","Register"])
    with t1:
        e = st.text_input("Email", key="le"); p = st.text_input("Password", type="password", key="lp")
        if st.button("Login"):
            u = login(e,p)
            if u: st.session_state.user=u; st.rerun()
            else: st.error("Galat Email/Password")
    with t2:
        n=st.text_input("Name"); e2=st.text_input("Email", key="re"); p2=st.text_input("Password", type="password", key="rp")
        b=st.selectbox("Branch/Class",["Class 10","Class 12","CSE","ECE","ME","CE","EE","BCA","Other"]); y=st.selectbox("Year/Class",[1,2,3,4,10,12])
        if st.button("Register"):
            if register(n,e2,p2,b,y): st.success("Ho gaya! Ab Login karo")
            else: st.error("Email pehle se hai")
    st.stop()

user = st.session_state.user
st.sidebar.write(f"Hi {user['name']} 👋")
menu = st.sidebar.radio("Menu", ["Dashboard","Self Study","Smart Lectures","AI Guess Paper","Readiness Score","Focus Timer","Timetable","Notes & To-Do","Career","Placement","Study Journal","PYQ Analytics","Chatbot","Interview"])
if st.sidebar.button("Logout"): st.session_state.user=None; st.rerun()
if menu=="Dashboard":
    st.header("Dashboard"); st.plotly_chart(px.bar(get_dashboard_data(), x="Subject", y="Marks"))
elif menu=="Self Study": self_study.show()
elif menu=="Smart Lectures": lectures.show()
elif menu=="AI Guess Paper": guess_paper.show()
elif menu=="Readiness Score": readiness.show()
elif menu=="Focus Timer": focus.show()
elif menu=="Timetable": timetable.show()
elif menu=="Notes & To-Do": notes_todo.show()
elif menu=="Career": career.show()
elif menu=="Placement": placement.show()
elif menu=="Study Journal": study_journal.show(user)
elif menu=="PYQ Analytics": pyq_analytics.show()
elif menu=="Chatbot": chatbot.show()
elif menu=="Interview": interview.show()
