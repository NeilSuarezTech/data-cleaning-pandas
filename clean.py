"""Customer list cleaner: standardizes names, emails, phones, cities, dates and amounts,
removes duplicates and writes an Excel with Clean data, Changes log, Removed duplicates, Quality report.
Usage: python clean.py customers_messy.csv customers_clean.xlsx
"""
import sys, re
import pandas as pd

CITY = {"nyc":"New York","new york":"New York","miami":"Miami","madrid":"Madrid","bogota":"Bogotá","bogotá":"Bogotá","austin":"Austin"}

def amount(v):
    s = str(v).strip().replace("USD","").replace("$","").strip()
    if not s or s == "nan": return None
    if re.search(r",\d{2}$", s): s = s.replace(".","").replace(",",".")   # 1.234,56 -> 1234.56
    return round(float(s.replace(",","")), 2)

def phone(v):
    d = re.sub(r"\D", "", str(v))[-10:]
    return f"+1 ({d[:3]}) {d[3:6]}-{d[6:]}" if len(d) == 10 else None

def email(v):
    e = str(v).strip().lower().replace("@@","@")
    return e if re.fullmatch(r"[\w.+-]+@[\w-]+\.[\w.]+", e) else None

def date(v):
    s = str(v).strip()
    for fmt in ("%Y-%m-%d","%d/%m/%Y","%m/%d/%Y","%d %b %Y"):
        try: return pd.to_datetime(s, format=fmt).date()
        except ValueError: pass
    return None

def main(src, out):
    raw = pd.read_csv(src, dtype=str)
    raw.columns = ["name","email","phone","city","signup_date","total_spent"]
    df = raw.copy(); log = []
    fixers = {"name": lambda v: " ".join(str(v).split()).title(), "email": email, "phone": phone,
              "city": lambda v: CITY.get(str(v).strip().lower(), str(v).strip().title()),
              "signup_date": date, "total_spent": amount}
    for col, fn in fixers.items():
        new = df[col].map(fn)
        for i in df.index:
            if str(new[i]) != str(df.at[i, col]):
                log.append({"row": i + 2, "column": col, "before": df.at[i, col], "after": new[i]})
        df[col] = new
    before = len(df)
    dup_mask = df.duplicated(subset=["email"], keep="first") & df["email"].notna()
    removed = df[dup_mask]; df = df[~dup_mask].reset_index(drop=True)
    quality = pd.DataFrame({
        "Metric": ["Rows received","Duplicates removed","Rows delivered","Cells corrected",
                   "Missing amounts","Invalid phones","Unparseable dates"],
        "Value": [before, len(removed), len(df), len(log), int(df.total_spent.isna().sum()),
                  int(df.phone.isna().sum()), int(df.signup_date.isna().sum())]})
    nice = {"name":"Name","email":"Email","phone":"Phone","city":"City","signup_date":"Signup date","total_spent":"Total spent (USD)"}
    with pd.ExcelWriter(out, engine="xlsxwriter") as xw:
        for sheet, d in [("Clean data", df.rename(columns=nice)), ("Changes log", pd.DataFrame(log)),
                         ("Removed duplicates", removed.rename(columns=nice)), ("Quality report", quality)]:
            d.to_excel(xw, sheet_name=sheet, index=False)
            ws = xw.sheets[sheet]; hdr = xw.book.add_format({"bold":True,"bg_color":"#14a800","font_color":"white"})
            for i, c in enumerate(d.columns): ws.write(0, i, c, hdr); ws.set_column(i, i, 22)
            ws.freeze_panes(1, 0)
    print(quality.to_string(index=False))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
