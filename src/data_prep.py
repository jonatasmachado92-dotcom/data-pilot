import pandas as pd
from pathlib import Path


def prepare_data(
    raw_path: str = "data/sales.csv",
    clean_path: str = "data/sales_clean.csv",
) -> pd.DataFrame:
    df = pd.read_csv(raw_path)

    # Converte datas e padroniza status
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["status"] = df["status"].astype(str).str.strip().str.lower()

    # Remove duplicados e calcula receita
    df = df.drop_duplicates()
    df["revenue"] = df["quantity"] * df["unit_price"]

    Path(clean_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(clean_path, sep=";", decimal=",", index=False)
    print(f"Arquivo limpo salvo em: {clean_path} ({len(df)} linhas)")
    return df


if __name__ == "__main__":
    prepare_data()
