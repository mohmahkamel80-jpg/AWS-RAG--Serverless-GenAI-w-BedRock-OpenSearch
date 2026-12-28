# Security, Governance & Observability

## Security & Privacy
- **VPC Endpoints (PrivateLink)**: Keeps Bedrock and OpenSearch traffic off the public internet.
- **AWS KMS Encryption**: Encrypts S3 documents, DynamoDB session tables, and OpenSearch Serverless collections at rest.
- **AWS Secrets Manager**: Stores and manages API keys and access credentials.
- **IAM Least-Privilege**: Scoped execution roles for Lambda allowing only `bedrock:RetrieveAndGenerate`, `bedrock:InvokeModel`, `bedrock:StartIngestionJob`, and DynamoDB read/write on the session table.

## Observability
- **Amazon CloudWatch**: Execution logs, API Gateway/Lambda metrics, and Bedrock invocation monitoring.
- **AWS X-Ray**: End-to-end distributed tracing for Lambda and Bedrock calls.
