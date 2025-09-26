import os
import pandas as pd
from psutil import PROCFS_PATH

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

RAW_PATH = os.path.join(BASE_DIR, "data", "raw", "tips.csv")

def main():
    print("Lendo CSV local...")
    df = pd.read_csv(RAW_PATH)

    print("Linhas, Colunas:", df.shape)
    print("Colunas:", df.columns.tolist())
    print("\n Exemplo (head):")
    print(df.head())

if __name__ == "__main__":
    main()