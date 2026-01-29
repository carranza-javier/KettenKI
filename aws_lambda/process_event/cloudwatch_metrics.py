"""
CloudWatch metrics helper
"""

import boto3

CW_CLIENT = boto3.client("cloudwatch")

def put_custom_metric(name: str, value: float, namespace: str = "KettenKI"):
    """Publish custom metric to CloudWatch"""
    CW_CLIENT.put_metric_data(
        Namespace=namespace,
        MetricData=[{
            "MetricName": name,
            "Value": value,
            "Unit": "None"
        }]
    )
