import os

TEXT = """One formula to list every unpaid invoice for one customer:

=IFERROR(TEXTJOIN(", ", TRUE, FILTER(B2:B9, (A2:A9="Acme")*(C2:C9="Unpaid"))), "None unpaid")

Example (A=Customer, B=Invoice, C=Status):
Acme | INV-101 | Unpaid
Acme | INV-102 | Paid
Beta | INV-201 | Unpaid
Acme | INV-103 | Unpaid
Result: INV-101, INV-103

How it works: FILTER keeps rows matching both conditions (* means AND); TEXTJOIN stitches them with commas, TRUE skips blanks, and IFERROR shows "None unpaid" instead of an error when nothing matches.

Use it when: you need a one-cell summary for a reminder email or dashboard, no sorting or helper columns. Swap "Acme" for $E$1 to reuse it for any customer.

Watch out for:
- #CALC! means nothing matched (hence IFERROR).
- FILTER needs Google Sheets or Microsoft 365; older Excel shows #NAME?.
- Trailing spaces break matches: "Acme " is not "Acme" — clean imports with TRIM.
- Keep all three ranges the same height, or FILTER complains."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
