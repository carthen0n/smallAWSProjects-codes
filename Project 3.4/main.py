import json
import uuid

# Temporary in-memory database
items = {}


def response(status, body):
    return {
        "statusCode": status,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(body)
    }


def lambda_handler(event, context):
    method = event["httpMethod"]
    path = event["path"]
    path_params = event.get("pathParameters") or {}

    # CREATE
    if method == "POST" and path == "/items":
        body = json.loads(event["body"])

        item_id = str(uuid.uuid4())

        items[item_id] = {
            "id": item_id,
            "name": body.get("name"),
            "price": body.get("price")
        }

        return response(201, items[item_id])

    # READ ALL
    elif method == "GET" and path == "/items":
        return response(200, list(items.values()))

    # READ ONE
    elif method == "GET" and "id" in path_params:
        item_id = path_params["id"]

        if item_id not in items:
            return response(404, {"message": "Item not found"})

        return response(200, items[item_id])

    # UPDATE
    elif method == "PUT" and "id" in path_params:
        item_id = path_params["id"]

        if item_id not in items:
            return response(404, {"message": "Item not found"})

        body = json.loads(event["body"])

        items[item_id]["name"] = body.get("name", items[item_id]["name"])
        items[item_id]["price"] = body.get("price", items[item_id]["price"])

        return response(200, items[item_id])

    # DELETE
    elif method == "DELETE" and "id" in path_params:
        item_id = path_params["id"]

        if item_id not in items:
            return response(404, {"message": "Item not found"})

        del items[item_id]

        return response(200, {"message": "Item deleted"})

    return response(400, {"message": "Invalid request"})