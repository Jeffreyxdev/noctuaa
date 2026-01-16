from noctua.data.db import init_db, SessionLocal
from noctua.data.models import Match, Bookmaker, Odds
import datetime

def main():
    print("Initializing Database...")
    init_db()
    print("Database Initialized.")

    db = SessionLocal()

    # Create a Mock Bookmaker
    bookmaker = db.query(Bookmaker).filter_by(name="MockBookie").first()
    if not bookmaker:
        bookmaker = Bookmaker(name="MockBookie")
        db.add(bookmaker)
        db.commit()
        db.refresh(bookmaker)
        print(f"Created Bookmaker: {bookmaker}")
    else:
        print(f"Found Bookmaker: {bookmaker}")

    # Create a Mock Match
    match_id = "mock_match_001"
    match = db.query(Match).filter_by(id=match_id).first()
    if not match:
        match = Match(
            id=match_id,
            home_team="Team A",
            away_team="Team B",
            start_time=datetime.datetime.utcnow() + datetime.timedelta(days=1),
            league="Mock League"
        )
        db.add(match)
        db.commit()
        db.refresh(match)
        print(f"Created Match: {match}")
    else:
        print(f"Found Match: {match}")

    # Create Mock Odds
    odds = Odds(
        match_id=match.id,
        bookmaker_id=bookmaker.id,
        home_win=2.5,
        draw=3.2,
        away_win=2.8
    )
    db.add(odds)
    db.commit()
    print(f"Added Odds: {odds}")

    print("Verification Complete.")

if __name__ == "__main__":
    main()
