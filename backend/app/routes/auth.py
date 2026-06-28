from fastapi import APIRouter, HTTPException, Header
from google.auth.transport import requests
from google.oauth2 import id_token
import os

router = APIRouter()

FIREBASE_PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")


@router.post("/auth/verify")
async def verify_token(authorization: str = Header(...)):
    try:
        token = authorization.replace("Bearer ", "")
        decoded = id_token.verify_firebase_token(token, requests.Request(), FIREBASE_PROJECT_ID)
        return {"uid": decoded["uid"], "email": decoded.get("email")}
    except Exception as e:
        raise HTTPException(status_code=401, detail="Invalid token")
