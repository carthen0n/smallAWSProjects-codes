import json
import os
import uuid
import boto3

table = boto3.resource("dynamodb").Table(os.environ["TABLE_NAME"])


def response(code, body):
    return {
        "statusCode": code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*"
        },
        "body": json.dumps(body)
    }


def lambda_handler(event, context):

    method = event["requestContext"]["http"]["method"]

    if method == "GET":
        items = table.scan()["Items"]
        return response(200, items)

    elif method == "POST":
        body = json.loads(event["body"])

        item = {
            "id": str(uuid.uuid4()),
            "name": body["name"]
        }

        table.put_item(Item=item)

        return response(201, item)

    elif method == "DELETE":

        item_id = event["queryStringParameters"]["id"]

        table.delete_item(
            Key={
                "id": item_id
            }
        )

        return response(200, {
            "message": "Deleted"
        })

    return response(405, {
        "message": "Method not allowed"
    })