from pydantic import BaseModel, Field

class FallbackResponseModel(BaseModel):

    name: str = Field(description="Topic of the provided question in less than 4 words")
    params: dict = Field(description="dict in the form of {'answer': 'llm_answer'}")