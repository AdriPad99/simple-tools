from pydantic import BaseModel, Field

class SearchResponseModel(BaseModel):

    """Model that forms how the search results should be returned back by the LLM"""

    name: str = Field(description="the name of the selected tool")
    params: dict = Field(default_factory=dict, description="The parameters for the tool, if any")
