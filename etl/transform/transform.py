import pandas as pd

def transform_data():
    # Leitura
    df = pd.read_csv("data/raw/sales_raw.csv")

    # Limpeza
    df.dropna(inplace=True)

    # Conversão de tipos
    df["data_venda"] = pd.to_datetime(df["sale_date"])
    df["preco"] = pd.to_numeric(df["price"], errors="coerce")
    df["preco_unitario"] = pd.to_numeric(df["unit_price"], errors="coerce")
    df["quantidade"] = pd.to_numeric(df["quantity"], errors="coerce")

    df.dropna(inplace=True)

    # 🔥 HIERARQUIA DE DATA (em português)
    df["ano"] = df["data_venda"].dt.year
    df["mes_num"] = df["data_venda"].dt.month
    df["mes"] = df["data_venda"].dt.strftime("%B")

    # Traduz nomes dos meses (opcional — recomendado)
    meses_pt = {
        "January": "Janeiro", "February": "Fevereiro", "March": "Março",
        "April": "Abril", "May": "Maio", "June": "Junho",
        "July": "Julho", "August": "Agosto", "September": "Setembro",
        "October": "Outubro", "November": "Novembro", "December": "Dezembro"
    }
    df["mes"] = df["mes"].map(meses_pt)

    # 🔥 Métrica de negócio
    df["lucro_estimado"] = (
        (df["preco"] - df["preco_unitario"]).clip(lower=0)
        * df["quantidade"]
    )

    # Padronizar nomes (categorias e país)
    df.rename(columns={
        "category": "categoria",
        "country": "pais"
    }, inplace=True)

    # Agrupamento
    df_agrupado = df.groupby(
        ["ano", "mes_num", "mes", "categoria", "pais"]
    ).agg({
        "lucro_estimado": "sum",
        "quantidade": "sum"
    }).reset_index()

    # Ajuste financeiro
    df_agrupado["lucro_estimado"] = df_agrupado["lucro_estimado"].round(2)

    # (Opcional) remover mes_num do CSV final
    df_agrupado = df_agrupado.drop(columns=["mes_num"])

    # Export
    df_agrupado.to_csv("data/processed/vendas_tratadas.csv", index=False)

    print("Dados transformados com sucesso!")

if __name__ == "__main__":
    transform_data()