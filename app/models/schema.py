from pydantic import BaseModel
from typing import List

class TextRequest(BaseModel):
    sentences: List[str]

class VectorResponse(BaseModel):
    vectors: List[List[float]]