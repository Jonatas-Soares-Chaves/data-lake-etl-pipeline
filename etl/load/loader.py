import pandas as pd

def load_data():
    df = pd.read_csv("data/processed/vendas_tratadas.csv")
    
    df.to_csv("data/output/sales_dashboard.csv", index=False)
    
    print("Dados carregados para camada final!")

if __name__ == "__main__":
    load_data()