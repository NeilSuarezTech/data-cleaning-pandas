"""Generates a deliberately messy customer list (synthetic, fictional people)."""
import random, csv
random.seed(3)
first=["ana","Luis","MARIA","john","Sarah","carlos","Emily","pedro","Laura","James","sofia","David","Lucia","mark","Elena"]
last=["Gomez","smith","PEREZ","Johnson","rodriguez","Brown","Lopez","Garcia","miller","Diaz","Wilson","Torres"]
cities=["new york","New York ","NYC","Miami","miami","Madrid","madrid ","Bogota","Bogotá","Austin"]
rows=[]
for i in range(220):
    f,l=random.choice(first),random.choice(last)
    d=random.randint(1,28); m=random.randint(1,12); y=random.choice([2024,2025,2026])
    date=random.choice([f"{y}-{m:02d}-{d:02d}",f"{d:02d}/{m:02d}/{y}",f"{m}/{d}/{y}" if d>12 else f"{y}-{m:02d}-{d:02d}",f"{d} {['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][m-1]} {y}"])
    ph="".join(random.choice("0123456789") for _ in range(10))
    phone=random.choice([f"({ph[:3]}) {ph[3:6]}-{ph[6:]}",f"{ph[:3]}.{ph[3:6]}.{ph[6:]}",f"+1 {ph}",ph])
    amt=round(random.uniform(10,2500),2)
    total=random.choice([f"${amt:,.2f}",f"{amt}",f"USD {amt}",f"{amt:,.2f}".replace(",","X").replace(".",",").replace("X","."),""])
    email=f"{f.lower()}.{l.lower()}{random.randint(1,99)}@example.com"
    email=random.choice([email,email.upper(),f"  {email}",email.replace("@","@@") if random.random()<0.1 else email])
    rows.append([f"  {f} {l} " if random.random()<0.3 else f"{f} {l}",email,phone,random.choice(cities),date,total])
for r in random.sample(rows,25): rows.append(list(r))   # exact duplicates
for r in random.sample(rows,10): rr=list(r); rr[1]=rr[1].strip().upper(); rows.append(rr)  # near-duplicates by email
random.shuffle(rows)
with open("customers_messy.csv","w",newline="",encoding="utf-8") as fh:
    w=csv.writer(fh); w.writerow(["Customer Name ","E-mail","phone #","city","Signup date","Total spent"]); w.writerows(rows)
print(len(rows),"rows")
