from enum import Enum
from pydantic import BaseModel
from typing import Optional


class AddCategory(BaseModel):
    name: str

class Status(Enum):
    ACTIVE = "active"
    IN_ACTIVE = "in_active"

class AddProduct(BaseModel):

    category_id: str  # as it will be long built-in id of mongodb we will consider as str
    name: str
    description: str
    price: float
    status: Status = 'active'


class UpdateProduct(BaseModel):
    """
    Here name field is removed because, user can update everything except name. And if user has wrongly entered the name
    it has to delete the product and then add it.
    """
    product_id : str
    category_id: Optional[str]  # as it will be long built-in id of mongodb we will consider as str
    description: Optional[str]
    price: Optional[float]


class Response(BaseModel):

    message: str
    status_code: str

