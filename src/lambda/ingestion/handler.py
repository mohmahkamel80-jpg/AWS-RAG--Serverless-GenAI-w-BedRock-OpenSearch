import json
import os
import boto3

bedrock_agent = boto3.client("bedrock-agent")
KNOWLEDGE_BASE_ID = os.environ.get("KNOWLEDGE_BASE_ID", "")
DATA_SOURCE_ID = os.environ.get("DATA_SOURCE_ID", "")


def lambda_handler(event, context):
    """
    Triggered by EventBridge on S3 PutObject events to kick off a Bedrock Knowledge Base ingestion sync.
    """
    if not KNOWLEDGE_BASE_ID or not DATA_SOURCE_ID:
        return {"statusCode": 400, "body": json.dumps({"error": "Missing KB or DataSource ID"})}

    res = bedrock_agent.start_ingestion_job(
        knowledgeBaseId=KNOWLEDGE_BASE_ID,
        dataSourceId=DATA_SOURCE_ID,
    )
    job_id = res.get("ingestionJob", {}).get("ingestionJobId", "")
    return {"statusCode": 200, "body": json.dumps({"ingestionJobId": job_id})}
