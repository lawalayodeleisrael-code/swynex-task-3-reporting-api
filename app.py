from flask import Flask, jsonify, request
import csv
import os

app = Flask(__name__)
CSV_FILE = "practice-data.csv"

def load_data():
    rows = []
    if not os.path.exists(CSV_FILE):
        return rows
    with open(CSV_FILE, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            clean = {k.strip().lower(): (v.strip() if isinstance(v, str) else v) for k, v in row.items() if k}
            rows.append(clean)
    return rows

def get_customer_summary(customer_name):
    data = load_data()
    matched = [r for r in data if r.get('customer','').lower() == customer_name.lower() or r.get('customer name','').lower() == customer_name.lower() or r.get('customer_name','').lower() == customer_name.lower()]
    if not matched:
        return None
    total_invoices = len(matched)
    total_amount = 0
    paid_count = 0
    unpaid_count = 0
    paid_amount = 0
    for r in matched:
        amt_str = r.get('amount') or r.get('total') or r.get('invoice amount') or '0'
        try:
            amt = float(str(amt_str).replace(',','').replace('₦','').replace('$',''))
        except:
            amt = 0
        total_amount += amt
        status = (r.get('status') or '').lower()
        if 'paid' in status and 'unpaid' not in status:
            paid_count += 1
            paid_amount += amt
        else:
            unpaid_count += 1
    return {"customer": customer_name, "total_invoices": total_invoices, "total_amount": round(total_amount,2), "paid_invoices": paid_count, "unpaid_invoices": unpaid_count, "paid_amount": round(paid_amount,2), "unpaid_amount": round(total_amount-paid_amount,2)}

@app.route('/')
def home():
    return jsonify({"message": "SWYNEX Task 3 - Reporting API is running", "usage": "/summary?customer=CustomerName"})

@app.route('/summary')
def summary():
    customer = request.args.get('customer')
    if not customer:
        return jsonify({"error": "Missing required query parameter: customer"}), 400
    result = get_customer_summary(customer)
    if result is None:
        return jsonify({"error": f"Customer not found: {customer}"}), 404
    return jsonify(result), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)
