from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    AWS_REGION: str = "us-east-1"
    DATABASE_URL: str

    S3_BUCKET_NAME: str
    BEDROCK_KB_ID: str
    BEDROCK_MODEL_ARN: str

    ELIGIBILITY_MCP_URL: str
    PROVIDER_MCP_URL: str
    PRIORAUTH_MCP_URL: str
    CLAIMS_MCP_URL: str
    FRAUD_MCP_URL: str
    HUMAN_REVIEW_MCP_URL: str

    class Config:
        env_file = ".env"


settings = Settings()