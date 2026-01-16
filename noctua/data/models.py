from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, create_engine
from sqlalchemy.orm import relationship, declarative_base
import datetime

Base = declarative_base()

class Match(Base):
    __tablename__ = 'matches'

    id = Column(String, primary_key=True) # Unique ID (e.g., from source or hash)
    home_team = Column(String, nullable=False)
    away_team = Column(String, nullable=False)
    start_time = Column(DateTime, nullable=False)
    league = Column(String, nullable=True)
    
    odds = relationship("Odds", back_populates="match")

    def __repr__(self):
        return f"<Match(home='{self.home_team}', away='{self.away_team}', time='{self.start_time}')>"

class Bookmaker(Base):
    __tablename__ = 'bookmakers'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, unique=True, nullable=False)

    odds = relationship("Odds", back_populates="bookmaker")

    def __repr__(self):
        return f"<Bookmaker(name='{self.name}')>"

class Odds(Base):
    __tablename__ = 'odds'

    id = Column(Integer, primary_key=True, autoincrement=True)
    match_id = Column(String, ForeignKey('matches.id'), nullable=False)
    bookmaker_id = Column(Integer, ForeignKey('bookmakers.id'), nullable=False)
    
    home_win = Column(Float, nullable=False)
    draw = Column(Float, nullable=False)
    away_win = Column(Float, nullable=False)
    
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

    match = relationship("Match", back_populates="odds")
    bookmaker = relationship("Bookmaker", back_populates="odds")

    def __repr__(self):
        return f"<Odds(1={self.home_win}, X={self.draw}, 2={self.away_win})>"
