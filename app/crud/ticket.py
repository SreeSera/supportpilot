import logging

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.exceptions.errors import TicketNotFoundError
from app.models.ticket import Ticket
from app.schemas.ticket import TicketCreate

logger = logging.getLogger(__name__)


async def list_tickets(session: AsyncSession) -> list[Ticket]:
    result = await session.execute(select(Ticket).order_by(Ticket.id))
    return list(result.scalars().all())


async def get_ticket(session: AsyncSession, ticket_id: int) -> Ticket:
    ticket = await session.get(Ticket, ticket_id)
    if ticket is None:
        raise TicketNotFoundError(ticket_id)
    return ticket


async def create_ticket(session: AsyncSession, data: TicketCreate) -> Ticket:
    ticket = Ticket(customer=data.customer, message=data.message)
    session.add(ticket)
    await session.commit()
    logger.info("Created ticket id=%s", ticket.id)
    return ticket
