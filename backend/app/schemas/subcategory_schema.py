from pydantic import BaseModel


class SubcategoryCreate(BaseModel):
    name: str
    description: str | None = None
    category_id: int


class SubcategoryUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    category_id: int | None = None


class SubcategoryResponse(BaseModel):
    id: int
    name: str
    description: str | None
    category_id: int

    class Config:
        from_attributes = True