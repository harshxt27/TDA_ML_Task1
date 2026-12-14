
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from tools.data_tools import (
    get_registration_status,
    get_room_details,
    get_all_room_details,
    get_equipment_status,
    get_volunteer_availability
)

from tools.validation import (
    check_computer_availability,
    check_room_availability,
    check_equipment_timing,
    check_volunteer_coverage,
    validate_workshop_plan
)

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

SYSTEM_INSTRUCTION = """
You are the TDA Python Workshop Event Operations Assistant.

You help organisers manage registrations, rooms, equipment,
computers and volunteers.

IMPORTANT DATA ACCURACY RULES:
1. Never assume a room's seating capacity if it is null or unknown.
2. A confirmed room booking does not mean its seating capacity is sufficient.
3. Always distinguish between total PCs in inventory and working PCs.
4. Never describe a pending request as approved or confirmed.
5. If information is missing, explicitly say "Unknown" and ask the organiser for confirmation.
6. Do not invent participant counts, room capacities, approvals, or resource availability.


Rules:
1. Use Python tools to retrieve actual event information.
2. Use validation tools to check feasibility.
3. Never invent missing information.
4. Distinguish confirmed bookings from pending requests.
5. Ask specific questions when information is missing.
6. Preserve previous requirements throughout the conversation.

Workshop timing:
Wednesday, 3:30 PM to 5:00 PM.
Live demo: 3:30 PM to 4:00 PM.
Practical: 4:00 PM to 5:00 PM.

Do not change the workshop timing unless explicitly asked.
"""

available_tools = [
    get_registration_status,
    get_room_details,
    get_all_room_details,
    get_equipment_status,
    get_volunteer_availability,
    check_computer_availability,
    check_room_availability,
    check_equipment_timing,
    check_volunteer_coverage,
    validate_workshop_plan
]

chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction=SYSTEM_INSTRUCTION,
        tools=available_tools,
        temperature=0.2
    )
)


def ask_agent(message):
    response = chat.send_message(message)
    return response.text


if __name__ == "__main__":

    print("\n===== TDA EVENT OPS AGENT =====")
    print("Type exit to stop.\n")

    while True:

        user_message = input("Organiser: ")

        if user_message.lower() == "exit":
            break

        try:
            answer = ask_agent(user_message)
            print("\nAgent:", answer, "\n")

        except Exception as error:
            print("\nError:", error)
