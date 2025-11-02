import urllib.request
import json
from azure.ai.ml import MLClient
from azure.identity import ClientSecretCredential

subscription_id = "{Subscription_ID}"
resource_group = "test-aml"
workspace = "test-aml-southeastasia"
endpoint_name = "cli-test-endpoint"

ml_client = MLClient(
    ClientSecretCredential(
        tenant_id="{Tenant_ID}",
        client_id="{Client_ID}",
        client_secret="{Client_Secret}"
    ),
    subscription_id,
    resource_group,
    workspace
)
data = {"data": [
    [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
]}
body = str.encode(json.dumps(data))
scoring_uri = ml_client.online_endpoints.get(name=endpoint_name).scoring_uri
DATA_PLANE_TOKEN = ml_client.online_endpoints.get_keys(name=endpoint_name).access_token
EXPIRY_TIME_UTC = ml_client.online_endpoints.get_keys(name=endpoint_name).expiry_time_utc
print(EXPIRY_TIME_UTC)

api_key = DATA_PLANE_TOKEN
headers = {
    'Content-Type': 'application/json',
    'Authorization': ('Bearer ' + api_key)
}
req = urllib.request.Request(scoring_uri, body, headers)
try:
    response = urllib.request.urlopen(req)
    result = response.read()
    print(result)
except urllib.error.HTTPError as error:
    print("The request failed with status code: " + str(error.code))
    # Print the headers - they include the requert ID and the timestamp, which are useful for debugging the failure
    print(error.info())
    print(error.read().decode("utf8", 'ignore'))
