import pickle
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix
from pathlib import Path
ROOT = Path(__file__).resolve().parent
FEATURES = ['math score', 'reading score', 'writing score']

def train():
    df = pd.read_csv(ROOT / 'StudentsPerformance.csv')
    X = df[FEATURES]
    y = df['test preparation course']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    print('Accuracy:', accuracy_score(y_test, predictions))
    print('Confusion matrix:\n', confusion_matrix(y_test, predictions, labels=model.classes_))
    print('Class order:', model.classes_)
    with open(ROOT / 'model.pkl', 'wb') as f:
        pickle.dump(model, f)

if __name__ == '__main__':
    train()
