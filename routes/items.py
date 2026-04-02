from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from auth import get_current_user
from models import User, Ticket, Proyecto
from schemas import ProyectoCreate, ProyectoResponse, ProyectoUpdate, TicketCreate, TicketResponse, TicketUpdate, UserCreate, UserResponse

router = APIRouter()

@router.get("/", response_model=List[TicketResponse])
async def read_tickets(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(Ticket).filter(Ticket.owner_id == current_user.id).all()

@router.post("/", response_model=TicketResponse)
async def create_ticket(ticket: TicketCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_ticket = Ticket(title=ticket.title, description=ticket.description, status=ticket.status, owner_id=current_user.id)
    db.add(db_ticket)
    db.commit()
    db.refresh(db_ticket)
    return db_ticket

@router.get("/{ticket_id}", response_model=TicketResponse)
async def read_ticket(ticket_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_ticket = db.query(Ticket).filter(Ticket.id == ticket_id).filter(Ticket.owner_id == current_user.id).first()
    if db_ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return db_ticket

@router.put("/{ticket_id}", response_model=TicketResponse)
async def update_ticket(ticket_id: int, ticket: TicketUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_ticket = db.query(Ticket).filter(Ticket.id == ticket_id).filter(Ticket.owner_id == current_user.id).first()
    if db_ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    if ticket.title:
        db_ticket.title = ticket.title
    if ticket.description:
        db_ticket.description = ticket.description
    if ticket.status:
        db_ticket.status = ticket.status
    db.commit()
    db.refresh(db_ticket)
    return db_ticket

@router.delete("/{ticket_id}")
async def delete_ticket(ticket_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_ticket = db.query(Ticket).filter(Ticket.id == ticket_id).filter(Ticket.owner_id == current_user.id).first()
    if db_ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    db.delete(db_ticket)
    db.commit()
    return {"message": "Ticket deleted"}

@router.get("/proyectos/", response_model=List[ProyectoResponse])
async def read_proyectos(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(Proyecto).filter(Proyecto.owner_id == current_user.id).all()

@router.post("/proyectos/", response_model=ProyectoResponse)
async def create_proyecto(proyecto: ProyectoCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_proyecto = Proyecto(name=proyecto.name, description=proyecto.description, owner_id=current_user.id)
    db.add(db_proyecto)
    db.commit()
    db.refresh(db_proyecto)
    return db_proyecto

@router.get("/proyectos/{proyecto_id}", response_model=ProyectoResponse)
async def read_proyecto(proyecto_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_proyecto = db.query(Proyecto).filter(Proyecto.id == proyecto_id).filter(Proyecto.owner_id == current_user.id).first()
    if db_proyecto is None:
        raise HTTPException(status_code=404, detail="Proyecto not found")
    return db_proyecto

@router.put("/proyectos/{proyecto_id}", response_model=ProyectoResponse)
async def update_proyecto(proyecto_id: int, proyecto: ProyectoUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_proyecto = db.query(Proyecto).filter(Proyecto.id == proyecto_id).filter(Proyecto.owner_id == current_user.id).first()
    if db_proyecto is None:
        raise HTTPException(status_code=404, detail="Proyecto not found")
    if proyecto.name:
        db_proyecto.name = proyecto.name
    if proyecto.description:
        db_proyecto.description = proyecto.description
    db.commit()
    db.refresh(db_proyecto)
    return db_proyecto

@router.delete("/proyectos/{proyecto_id}")
async def delete_proyecto(proyecto_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_proyecto = db.query(Proyecto).filter(Proyecto.id == proyecto_id).filter(Proyecto.owner_id == current_user.id).first()
    if db_proyecto is None:
        raise HTTPException(status_code=404, detail="Proyecto not found")
    db.delete(db_proyecto)
    db.commit()
    return {"message": "Proyecto deleted"}