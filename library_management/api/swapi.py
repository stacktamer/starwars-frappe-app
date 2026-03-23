import requests
import frappe

@frappe.whitelist()
def fetch_character(character_id: int):
    url = f"https://swapi.dev/api/people/{character_id}/"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
    
        if response.status_code != 200:
            frappe.throw("Character not found")

        if frappe.db.exists("Star Wars Character", {"character_id": character_id}):
            frappe.throw("Character already exists")

        data = response.json()

        # Create new document
        doc = frappe.get_doc({
            "doctype": "Star Wars Character",
            "character_id": character_id,
            "character_name": data.get("name"),
            "height": data.get("height"),
            "mass": data.get("mass"),
            "birth_year": data.get("birth_year")
        })
        
        doc.insert()
        frappe.db.commit()

        return doc.character_name
    except Exception as e:
        frappe.throw(f"API Error: {str(e)}")
    