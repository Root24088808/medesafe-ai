medicine_db = {
    "paracetamol": {
        "salt": "acetaminophen",
        "interactions": ["ibuprofen", "warfarin", "alcohol"],
        "side_effects": ["nausea", "liver issues", "rash"]
    },
    "ibuprofen": {
        "salt": "ibuprofen",
        "interactions": ["paracetamol", "aspirin", "naproxen"],
        "side_effects": ["stomach pain", "heartburn", "dizziness"]
    },
    "amoxicillin": {
        "salt": "amoxicillin",
        "interactions": ["methotrexate", "venlafaxine"],
        "side_effects": ["diarrhea", "nausea", "vomiting"]
    },
    "aspirin": {
        "salt": "acetylsalicylic acid",
        "interactions": ["ibuprofen", "warfarin"],
        "side_effects": ["bleeding", "stomach pain", "nausea"]
    }
}

def find_medicine(name: str) -> dict | None:
    return medicine_db.get(name.lower())

def get_interactions(medicine: str) -> list[str]:
    med = find_medicine(medicine)
    if med:
        return med.get("interactions", [])
    return []

def get_side_effects(medicine: str) -> list[str]:
    med = find_medicine(medicine)
    if med:
        return med.get("side_effects", [])
    return []
