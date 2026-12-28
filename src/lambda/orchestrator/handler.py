import json
import os
import boto3
from datetime import datetime, timezone

bedrock_agent_runtime = boto3.client("bedrock-agent-runtime")
dynamodb = boto3.resource("dynamodb")

KNOWLEDGE_BASE_ID = os.environ.get("KNOWLEDGE_BASE_ID", "")
MODEL_ARN = os.environ.get("BEDROCK_MODEL_ARN", "arn:aws:bedrock:us-east-1::foundation-model/anthropic.claude-3-5-sonnet-20240620-v1:0")
TABLE_NAME = os.environ.get("SESSION_TABLE_NAME", "ServerlessRAGSessions")
table = dynamodb.Table(TABLE_NAME)


def lambda_handler(event, context):
    body = json.loads(event.get("body", "{}")) if isinstance(event.get("body"), str) else event
    query = body.get("query", "")
    session_id = body.get("session_id", "default-session")

    if not query:
        return {"statusCode": 400, "body": json.dumps({"error": "query is required"})}

    if not KNOWLEDGE_BASE_ID:
        return {"statusCode": 500, "body": json.dumps({"error": "KNOWLEDGE_BASE_ID is not configured"})}

    response = bedrock_agent_runtime.retrieve_and_generate(
        input={"text": query},
        retrieveAndGenerateConfiguration={
            "type": "KNOWLEDGE_BASE",
            "knowledgeBaseConfiguration": {
                "knowledgeBaseId": KNOWLEDGE_BASE_ID,
                "modelArn": MODEL_ARN,
            },
        },
    )

    answer = response.get("output", {}).get("text", "")

    table.put_item(
        Item={
            "session_id": session_id,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "query": query,
            "answer": answer,
        }
    )

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({"session_id": session_id, "answer": answer}),
    }
