import numpy as np
from sklearn.linear_model import LogisticRegression
def get_model():
    X = np.array([[9.0,5,2,0],[8.5,4,1,0],[8.0,4,1,0],[7.5,3,1,0],[7.0,3,0,1],[6.5,2,0,2]])
    y = np.array([1,1,1,1,0,0])
    m = LogisticRegression(); m.fit(X,y); return m
MODEL = get_model()
def predict_placement(cgpa, skills, intern, back):
    p = MODEL.predict_proba([[cgpa, skills, intern, back]])[0][1]
    return round(float(p*100),1)
def get_career_roadmap(interest):
    d = {"Web Dev":["HTML/CSS/JS -> React -> Node -> 2 Projects"],"Data Science":["Python -> Pandas -> ML -> Projects"],"AI/ML":["Python -> ML -> Deep Learning -> Projects"],"Cyber Security":["Networking -> Linux -> Hacking -> CTF"],"App Dev":["Flutter -> Firebase -> 2 Apps"]}
    return d.get(interest, ["Basics -> Projects -> Internship"])