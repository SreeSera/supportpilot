from fastapi import APIRouter

from app.crud import ticket as crud
from app.schemas.error import ErrorResponse
from app.schemas.ticket import Ticket, TicketCreate

router = APIRouter(prefix="/tickets", tags=["tickets"])


print(">>> tickets routes loaded")


@router.get("", response_model=list[Ticket])
def list_tickets():
    return crud.list_tickets()


@router.get(
    "/{ticket_id}", response_model=Ticket, responses={404: {"model": ErrorResponse}}
)
def get_ticket(ticket_id: int):
    return crud.get_ticket(ticket_id)


@router.post(
    "",
    response_model=Ticket,
    status_code=201,
    responses={422: {"model": ErrorResponse}},
)
def create_ticket(data: TicketCreate):
    return crud.create_ticket(data)
