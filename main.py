from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from mautic_client import MauticClient

app = FastAPI(
    title="Mautic AI Integration POC",
    description="A simple API demonstrating how an AI agent can interact with Mautic CRM."
)

mautic_client = MauticClient()

class ContactCreate(BaseModel):
    email: str
    firstname: Optional[str] = ""
    lastname: Optional[str] = ""
    tags: Optional[List[str]] = None

@app.get("/test-connection")
async def test_mautic_connection():
    """Tests the connection to Mautic by fetching a list of contacts."""
    try:
        response = mautic_client.get_contacts()
        total_contacts = response.get('total', 0)
        return {
            "status": "success",
            "message": "Successfully connected to Mautic API!",
            "total_contacts_found": total_contacts
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/contacts")
async def create_contact(contact: ContactCreate):
    """AI Action: Create a new contact in the Mautic CRM."""
    try:
        response = mautic_client.create_contact(
            email=contact.email, 
            firstname=contact.firstname, 
            lastname=contact.lastname, 
            tags=contact.tags
        )
        return {"status": "success", "data": response.get('contact', {})}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/contacts/search")
async def search_contact(email: str):
    """AI Action: Search for a contact by email address."""
    try:
        response = mautic_client.search_contact_by_email(email)
        return {"status": "success", "total": response.get('total', 0), "contacts": response.get('contacts', {})}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/contacts/{contact_id}/points")
async def award_points(contact_id: int, points: int = 10):
    """AI Action: Award points to a contact based on high intent signals."""
    try:
        response = mautic_client.add_points(contact_id, points)
        return {"status": "success", "message": f"Added {points} points to contact {contact_id}"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
