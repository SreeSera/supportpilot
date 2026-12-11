from pydantic import BaseModel


class Ticket(BaseModel):
    """What the API sends back."""

    id: int
    customer: str
    message: str
    status: str


class TicketCreate(BaseModel):
    """What a client sends to create a ticket."""

    customer: str
    message: str
