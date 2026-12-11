from pydantic import BaseModel, Field

class MemoCreateModel(BaseModel):
    title:str = Field(min_length=2, max_length=5, examples=["제목입력"])
    content:str = Field(min_length=2, max_length=5, examples=["내용입력"])