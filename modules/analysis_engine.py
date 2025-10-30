
import pandas as pd

def compute_kpis(df):
    if df.empty:
        return {"total_spend": 0.0, "total_income": 0.0, "net_savings": 0.0, "num_txns": 0}
    spend = df.loc[df["Amount"] < 0, "Amount"].sum() * -1.0
    income = df.loc[df["Amount"] > 0, "Amount"].sum()
    net = income - spend
    return {
        "total_spend": round(float(spend), 2),
        "total_income": round(float(income), 2),
        "net_savings": round(float(net), 2),
        "num_txns": int(len(df)),
    }

def top_merchants(df, n=10):
    if df.empty:
        return pd.DataFrame(columns=["Description", "Total_Abs", "Count"])
    g = df.groupby("Description", dropna=False)["Amount"].agg(["sum", "count"]).reset_index()
    g["Total_Abs"] = g["sum"].abs()
    g = g.sort_values("Total_Abs", ascending=False).head(n)
    g = g[["Description", "Total_Abs", "count"]].rename(columns={"count": "Count"})
    return g

def monthly_summary(df):
    if df.empty:
        return pd.DataFrame(columns=["Month", "Income", "Spend", "Net"])
    t = df.copy()
    t["Month"] = t["Date"].dt.to_period("M").dt.to_timestamp()
    inc = t.loc[t["Amount"] > 0].groupby("Month")["Amount"].sum().rename("Income")
    spd = -t.loc[t["Amount"] < 0].groupby("Month")["Amount"].sum().rename("Spend")
    out = pd.concat([inc, spd], axis=1).fillna(0.0).reset_index()
    out["Net"] = out["Income"] - out["Spend"]
    return out
