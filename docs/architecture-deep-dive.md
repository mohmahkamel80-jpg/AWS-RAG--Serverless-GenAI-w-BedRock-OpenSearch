# Architecture Deep Dive

## 1. Network & Compute Layer
- **AWS Region**: `us-east-1` (configurable via parameters)
- **VPC CIDR**: `10.0.0.0/16`
- **Public Subnet**: Hosts **Amazon API Gateway** (REST/WebSocket API with IAM authorization and throttling).
- **Application Subnet**: Hosts the **AWS Lambda Orchestrator** and **VPC Endpoints (PrivateLink)** for private communication with Amazon Bedrock.
- **Private Data Subnet**: Hosts **Amazon OpenSearch Serverless (Vector Engine)**.

## 2. Generative AI & Vector Store
| Service | Role | Key Capabilities |
| :--- | :--- | :--- |
| **Knowledge Bases for Amazon Bedrock** | Managed RAG | Chunking, embedding generation, and retrieval orchestration |
| **Foundation Models** | Inference & Embeddings | Anthropic Claude 3.5 Sonnet / Claude 3 Haiku, Amazon Titan Text Embeddings v2 |
| **Bedrock Agent** | Prompt Orchestrator | Tool use, prompt templating, and multi-step reasoning |
| **OpenSearch Serverless** | Vector Engine | k-NN search index, metadata filtering, automatic replica/shard management |
| **Amazon DynamoDB** | Session Cache | Conversation history and session state persistence |
