
CATEGORY_MAP = {
    r"\bzomato\b|\bswiggy\b|\bdomino'?s?\b|\bmcdo?nald": "Food & Drinks",
    r"\buber\b|\bola\b|\brapido\b|\bmetro\b|\blocal train\b": "Transport",
    r"\bamazon\b|\bflipkart\b|\bmyntra\b|\bajio\b": "Shopping",
    r"\batm\b|\bwithdraw(al)?\b": "Cash Withdrawal",
    r"\bsalary\b|\bcredited\b|\bneft in\b|\bimps in\b": "Income",
    r"\brent\b|\bmaintenance\b|\belectricity\b|\bupi\b": "Bills & Utilities",
    r"\bmutual fund\b|\bsip\b|\bstock\b": "Investments",
}

def categorize(df):
    if df.empty:
        return df
    df = df.copy()
    df["Category"] = "Other"
    desc_l = df["Description"].astype(str).str.lower()
    for pattern, cat in CATEGORY_MAP.items():
        df.loc[desc_l.str.contains(pattern, regex=True), "Category"] = cat
    return df
