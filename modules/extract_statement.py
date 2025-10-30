
import pdfplumber
import pandas as pd
import re
from io import BytesIO
from .utils import smart_parse_date, to_float, try_infer_credit_debit, normalize_df

DATE_RE = r'(?:\d{1,2}[-/]\d{1,2}[-/]\d{2,4}|\d{1,2}\s+[A-Za-z]{3,9}\s+\d{2,4})'
AMT_RE  = r'([+-]?\s*\d[\d,]*(?:\.\d{1,2})?)'

def extract_text_from_pdf(uploaded_file):
    text = ""
    data = uploaded_file.read()
    with pdfplumber.open(BytesIO(data)) as pdf:
        for page in pdf.pages:
            t = page.extract_text() or ""
            text += t + "\n"
    return text

def parse_bank_statement(text):
    rows = []
    for line in text.splitlines():
        line_clean = " ".join(line.split())
        if not line_clean:
            continue
        dmatch = re.search(DATE_RE, line_clean, flags=re.IGNORECASE)
        amatch = re.search(AMT_RE, line_clean, flags=re.IGNORECASE)
        if dmatch and amatch:
            date_str = dmatch.group(0)
            amt_str  = amatch.group(1)
            desc = line_clean
            desc = desc.replace(date_str, "", 1)
            desc = desc.replace(amt_str, "", 1).strip(" -:|")
            date = smart_parse_date(date_str)
            amount = to_float(amt_str)
            if amount is None:
                continue
            amount = try_infer_credit_debit(amount)
            rows.append({"Date": date,"Description": desc if desc else "-","Amount": amount})
    df = pd.DataFrame(rows)
    df = normalize_df(df)
    return df

def process_statement_pdf(uploaded_file):
    text = extract_text_from_pdf(uploaded_file)
    df = parse_bank_statement(text)
    if not df.empty:
        df.to_csv("data/processed/processed_statement.csv", index=False)
    return df
