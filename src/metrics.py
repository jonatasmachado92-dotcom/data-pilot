import pandas as pd


def load_data(path: str = "data/sales_clean.csv") -> pd.DataFrame:
    return pd.read_csv(path, sep=";", decimal=",", parse_dates=["date"])


def _completed(df: pd.DataFrame) -> pd.DataFrame:
    return df[df["status"] == "concluido"]


def get_total_revenue(df: pd.DataFrame) -> float:
    return round(float(_completed(df)["revenue"].sum()), 2)


def get_total_orders(df: pd.DataFrame) -> int:
    return int(_completed(df)["order_id"].nunique())


def get_avg_ticket(df: pd.DataFrame) -> float:
    orders = get_total_orders(df)
    if orders == 0:
        return 0.0
    return round(get_total_revenue(df) / orders, 2)


def get_unique_customers(df: pd.DataFrame) -> int:
    return int(_completed(df)["customer_id"].nunique())


def get_cancellation_rate(df: pd.DataFrame) -> float:
    total = len(df)
    if total == 0:
        return 0.0
    canceled = len(df[df["status"] == "cancelado"])
    return round((canceled / total) * 100, 2)


def get_avg_revenue_per_customer(df: pd.DataFrame) -> float:
    """Melhoria: Receita média por cliente único (pedidos concluídos)."""
    customers = get_unique_customers(df)
    if customers == 0:
        return 0.0
    return round(get_total_revenue(df) / customers, 2)


def get_monthly_revenue(df: pd.DataFrame) -> pd.DataFrame:
    comp = _completed(df).copy()
    comp["month"] = comp["date"].dt.to_period("M").astype(str)
    return comp.groupby("month", as_index=False)["revenue"].sum()


def get_top_cities(df: pd.DataFrame, top_n: int = 5) -> pd.DataFrame:
    """Melhoria: Top N cidades por receita."""
    comp = _completed(df)
    return (
        comp.groupby("city", as_index=False)["revenue"]
        .sum()
        .sort_values("revenue", ascending=False)
        .head(top_n)
    )
