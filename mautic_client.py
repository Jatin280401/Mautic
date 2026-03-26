import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv
from typing import Dict, Any, Optional

load_dotenv(override=True)

class MauticClient:
    def __init__(self):
        self.base_url = os.getenv("MAUTIC_BASE_URL", "").rstrip("/")
        self.username = os.getenv("MAUTIC_USERNAME")
        self.password = os.getenv("MAUTIC_PASSWORD")
        
    def _request(self, method: str, endpoint: str, data: Optional[Dict] = None) -> Dict[Any, Any]:
        url = f"{self.base_url}/api/{endpoint}"
        auth = HTTPBasicAuth(self.username, self.password)
        headers = {"Content-Type": "application/json"}
        
        try:
            if method.upper() == "GET":
                response = requests.get(url, auth=auth, headers=headers)
            elif method.upper() == "POST":
                response = requests.post(url, auth=auth, headers=headers, json=data)
            else:
                raise ValueError(f"Unsupported method: {method}")
            
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error communicating with Mautic API: {e}")
            if hasattr(e, 'response') and e.response is not None:
                print(f"Response: {e.response.text}")
            raise

    def get_contacts(self) -> Dict[Any, Any]:
        """Fetch a list of contacts to test the connection."""
        return self._request("GET", "contacts")

    def create_contact(self, email: str, firstname: str = "", lastname: str = "", tags: list = None) -> Dict[Any, Any]:
        """Create a new contact in Mautic."""
        data: Dict[str, Any] = {"email": email}
        if firstname:
            data["firstname"] = firstname
        if lastname:
            data["lastname"] = lastname
        if tags:
            data["tags"] = tags
        
        return self._request("POST", "contacts/new", data=data)

    def search_contact_by_email(self, email: str) -> Dict[Any, Any]:
        """Search Mautic contacts by email."""
        return self._request("GET", f"contacts?search=email:{email}")

    def add_points(self, contact_id: int, points: int = 10) -> Dict[Any, Any]:
        """Add points to a specific contact ID in Mautic."""
        return self._request("POST", f"contacts/{contact_id}/points/plus/{points}")
