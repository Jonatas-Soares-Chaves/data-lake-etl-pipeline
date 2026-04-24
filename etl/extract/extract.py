import pandas as pd
from etl.scripts import get_engine

def extract_data():
    engine = get_engine()
    
    query = """
    SELECT 
        id,
        product_name,
        category,
        price,
        unit_price,
        quantity,
        stock,
        country,
        sale_date
    FROM sales
    """
    
    df = pd.read_sql(query, engine)
    
    df.to_csv("data/raw/sales_raw.csv", index=False)
    
    print("Dados extraídos com sucesso!")

if __name__ == "__main__":
    extract_data()