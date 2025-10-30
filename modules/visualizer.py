
import plotly.express as px
import plotly.graph_objects as go

def category_pie(df):
    if df.empty or "Category" not in df.columns:
        return go.Figure()
    agg = df.groupby("Category")["Amount"].sum().abs().reset_index()
    fig = px.pie(agg, names='Category', values='Amount', title='Spending by Category')
    fig.update_layout(height=380, margin=dict(l=10, r=10, t=50, b=10))
    return fig

def spending_timeline(df):
    if df.empty:
        return go.Figure()
    s = df.sort_values("Date")
    fig = px.line(s, x='Date', y='Amount', title='Transactions Over Time')
    fig.update_layout(height=380, margin=dict(l=10, r=10, t=50, b=10))
    return fig

def monthly_bar(df_monthly):
    if df_monthly.empty:
        return go.Figure()
    fig = go.Figure()
    fig.add_bar(x=df_monthly["Month"], y=df_monthly["Income"], name="Income")
    fig.add_bar(x=df_monthly["Month"], y=df_monthly["Spend"], name="Spend")
    fig.add_scatter(x=df_monthly["Month"], y=df_monthly["Net"], name="Net", mode="lines+markers")
    fig.update_layout(barmode='group', title="Monthly Summary", height=420,
                      margin=dict(l=10, r=10, t=50, b=10))
    return fig
