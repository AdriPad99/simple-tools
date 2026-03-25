from pydantic import BaseModel, Field

class NewsResponseModel(BaseModel):

    """Model that forms how the news results should be returned back by the LLM"""

    name: str = Field(description="the name of the selected tool")
    params: dict = Field(default_factory=dict, description="The parameters for the tool, if any")