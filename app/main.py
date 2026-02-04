from fastapi import FastAPI, Depends, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from database import engine, Base, get_db
from event import Event
from clock import ClockLog
from datetime import datetime, timezone
import uvicorn

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.on_event("startup")
async def init_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# --- PAGES ---

@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request})

@app.get("/clock-page", response_class=HTMLResponse)
async def clock_page(request: Request):
    return templates.TemplateResponse("clock.html", {"request": request})

# --- CALENDAR API ---

@app.get("/api/events")
async def get_events(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Event))
    events = result.scalars().all()
    # We must return 'type' and 'all_day' for the frontend color logic
    return [
        {
            "id": e.id,
            "title": e.title,
            "start": e.start_time.isoformat(),
            "end": e.end_time.isoformat(),
            "type": e.type,
            "allDay": e.all_day 
        } for e in events
    ]

@app.post("/api/events")
async def create_event(request: Request, db: AsyncSession = Depends(get_db)):
    data = await request.json()
    new_event = Event(
        title=data['title'],
        type=data['type'],
        start_time=datetime.fromisoformat(data['start_time']),
        end_time=datetime.fromisoformat(data['end_time']),
        all_day=data.get('all_day', False),
        user_id=1 # Hardcoded for now
    )
    db.add(new_event)
    await db.commit()
    return {"status": "success"}

# --- CLOCK API ---

@app.get("/api/clock/status")
async def get_clock_status(db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(ClockLog).where(and_(ClockLog.user_id == 1, ClockLog.end_time == None))
    )
    active_log = result.scalars().first()
    return {
        "is_clocked_in": bool(active_log), 
        "start_time": active_log.start_time.isoformat() if active_log else None
    }

@app.get("/api/clock/history")
async def get_clock_history(db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(ClockLog).where(ClockLog.user_id == 1).order_by(ClockLog.start_time.desc()).limit(10)
    )
    logs = result.scalars().all()
    
    history = []
    for log in logs:
        duration = None
        if log.start_time and log.end_time:
            diff = log.end_time - log.start_time
            # Format as Hours:Minutes
            hours, remainder = divmod(diff.total_seconds(), 3600)
            minutes = remainder // 60
            duration = f"{int(hours)}h {int(minutes)}m"
            
        history.append({
            "start_time": log.start_time.isoformat(),
            "end_time": log.end_time.isoformat() if log.end_time else None,
            "duration": duration
        })
    return history
    
@app.post("/api/clock/toggle")
async def toggle_clock(db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(ClockLog).where(and_(ClockLog.user_id == 1, ClockLog.end_time == None))
    )
    active_log = result.scalars().first()
    
    if active_log:
        active_log.end_time = datetime.now()
    else:
        db.add(ClockLog(user_id=1, start_time=datetime.now()))
    
    await db.commit()
    return {"status": "success"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)