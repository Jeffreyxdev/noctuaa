from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def get_matches():
    return [{"id": "mock_match_001", "home": "Team A", "away": "Team B", "odds": {"1": 2.5, "X": 3.2, "2": 2.8}}]
