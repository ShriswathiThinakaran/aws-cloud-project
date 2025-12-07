import boto3

ec2 = boto3.client("ec2")

response = ec2.describe_instances()

print("Running EC2 Instances:")
for reservation in response["Reservations"]:
    for instance in reservation["Instances"]:
        print("Instance ID:", instance["InstanceId"])
