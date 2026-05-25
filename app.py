import boto3

# Initialize EC2 client
ec2 = boto3.client(
    'ec2',
    region_name='us-east-1',
    aws_access_key_id='YOUR_ACCESS_KEY',        # Or use IAM role / env vars
    aws_secret_access_key='YOUR_SECRET_KEY'
)

# Create EC2 instance
response = ec2.run_instances(
    ImageId='ami-0c02fb55956c7d316',   # Amazon Linux 2 AMI (us-east-1)
    InstanceType='t2.medium',
    MinCount=1,
    MaxCount=1,
    KeyName='your-key-pair-name',       # Must exist in your AWS account
    SecurityGroupIds=['sg-xxxxxxxxxx'],  # Your security group ID
    SubnetId='subnet-xxxxxxxxxx',        # Your subnet ID
    TagSpecifications=[
        {
            'ResourceType': 'instance',
            'Tags': [{'Key': 'Name', 'Value': 'MyEC2Instance'}]
        }
    ]
)

instance_id = response['Instances'][0]['InstanceId']
print(f"EC2 Instance created: {instance_id}")
