import pandas as pd

def load_data():
    df = pd.read_csv("student_attention_data.csv")
    return df