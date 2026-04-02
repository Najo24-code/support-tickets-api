"""CSV Export"""
import csv
import io
from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from database import get_db
from models import User, Ticket, Proyecto
from auth import get_current_user

router = APIRouter()

@router.get("/tickets/csv")
def export_tickets_csv(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    items = db.query(Ticket).filter(Ticket.owner_id == current_user.id).all()
    cols  = [c.key for c in Ticket.__table__.columns]
    buf   = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(cols)
    for item in items:
        writer.writerow([getattr(item, c, "") for c in cols])
    buf.seek(0)
    return StreamingResponse(
        io.BytesIO(buf.getvalue().encode("utf-8")),
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": "attachment; filename=tickets.csv"}
    )

@router.get("/proyectos/csv")
def export_proyectos_csv(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    items = db.query(Proyecto).filter(Proyecto.owner_id == current_user.id).all()
    cols  = [c.key for c in Proyecto.__table__.columns]
    buf   = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(cols)
    for item in items:
        writer.writerow([getattr(item, c, "") for c in cols])
    buf.seek(0)
    return StreamingResponse(
        io.BytesIO(buf.getvalue().encode("utf-8")),
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": "attachment; filename=proyectos.csv"}
    )
