import boto3
from botocore.exceptions import ClientError, NoCredentialsError

# Configuration
REGION = "ap-south-1"
TAG_KEY = "Environment"
TAG_VALUE = "*"

# Approximate Linux On-Demand hourly prices in USD.
# Verify these prices for your region and configuration.
INSTANCE_PRICES = {
    "t2.micro": 0.0116,
    "t2.small": 0.0230,
    "t2.medium": 0.0464,
    "t3.micro": 0.0104,
    "t3.small": 0.0208,
    "t3.medium": 0.0416
}


def get_running_instances():

    ec2 = boto3.client("ec2", region_name=REGION)

    instances = []

    paginator = ec2.get_paginator("describe_instances")

    pages = paginator.paginate(
        Filters=[
            {"Name": "instance-state-name", "Values": ["running"]},
            {
                "Name": f"tag:{TAG_KEY}",
                "Values": [TAG_VALUE]
            }
        ]
    )

    for page in pages:
        for reservation in page["Reservations"]:
            for instance in reservation["Instances"]:
                instances.append(instance)

    return instances


def generate_cost_report(instances):

    total_hourly_cost = 0

    print("\n========== DEV ACCOUNT EC2 REPORT ==========")

    print("\nInstance Details:\n")

    for instance in instances:

        instance_id = instance["InstanceId"]
        instance_type = instance["InstanceType"]
        state = instance["State"]["Name"]

        hourly_price = INSTANCE_PRICES.get(instance_type)

        if hourly_price is None:
            print(f"Instance ID: {instance_id}")
            print(f"Instance Type: {instance_type}")
            print("Hourly Price: UNKNOWN - Price not configured")
            print("------------------------------------------")
            continue

        total_hourly_cost += hourly_price

        print(f"Instance ID: {instance_id}")
        print(f"Instance Type: {instance_type}")
        print(f"Status: {state}")
        print(f"Estimated Hourly Cost: ${hourly_price:.4f}")
        print("------------------------------------------")

    daily_cost = total_hourly_cost * 24
    monthly_cost = total_hourly_cost * 24 * 30

    print("\n========== COST SUMMARY ==========")
    print(f"Total Running Instances: {len(instances)}")
    print(f"Hourly Cost: ${total_hourly_cost:.4f}")
    print(f"Daily Cost: ${daily_cost:.2f}")
    print(f"Monthly Cost: ${monthly_cost:.2f}")
    print("=================================")


if __name__ == "__main__":

    print("Starting AWS EC2 Cost Estimation...")

    try:

        instances = get_running_instances()

        generate_cost_report(instances)

        print("\nReport Generated Successfully!")

    except NoCredentialsError:
        print("ERROR: AWS credentials not found.")

    except ClientError as e:
        print("AWS ERROR:", e.response["Error"]["Message"])

    except Exception as e:
        print("Unexpected ERROR:", str(e))
