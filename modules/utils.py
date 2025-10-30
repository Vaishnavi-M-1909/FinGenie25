
import re
from dateutil import parser
import dateparser
import pandas as pd

def smart_parse_date(text):
    for fn in (dateparser.parse, parser.parse):
        try:
            dt = fn(text, dayfirst=True, fuzzy=True)
            if dt:
                return dt.date()
        except Exception:
            continue
    return None

def to_float(maybe_str):
    if isinstance(maybe_str, (int, float)):
        return float(maybe_str)
    if not isinstance(maybe_str, str):
        return None
    s = maybe_str.replace(',', '').replace('₹', '').replace('INR', '').strip()
    m = re.search(r'([+-]?\d+(?:\.\d+)?)', s)
    if m:
        try:
            return float(m.group(1))
        except Exception:
            return None
    return None

def safe_lower(s):
    try:
        return str(s).lower()
    except Exception:
        return str(s)

def try_infer_credit_debit(amount):
    return float(amount)

def normalize_df(df):
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    if 'Amount' in df.columns:
        df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')
    return df.dropna(subset=['Amount'])
