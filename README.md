# Serverless GenAI RAG with Amazon Bedrock & OpenSearch Serverless

A fully managed, serverless **Retrieval-Augmented Generation (RAG)** architecture built on **Amazon Bedrock** (Knowledge Bases, Agents & Foundation Models) and **Amazon OpenSearch Serverless** (Vector Engine).

![Architecture Diagram](assets/architecture-diagram.jpg)

---

## 📋 Overview

This repository provides complete solution architecture documentation, AWS Well-Architected alignment, deployment templates, and starter Python code for **Option 1: Serverless GenAI RAG with Amazon Bedrock & OpenSearch Serverless**.

### Key Features & Capabilities
- **Managed Chunking & Sync**: **Knowledge Bases for Amazon Bedrock** automates document chunking, embedding generation, and vector store synchronization.
- **Automated Embedding Pipeline**: Event-driven ingestion using **Amazon S3**, **Amazon EventBridge**, **AWS Lambda**, and **Amazon Titan Text Embeddings v2**.
- **Serverless Vector Search**: **Amazon OpenSearch Serverless (Vector Engine)** provides a k-NN vector collection with metadata filtering and automatic replica/shard management.
- **Foundation Models**: Powered by **Anthropic Claude 3.5 Sonnet / Claude 3 Haiku** for inference and **Bedrock Agents** for prompt orchestration.
- **Serverless Scaling & Security**: **Amazon API Gateway**, **AWS Lambda**, **VPC Endpoints (PrivateLink)**, **IAM least-privilege roles**, **AWS KMS**, **Secrets Manager**, **CloudWatch Logs**, and **AWS X-Ray**.

---

## 🏗️ Request Flow

1. **Client Query**: User issues a natural language query to **Amazon API Gateway** (REST/WebSocket API with IAM and throttling).
2. **Orchestration**: API Gateway invokes the **AWS Lambda Orchestrator** (query flow, prompt templating via LangChain/Bedrock Agents, session state handling).
3. **Knowledge Base Query**: Lambda forwards the query to the **Amazon Bedrock Knowledge Base**.
4. **Query Vectorization**: Bedrock converts the query to a vector embedding using **Amazon Titan Text Embeddings v2**.
5. **k-NN Vector Search**: Bedrock queries the **OpenSearch Serverless** vector index via k-NN search.
6. **Context Retrieval**: Relevant chunks and metadata are retrieved from OpenSearch Serverless.
7. **Prompt Augmentation**: Augmented prompt is sent to **Anthropic Claude 3.5 Sonnet** (or Claude 3 Haiku) foundation model.
8. **Grounded Generation**: Model generates a context-grounded response via Bedrock Agent orchestration.
9. **Persist & Respond**: Lambda saves the chat turn in **Amazon DynamoDB** and returns the response to the user.

---

## 🔄 Ingestion & Document Processing Pipeline

1. **Amazon S3 (Document Store)**: Stores raw PDF, DOCX, TXT files, and structured data.
2. **Amazon EventBridge**: Triggers automatically on S3 `PutObject` events.
3. **AWS Lambda (Chunking & Processing)**: Performs text extraction, metadata tagging, and chunking strategy.
4. **Bedrock Ingestion Job (Sync)**: Automatically converts chunks into vector embeddings via **Amazon Titan Text Embeddings v2**.
5. **OpenSearch Serverless Ingestion**: Pushes vector records into the k-NN collection.

---

## 📂 Repository Structure

```text
aws-serverless-rag-bedrock-opensearch/
├── assets/
│   └── architecture-diagram.jpg      # High-resolution AWS architecture diagram
├── docs/
│   ├── architecture-deep-dive.md     # VPC, subnets, Bedrock & OpenSearch Serverless specs
│   ├── security-and-governance.md    # IAM, PrivateLink, KMS, Secrets Manager & observability
│   └── diagrams/
│       └── flow.mmd                  # Editable Mermaid sequence diagram
├── infrastructure/
│   └── template.yaml                 # Starter AWS SAM / CloudFormation template
├── src/
│   └── lambda/
│       ├── orchestrator/
│       │   ├── handler.py            # Lambda orchestrator invoking Bedrock Knowledge Base
│       │   └── requirements.txt      # Python dependencies (boto3)
│       └── ingestion/
│           └── handler.py            # EventBridge-triggered S3 chunking & sync starter
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🚀 Quick Start & Deployment

### Prerequisites
- AWS CLI v2 configured with appropriate IAM permissions
- AWS SAM CLI
- Python 3.12+
- Amazon Bedrock model access enabled for **Claude 3.5 Sonnet** and **Titan Text Embeddings v2**
- An active **Amazon Bedrock Knowledge Base** backed by **OpenSearch Serverless**

### Deploy the Orchestration Stack
```bash
cd infrastructure
sam build
sam deploy --guided
```

---

## 📝 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
