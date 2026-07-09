from pydantic import BaseModel


class Expense(BaseModel):
    id: int
    name: str
    done: bool = False
    tags: str | None = None
