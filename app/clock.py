from sqlalchemy import Column, Integer, DateTime
from database import Base
from datetime import datetime

class ClockLog(Base):
    __tablename__ = "clock_logs"

    id = Column(Integer, primary_key=True, index=True)
    # Changed from ForeignKey to a simple Integer
    user_id = Column(Integer, default=1) 
    start_time = Column(DateTime, default=datetime.now)
    end_time = Column(DateTime, nullable=True)