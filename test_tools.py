
from tools.data_tools import (
    get_registration_status,
    get_room_details,
    get_equipment_status,
    get_volunteer_availability,
    
)

print("\n--- REGISTRATIONS ---")
print(get_registration_status())

print("\n--- LAB 1 DETAILS ---")
print(get_room_details("Lab 1"))

print("\n--- EQUIPMENT ---")
print(get_equipment_status())

print("\n--- VOLUNTEERS ---")
print(get_volunteer_availability())

from tools.validation import (
    check_computer_availability,
    check_room_availability,
    check_equipment_timing,
    check_volunteer_coverage,

)
print("\n--- COMPUTER VALIDATION ---")
print(check_computer_availability())

print("\n--- ROOM VALIDATION ---")
print(check_room_availability())

print("\n--- EQUIPMENT TIMING ---")
print(check_equipment_timing())

print("\n--- VOLUNTEER VALIDATION ---")
print(check_volunteer_coverage())

from tools.validation import validate_workshop_plan

print("\n--- COMPLETE WORKSHOP VALIDATION ---")
print(validate_workshop_plan())