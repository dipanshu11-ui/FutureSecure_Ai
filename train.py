import pickle, numpy as np
from sklearn.linear_model import LogisticRegression
X = np.array([[9.0,5,2,0],[8.5,4,1,0],[7.5,3,1,0],[7.0,2,0,1]])
y = np.array([1,1,1,0])
m = LogisticRegression(); m.fit(X,y)
with open("ai_models/placement_model.pkl","wb") as f: pickle.dump(m,f)
print("Model ban gaya!")