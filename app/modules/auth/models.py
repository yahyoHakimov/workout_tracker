from sqlalchemy import Integer, String, Column, DateTime
from app.core.database import Base
from sqlalchemy.sql import func

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index = True)
    name = Column(String, nullable=False)
    username = Column(String, nullable=False)
    phone_number = Column(String,nullable=False)
    hashed_password = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())