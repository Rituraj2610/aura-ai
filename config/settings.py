import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

class Settings:
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    MCP_CREDIT_SERVICE_URL: str = os.getenv("MCP_CREDIT_SERVICE_URL", "")
    MODEL_NAME: str = os.getenv("MODEL_NAME", "")

    @property
    def mcp_config(self) -> dict:
        """Returns the structural dictionary expected by the MultiServerMCPClient."""
        return {
            "credit-service": {
                "url": self.MCP_CREDIT_SERVICE_URL,
                "transport": "http"
            }
        }

settings = Settings()

def get_llm() -> ChatGroq:
    """Factory function for the primary LLM engine."""
    return ChatGroq(model=settings.MODEL_NAME)