from fastapi import APIRouter, HTTPException

from app.crud import ticket as crud
from app.schemas.ticket import Ticket, TicketCreate

router = APIRouter(prefix="/tickets", tags=["tickets"])


@router.get("", response_model=list[Ticket])
def list_tickets():
    return crud.list_tickets()


@router.get("/{ticket_id}", response_model=Ticket)
def get_ticket(ticket_id: int):
    ticket = crud.get_ticket(ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket


@router.post("", response_model=Ticket, status_code=201)
def create_ticket(data: TicketCreate):
    return crud.create_ticket(data)
