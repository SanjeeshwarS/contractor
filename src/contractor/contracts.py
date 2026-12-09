"""Data contracts for contractor.

A contract is a Pydantic model that describes what one valid row of a dataset looks like. Loaders turn files into raw dicts, and the engine
validates each dict against a contract and collects the errors


"""
from pydantic import BaseModel, Field

from contractor.fields import NormalizedEmail, PositiveInt, Status
from contractor.money import Money


class Order(BaseModel):
    """One row of an orders dataset."""

    id: int = Field(description="Unique order ID.")
    email: NormalizedEmail = Field(description="Customer email, lowercased.")
    quantity: PositiveInt = Field(description="Number of items, must be > 0.")
    status: Status = Field(description="Current order status.")
    total: Money = Field(description="Order total, 2 decimal places.")
