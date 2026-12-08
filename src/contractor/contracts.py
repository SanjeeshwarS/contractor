"""Data contracts for contractor.

A contract is a Pydantic model that describes what one valid row of a dataset looks like. Loaders turn files into raw dicts, and the engine
validates each dict against a contract and collects the errors


"""
from typing import Literal
from pydantic import BaseModel, EmailStr, Field

class Order(BaseModel):
    """One row of an orders dataset.

    Validated in lax mode by default, so string values from CSV such as
    "3" are coerced to int. All field errors in a row are reported
    together, not just the first one.
    
    """
    id: int = Field(description="Unique order ID.")
    email: EmailStr = Field(description="Customer email, syntax-checked.")
    quantity: int = Field(gt=0, description="Number of items, must be > 0.")
    status: Literal["paid", "pending", "refunded"] = Field(description="Current order status.")