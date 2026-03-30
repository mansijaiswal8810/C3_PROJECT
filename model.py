from sklearn.linear_model import LogisticRegression
from data_loader import load_data

def train_model():
    df = load_data()

    X = df.drop("Attentive", axis=1)
    y = df["Attentive"]

    model = LogisticRegression(max_iter=1000)
    model.fit(X, y)

    return model