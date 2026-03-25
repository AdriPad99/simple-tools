from pydantic import BaseModel, Field

class SummarizingResponseModel(BaseModel):

    """Model that takes in the final LLM resulting data and transforms it into a user-friendly summary/document"""

    summary: str = Field(description="A description of the provided JSON object data that is easy to understand. Don't mention the JSON object. For wiki articles only include the Extract description.")