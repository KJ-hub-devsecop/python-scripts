import boto3

s3 = boto3.client("s3")
buckets = s3.list_buckets()["Buckets"]

for b in buckets:
    name = b["Name"]
    acl = s3.get_bucket_acl(Bucket=name)
    print(f"{name} ACL:", acl)
