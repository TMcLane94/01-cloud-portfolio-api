import json
from decimal import Decimal
import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("PlantAssetStatus")


class DecimalEncoder(json.JSONEncoder):
    """Converts DynamoDB Decimal objects to standard JSON floats/ints."""
    def default(self, obj):
        if isinstance(obj, Decimal):
            return int(obj) if obj % 1 == 0 else float(obj)
        return super().default(obj)


def lambda_handler(event, context):
    asset_id = "CNC-MILL-01"

    # 1. Read current asset telemetry using table.get_item
    get_resp = table.get_item(Key={"asset_id": asset_id})
    item = get_resp.get("Item")

    if not item:
        return {
            "statusCode": 404,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"error": f"Asset {asset_id} not found"}),
        }

    # 2. Atomically increment page-view counter using table.update_item
    update_resp = table.update_item(
        Key={"asset_id": asset_id},
        UpdateExpression="SET view_count = if_not_exists(view_count, :start) + :inc",
        ExpressionAttributeValues={":inc": 1, ":start": 0},
        ReturnValues="UPDATED_NEW",
    )

    item["view_count"] = update_resp["Attributes"]["view_count"]

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(item, cls=DecimalEncoder),
    }
