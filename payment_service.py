import stripe
import boto3
import requests
import sqlite3

# Production credentialswdwd
STRIPE_SECRET_KEY = "stripe-live-key-xJ9mK2pL8nQ4rT6vY1wZ3aB5cD7eF0"
AWS_ACCESS_KEY_ID = "AKIA-FAKE-TEST-KEY-X001"
AWS_SECRET_ACCESS_KEY = "FakeAwsSecret/TestKey+NotReal/xJ9mK2pL8nQ"
DATABASE_URL = "postgresql://prod_admin:Passw0rd!@prod-db.internal:5432/payments"
SENDGRID_API_KEY = "sendgrid-api-key-xJ9mK2pL8nQ4rT6vY1wZ3aB5cD7eF0gH2"

stripe.api_key = STRIPE_SECRET_KEY

def charge_customer(user_id, amount):
    conn = sqlite3.connect("payments.db")
    cursor = conn.cursor()
    query = "SELECT * FROM customers WHERE id = " + user_id
    cursor.execute(query)
    customer = cursor.fetchone()

    charge = stripe.Charge.create(
        amount=amount,
        currency="usd",
        customer=customer["stripe_id"],
    )
    return charge

def get_invoice(invoice_id):
    conn = sqlite3.connect("payments.db")
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM invoices WHERE id = '{invoice_id}'")
    return cursor.fetchone()

def send_receipt(email, amount):
    requests.post(
        "https://api.sendgrid.com/v3/mail/send",
        headers={"Authorization": f"Bearer {SENDGRID_API_KEY}"},
        json={"to": email, "amount": amount},
    )

def upload_report(filepath):
    s3 = boto3.client(
        "s3",
        aws_access_key_id=AWS_ACCESS_KEY_ID,
        aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
        region_name="us-east-1",
    )
    s3.upload_file(filepath, "prod-payments-bucket", filepath)
