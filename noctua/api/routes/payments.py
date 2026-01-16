from fastapi import APIRouter

router = APIRouter()

@router.post("/checkout")
def create_checkout_session():
    return {"url": "https://checkout.stripe.com/mock-session"}
