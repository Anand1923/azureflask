from flask import Flask, render_template
from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient
import os

app = Flask(__name__)

# Set your Key Vault URL
KEY_VAULT_URL = os.environ.get("KEY_VAULT_URL", "https://assignment11.vault.azure.net/")
SECRET_NAME = os.environ.get("SECRET_NAME", "MyApiKey")

# Authenticate using Managed Identity or local credentials
credential = DefaultAzureCredential()
client = SecretClient(vault_url=KEY_VAULT_URL, credential=credential)

@app.route('/')
def index():
    try:
        secret = client.get_secret(SECRET_NAME)
        return render_template("index.html", api_key=secret.value)
    except Exception as e:
        return f"Error retrieving secret: {e}"

if __name__ == '__main__':
    app.run()
