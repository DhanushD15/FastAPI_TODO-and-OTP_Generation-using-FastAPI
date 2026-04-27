from pydantic import BaseModel


class TodoBase(BaseModel):
    title:str
    description:str | None = None
    completed:bool=False


class TodoCreate(TodoBase):
    pass

class TodoResponse(TodoBase):
    id:int
    model_config = {"from_attributes": True}

class TodoUpdate(TodoBase):
    message:str


class FileUploadResponse(BaseModel):
    message: str
    file_id: int

class CSVUploadResponse(BaseModel):
    message: str
    rows_inserted: int


class UserCreate(BaseModel):
    username: str
    password: str

class OTPVerify(BaseModel):
    username: str
    otp: str