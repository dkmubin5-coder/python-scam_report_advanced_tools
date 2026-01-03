import json
import os
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

DB_FILE = "scam_db.json"
REPORT_DIR = "reports"

SCAM_KEYWORDS = [
    "otp", "pin", "refund", "offer", "lottery",
    "verify", "account block", "bkash support"
]

os.makedirs(REPORT_DIR, exist_ok=True)


# ---------------------------
# Database Functions
# ---------------------------
def load_db():
    if not os.path.exists(DB_FILE):
        return {}
    with open(DB_FILE, "r") as f:
        return json.load(f)


def save_db(db):
    with open(DB_FILE, "w") as f:
        json.dump(db, f, indent=4)


def add_report(phone, data):
    db = load_db()
    if phone not in db:
        db[phone] = []
    db[phone].append(data)
    save_db(db)


# ---------------------------
# Keyword Detection
# ---------------------------
def detect_keywords(text):
    found = []
    text = text.lower()
    for k in SCAM_KEYWORDS:
        if k in text:
            found.append(k)
    return found


# ---------------------------
# TXT Report
# ---------------------------
def generate_txt(phone, reports):
    now = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    path = f"{REPORT_DIR}/Scam_Report_{phone}_{now}.txt"

    with open(path, "w") as f:
        f.write("MOBILE FINANCIAL FRAUD REPORT\n")
        f.write("=" * 45 + "\n\n")
        f.write(f"Suspected Number: {phone}\n")
        f.write(f"Total Complaints: {len(reports)}\n\n")

        for i, r in enumerate(reports, 1):
            f.write(f"--- Incident #{i} ---\n")
            for k, v in r.items():
                f.write(f"{k}: {v}\n")
            f.write("\n")

    return path


# ---------------------------
# PDF Report
# ---------------------------
def generate_pdf(phone, reports):
    now = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    path = f"{REPORT_DIR}/Scam_Report_{phone}_{now}.pdf"

    c = canvas.Canvas(path, pagesize=A4)
    width, height = A4
    y = height - 40

    c.setFont("Helvetica-Bold", 14)
    c.drawString(40, y, "MOBILE FINANCIAL FRAUD REPORT")
    y -= 30

    c.setFont("Helvetica", 11)
    c.drawString(40, y, f"Suspected Phone Number: {phone}")
    y -= 20
    c.drawString(40, y, f"Total Complaints: {len(reports)}")
    y -= 30

    for i, r in enumerate(reports, 1):
        c.setFont("Helvetica-Bold", 11)
        c.drawString(40, y, f"Incident #{i}")
        y -= 15
        c.setFont("Helvetica", 10)

        for k, v in r.items():
            c.drawString(50, y, f"{k}: {v}")
            y -= 14
            if y < 50:
                c.showPage()
                y = height - 40

        y -= 10

    c.save()
    return path


# ---------------------------
# Main Program
# ---------------------------
def main():
    print("=" * 55)
    print("  Advanced Scam Evidence & Police Report Tool")
    print("=" * 55)

    phone = input("Scam phone number: ").strip()
    date = input("Date (YYYY-MM-DD): ").strip()
    time = input("Time (HH:MM): ").strip()
    scam_type = input("Scam Type: ").strip()
    trx_id = input("bKash Transaction ID: ").strip()
    amount = input("Amount Lost (BDT): ").strip()
    statement = input("Victim Statement: ").strip()

    keywords = detect_keywords(statement)

    report_data = {
        "Date": date,
        "Time": time,
        "Scam_Type": scam_type,
        "Transaction_ID": trx_id,
        "Amount_BDT": amount,
        "Keywords_Detected": ", ".join(keywords) if keywords else "None",
        "Statement": statement
    }

    add_report(phone, report_data)
    db = load_db()

    txt_file = generate_txt(phone, db[phone])
    pdf_file = generate_pdf(phone, db[phone])

    print("\n✅ REPORT GENERATED SUCCESSFULLY")
    print("📄 TXT:", txt_file)
    print("📕 PDF:", pdf_file)
    print("\n👉 Submit this to:")
    print(" - Police Station (GD)")
    print(" - Cyber Crime Unit")
    print(" - bKash Support (16247)")


if _name_ == "_main_":
    main()