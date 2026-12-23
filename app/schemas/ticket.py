from pydantic import BaseModel, ConfigDict


class TicketRead(BaseModel):
    """What the API sends back."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    customer: str
    message: str
    status: str


class TicketCreate(BaseModel):
    """What a client sends to create a ticket."""

    customer: str
    message: str
