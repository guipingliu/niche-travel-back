from sqlalchemy import Column, Integer, String, Float, JSON, Text
from app.db.base import Base

class Attraction(Base):
    __tablename__ = "attractions"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    location = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    opening_hours = Column(String(100), nullable=True)
    ticket_price = Column(Float, default=0.0)
    images = Column(JSON, default=list)  # 存储图片 URL 列表
    tags = Column(JSON, default=list)
    facilities = Column(JSON, default=list)
    recommended_season = Column(JSON, default=list)
    lat = Column(Float, nullable=False)
    lng = Column(Float, nullable=False)
