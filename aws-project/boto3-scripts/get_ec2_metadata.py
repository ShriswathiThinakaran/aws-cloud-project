import requests

metadata_url = "http://169.254.169.254/latest/meta-data/"

result = requests.get(metadata_url).text
print("EC2 Metadata:\n", result)
