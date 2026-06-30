import os
import boto3
from app.config import settings


class BedrockPolicyService:
    def __init__(self):
        self.local_mode = os.getenv("LOCAL_MODE", "true").lower() == "true"
        self.client = None

        if not self.local_mode:
            self.client = boto3.client(
                "bedrock-agent-runtime",
                region_name=settings.AWS_REGION,
            )

    def search_policy(self, question: str) -> str:
        if self.local_mode:
            return (
                "Local policy context: MRI requires prior authorization. "
                "Approval is supported when physical therapy is completed for 6 weeks "
                "or red-flag symptoms such as trauma, cancer, or neurological deficit are present."
            )

        response = self.client.retrieve_and_generate(
            input={"text": question},
            retrieveAndGenerateConfiguration={
                "type": "KNOWLEDGE_BASE",
                "knowledgeBaseConfiguration": {
                    "knowledgeBaseId": settings.BEDROCK_KB_ID,
                    "modelArn": settings.BEDROCK_MODEL_ARN,
                },
            },
        )
        return response["output"]["text"]