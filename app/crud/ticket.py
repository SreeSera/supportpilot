from app.exceptions.errors import TicketNotFoundError          
from app.schemas.ticket import Ticket, TicketCreate
import logging

logger = logging.getLogger(__name__)

_tickets: list[Ticket] = [
    Ticket(id=1, customer="Anu", message="My order #5531 hasn't arrived.", status="open"),
    Ticket(id=2, customer="Rahul", message="How do I reset my password?", status="closed"),
]


def list_tickets() -> list[Ticket]:
    return _tickets


def get_ticket(ticket_id: int) -> Ticket:                       
    ticket = next((t for t in _tickets if t.id == ticket_id), None)
    if ticket is None:                                          
        raise TicketNotFoundError(ticket_id)                    
    return ticket


def create_ticket(data: TicketCreate) -> Ticket:
    new_id = max((t.id for t in _tickets), default=0) + 1
    ticket = Ticket(id=new_id, customer=data.customer, message=data.message, status="open")
    _tickets.append(ticket)
    logger.info("Created ticket id=%s", ticket.id)
    return ticket