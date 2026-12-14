
import json
from pathlib import Path

# Find the project's data folder.
# This works even if you run Python from a different directory.
DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_json(filename):
    """Read a JSON file and return its contents as a Python object."""
    file_path = DATA_DIR / filename

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def get_registration_status():
    """Return the current workshop registration information."""
    return load_json("registrations.json")




def get_all_room_details() -> list:
    """Return details of all rooms."""

    data = load_json("rooms.json")

    if isinstance(data, dict):
        return data["rooms"]

    return data


def get_room_details(room_name: str) -> dict:
    """Return details of a specific room."""

    rooms = get_all_room_details()

    for room in rooms:
        if room["name"].lower() == room_name.lower():
            return room

    return {
        "error": f"Room '{room_name}' was not found."
    }



def get_equipment_status():
    """Return the availability of department equipment."""
    return load_json("equipment.json")


def get_volunteer_availability():
    """Return the volunteer availability and roles."""
    return load_json("volunteers.json")
