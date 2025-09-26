import os
import pandas as pd
from sqlalchemy import create_engine

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
PROC_PATH = os.path.join(BASE_DIR, "data", "processed", "tips_clean.csv")

DB_DIR = os.path.join(BASE_DIR, "data", "warehouse")
os.makedirs(DB_DIR, exist_ok=True)
DB_PATH = os.path.join(DB_DIR, "warehouse.db")

def main ():
    print("Salvando dados para o SQLite...")
    df = pd.read_csv(PROC_PATH)

    engine = create_engine(f'sqlite:///{DB_PATH}')
    df.to_sql('tips', con=engine, if_exists="replace", index=False)

    print(f'Dados salvos com sucesso em {DB_PATH}')

if __name__ == "__main__":
    main()
