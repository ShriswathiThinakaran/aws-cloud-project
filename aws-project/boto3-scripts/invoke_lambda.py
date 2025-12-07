import boto3
import json

lambda_client = boto3.client("lambda")

response = lambda_client.invoke(
    FunctionName="S3UploadLogger",
    InvocationType="RequestResponse"
)

print("Lambda Response:")
print(response['Payload'].read().decode())
