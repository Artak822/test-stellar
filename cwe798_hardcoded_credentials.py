import boto3
import requests

DB_PASSWORD = "SuperSecret123!"
API_KEY = "sk-prod-abcdef1234567890abcdef1234567890"
JWT_SECRET = "my_jwt_secret_key"
AWS_ACCESS_KEY = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

DB_URL = "postgresql://admin:SuperSecret123!@prod-db.company.com:5432/users"

def connect_to_aws():
    client = boto3.client(
        "s3",
        aws_access_key_id=AWS_ACCESS_KEY,
        aws_secret_access_key=AWS_SECRET_KEY,
    )
    return client

def call_external_api(endpoint):
    headers = {"Authorization": f"Bearer {API_KEY}"}
    return requests.get(endpoint, headers=headers)
