from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud import ticket as crud
from app.db.sessions import get_session
from app.schemas.error import ErrorResponse
from app.schemas.ticket import TicketCreate, TicketRead

router = APIRouter(prefix="/tickets", tags=["tickets"])

SessionDep = Annotated[AsyncSession, Depends(get_session)]


@router.get("", response_model=list[TicketRead])
async def list_tickets(session: SessionDep):
    return await crud.list_tickets(session)


@router.get(
    "/{ticket_id}",
    response_model=TicketRead,
    responses={404: {"model": ErrorResponse}},
)
async def get_ticket(ticket_id: int, session: SessionDep):
    return await crud.get_ticket(session, ticket_id)


@router.post(
    "",
    response_model=TicketRead,
    status_code=201,
    responses={422: {"model": ErrorResponse}},
)
async def create_ticket(data: TicketCreate, session: SessionDep):
    return await crud.create_ticket(session, data)
