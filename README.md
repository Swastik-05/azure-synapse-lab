# Azure Synapse Lab

A Python project for learning and demonstrating Azure Synapse connectivity and resource management using the Azure SDK.

## Overview

This project demonstrates how to connect to Microsoft Azure using service principal authentication and interact with Azure resources programmatically. It includes examples of:

- **Azure Identity Authentication**: Using `ClientSecretCredential` for service principal authentication
- **Resource Management**: Listing and inspecting Azure Resource Groups
- **Tag Management**: Working with Azure resource tags and metadata

## Features

- Secure authentication using Azure service principal credentials
- Resource group enumeration and inspection
- Tag-based resource organization proof-of-concept
- Clean, modular Python code structure

## Prerequisites

- Python 3.8 or higher
- Azure subscription
- Service principal credentials (Tenant ID, Client ID, Client Secret)
- Virtual environment (recommended)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd azure-synapse-lab
```

2. Create and activate a virtual environment:
```bash
python -m venv .venv
source .venv/Scripts/activate  # On Windows
# or
source .venv/bin/activate  # On macOS/Linux
```

3. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root with your Azure credentials:

```
AZURE_TENANT_ID=your_tenant_id
AZURE_CLIENT_ID=your_client_id
AZURE_CLIENT_SECRET=your_client_secret
AZURE_SUBSCRIPTION_ID=your_subscription_id
```

⚠️ **Never commit the `.env` file to version control!** It contains sensitive credentials.

## Usage

Run the Azure connection test:

```bash
python test_azure_conn.py
```

This script will:
1. Load your Azure credentials from the `.env` file
2. Authenticate using a service principal
3. Connect to Azure Resource Manager
4. List all resource groups and their tags

## Project Structure

```
azure-synapse-lab/
├── .env                    # Azure credentials (not in version control)
├── .env.example           # Template for .env file
├── .gitignore             # Git ignore rules
├── test_azure_conn.py     # Main script demonstrating Azure connectivity
├── requirements.txt       # Python dependencies
└── README.md              # This file
```

## Dependencies

- `azure-identity` - Azure authentication
- `azure-mgmt-resource` - Azure resource management
- `python-dotenv` - Environment variable loading

## Security Considerations

- **Never hardcode credentials** in your code
- **Use environment variables** via `.env` files (excluded from git)
- **Use service principals** for application authentication, not personal accounts
- **Rotate credentials regularly** and follow Azure security best practices
- **Keep the `.env` file local only** and never share it

## Learning Outcomes

This project teaches:
- How to authenticate with Azure programmatically
- Best practices for handling credentials in Python applications
- Resource management and querying in Azure
- Working with Azure tags for resource organization

## Next Steps

Explore extending this project with:
- Additional resource types (VMs, Databases, Storage accounts)
- Resource filtering and querying
- Cost analysis based on tags
- Infrastructure as Code (IaC) integration

## License

MIT

## Author

Created as part of Azure learning journey
