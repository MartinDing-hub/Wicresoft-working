import requests
from azure.identity import ClientSecretCredential

endpoint = "https://test-translator-southeastasia.cognitiveservices.azure.com/"
credential = ClientSecretCredential(
    tenant_id="{Tenant_ID}",
    client_id="{Client_ID}",
    client_secret="{Client_Secret}"
)
aad_token = credential.get_token("https://cognitiveservices.azure.com/.default")
authorization_token = aad_token.token
path = "translator/text/batch/v1.1/batches"
constructed_url = endpoint + path

sourceSASUrl = "https://yanmutestsa.blob.core.windows.net/translator-src?sp=racwdli&st=2025-04-12T12:49:27Z&se=2025-04-12T20:49:27Z&sv=2024-11-04&sr=c&sig=72hcrEmB%2BercqfcdthsN5%2Bp6tZN%2F4EISALlJSSatdF4%3D"

targetSASUrl = "https://yanmutestsa.blob.core.windows.net/translator-des?sp=racwdli&st=2025-04-12T12:50:05Z&se=2025-04-12T20:50:05Z&sv=2024-11-04&sr=c&sig=YhWMPyMDUhAzFJQgZupJ9tY3WE0q%2F5t8dOnhucYZmNs%3D"

body = {
    "inputs": [
        {
            "source": {
                "sourceUrl": sourceSASUrl,
                "storageSource": "AzureBlob",
                "language": "en"
            },
            "targets": [
                {
                    "targetUrl": targetSASUrl,
                    "storageSource": "AzureBlob",
                    "category": "general",
                    "language": "zh-Hans"
                }
            ]
        }
    ]
}
headers = {
    'Authorization': f'Bearer {authorization_token}',
    'Content-Type': 'application/json',
}

response = requests.post(constructed_url, headers=headers, json=body)
response_headers = response.headers

print(f'response status code: {response.status_code}\nresponse status: {response.reason}\n\nresponse headers:\n')

for key, value in response_headers.items():
    print(key, ":", value)
