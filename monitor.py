import boto3
from datetime import datetime, timezone

def get_ec2_instances():
    ec2 = boto3.client("ec2")
    response = ec2.describe_instances()

    instances = []

    for reservation in response.get("Reservations", []):
        for instance in reservation.get("Instances", []):
            launch_time = instance.get("LaunchTime")
            uptime_hours = None

            if launch_time:
                now = datetime.now(timezone.utc)
                uptime = now - launch_time
                uptime_hours = round(uptime.total_seconds() / 3600, 2)

            instances.append({
                "InstanceId": instance.get("InstanceId", "N/A"),
                "State": instance.get("State", {}).get("Name", "N/A"),
                "Type": instance.get("InstanceType", "N/A"),
                "LaunchTime": launch_time.isoformat() if launch_time else "N/A",
                "UptimeHours": uptime_hours if uptime_hours is not None else "N/A",
            })

    return instances

def print_report(instances):
    print("EC2 Usage Report")
    print("=" * 50)

    if not instances:
        print("No EC2 instances found.")
        return

    for inst in instances:
        print(f"Instance ID : {inst['InstanceId']}")
        print(f"State       : {inst['State']}")
        print(f"Type        : {inst['Type']}")
        print(f"Launch Time : {inst['LaunchTime']}")
        print(f"Uptime (hrs): {inst['UptimeHours']}")
        print("-" * 50)

if __name__ == "__main__":
    try:
        instances = get_ec2_instances()
        print_report(instances)
    except Exception as e:
        print(f"Error: {e}")
