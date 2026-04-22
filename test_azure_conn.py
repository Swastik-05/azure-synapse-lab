import os
from dotenv import load_dotenv
from azure.identity import ClientSecretCredential
from azure.mgmt.resource import ResourceManagementClient

# Load the keys from .env
load_dotenv()

# Setup the Identity Guard exchange
credential = ClientSecretCredential(
    tenant_id=os.getenv("AZURE_TENANT_ID"),
    client_id=os.getenv("AZURE_CLIENT_ID"),
    client_secret=os.getenv("AZURE_CLIENT_SECRET")
)

# Connect to the Resource Manager
subscription_id = os.getenv("AZURE_SUBSCRIPTION_ID")
resource_client = ResourceManagementClient(credential, subscription_id)

# Updated loop to show Tags and Inheritance proof
print("--- My Azure Resource Groups & Tags ---")
for rg in resource_client.resource_groups.list():
    # This proves the 'Robot' can see the labels we just added in the UI
    print(f"Name: {rg.name}")
    print(f"  Location: {rg.location}")
    print(f"  Tags: {rg.tags}") # This will now show {'Project': 'Synapse', ...}