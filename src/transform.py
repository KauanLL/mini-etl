import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
RAW_PATH = os.path.join(BASE_DIR, "data", "raw", "tips.csv")

PROC_DIR = os.path.join(BASE_DIR, "data", "processed")
os.makedirs(PROC_DIR, exist_ok=True)
PROC_PATH = os.path.join(PROC_DIR, "tips_clean.csv")

def main():
    print(" Lendo  dados Brutos... ")
    df = pd.read_csv(RAW_PATH)
    print("Antes de Limpeza:", df.shape)

    df = df.drop_duplicates()
    for col in df.select_dtypes(include=["object"]).columns:
        df[col] = df[col].str.strip()
    df = df.ffill()

    print("Depois da limpeza:", df.shape)
    df.to_csv(PROC_PATH, index=False)
    print(f"Dados limpos e salvos em: {PROC_PATH}")

if __name__ == "__main__":
    main()
