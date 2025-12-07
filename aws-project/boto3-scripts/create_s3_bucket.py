import boto3

s3 = boto3.client("s3")

bucket_name = "my-boto3-bucket-test12345"

# NO LocationConstraint needed for us-east-1
s3.create_bucket(Bucket=bucket_name)

print("Bucket created:", bucket_name)

# Upload a test file
with open("test.txt", "w") as f:
    f.write("This is a test file uploaded by boto3.")

s3.upload_file("test.txt", bucket_name, "test.txt")
print("File uploaded.")
