from pydantic import BaseModel
class ToDoBase(BaseModel):
    title:str
    description:str | None = None
    completed : bool = False

class TodoCreate(ToDoBase):
    pass

class Todo(ToDoBase):
    id:int
    class Config:
        orm_mode = True