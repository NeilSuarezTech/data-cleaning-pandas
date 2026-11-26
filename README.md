# Messy Customer List → Clean, Deduplicated Data

![Data cleaning with pandas](docs/cover.png)

> **Sample project** with synthetic data: every person in the file is fictional.
> *Proyecto de muestra con datos ficticios. Versión en español más abajo.*

## What it does

Input: [`customers_messy.csv`](customers_messy.csv), 255 rows with inconsistent capitalization, extra spaces, uppercase or invalid emails, 4 phone formats, 4 date formats and mixed currency formats (`$1,234.50`, `1.234,50`, `USD 1234`).

The script standardizes every column, removes duplicates by email and writes an Excel file with 4 sheets:

| Sheet | Contents |
|---|---|
| Clean data | 219 standardized rows |
| Changes log | all 1,066 corrections, before and after |
| Removed duplicates | the 36 rows removed, so nothing disappears silently |
| Quality report | rows in/out, corrections, missing values |

See [`sample_output/customers_clean.xlsx`](sample_output/customers_clean.xlsx).

## Run it

```bash
pip install -r requirements.txt
python clean.py customers_messy.csv customers_clean.xlsx
```

`make_messy.py` regenerates the messy input.

## Why the changes log matters

Clients can audit every single change. If a rule is wrong for their data (for example, a city mapping), it is easy to spot and fix before the data goes into their CRM.

---

## En español

Entrada: una lista de 255 clientes con mayúsculas inconsistentes, espacios de más, emails inválidos, 4 formatos de teléfono, 4 de fecha y montos mezclados. El script estandariza cada columna, elimina 36 duplicados por email y entrega un Excel con datos limpios, una bitácora con las 1.066 correcciones (antes y después), los duplicados eliminados y un reporte de calidad. Nada se cambia sin quedar registrado.

Para correrlo: `pip install -r requirements.txt` y `python clean.py customers_messy.csv customers_clean.xlsx`.

## Contact

Neil Suárez · Python automation, data & AI chatbots · Montevideo, Uruguay · English / Español
Available on [Freelancer.com](https://www.freelancer.com/u/neilArqui33).

License: MIT
