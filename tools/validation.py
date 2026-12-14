
from tools.data_tools import (
    get_registration_status,
    get_room_details,
    get_equipment_status
)


def check_computer_availability():
    """Check whether enough computers are available."""

    registrations = get_registration_status()
    lab1 = get_room_details("Lab 1")
    equipment = get_equipment_status()

    # Number of participants who need computers.
    required = registrations.get("computer_required")

    # Working computers in Lab 1.
    lab_computers = lab1.get("working_pc_count", 0)

    # Additional department devices.
    department_devices = equipment.get("department_devices", {})
    extra_devices = department_devices.get("count", 0)

    # Total available computers.
    total_available = lab_computers + extra_devices

    # If the registration breakdown is unknown, we cannot validate demand.
    if required is None:
        return {
            "status": "needs_information",
            "message": "The number of participants requiring computers is unknown."
        }

    shortage = max(0, required - total_available)
    spare = max(0, total_available - required)

    return {
        "required": required,
        "lab_computers": lab_computers,
        "department_devices": extra_devices,
        "total_available": total_available,
        "shortage": shortage,
        "spare": spare,
        "status": "pass" if shortage == 0 else "fail"
    }



def check_room_availability():
    """Check room booking and seating capacity."""

    registrations = get_registration_status()
    total_attendees = registrations.get("current_signups", 0)

    lab1 = get_room_details("Lab 1")

    seminar = get_room_details("Seminar Hall")

    results = []

    for room in [lab1, seminar]:
        capacity = room.get("seating_capacity")
        booking = room.get("booking_status")

        if booking != "confirmed":
            status = "needs_confirmation"
        elif capacity is None:
            status = "needs_information"
        elif capacity < total_attendees:
            status = "insufficient_capacity"
        else:
            status = "pass"

        results.append({
            "room": room["name"],
            "booking_status": booking,
            "seating_capacity": capacity,
            "required_seats": total_attendees,
            "status": status
        })

    return results



def check_equipment_timing():
    """Check whether additional devices are available during practical."""

    equipment = get_equipment_status()
    devices = equipment.get("department_devices", {})

    practical_start = "16:00"
    practical_end = "17:00"

    available_start = devices.get("available_start")
    available_end = devices.get("available_end")

    timing_ok = (
        available_start is not None
        and available_end is not None
        and available_start <= practical_start
        and available_end >= practical_end
    )

    if not timing_ok:
        status = "fail"
    elif devices.get("request_status") != "confirmed":
        status = "needs_confirmation"
    else:
        status = "pass"

    return {
        "device_count": devices.get("count", 0),
        "available_start": available_start,
        "available_end": available_end,
        "required_start": practical_start,
        "required_end": practical_end,
        "request_status": devices.get("request_status"),
        "timing_compatible": timing_ok,
        "status": status
    }



from tools.data_tools import get_volunteer_availability


def check_volunteer_coverage():
    """Check volunteer coverage during the practical."""

    data = get_volunteer_availability()
    volunteers = data.get("volunteers", [])

    practical_start = "16:00"
    practical_end = "17:00"

    available = []

    for volunteer in volunteers:
        if (
            volunteer["available_start"] <= practical_start
            and volunteer["available_end"] >= practical_end
        ):
            available.append(volunteer)

    second_room_support = any(
        volunteer.get("assigned_room") == "second_room_only"
        and volunteer.get("knows_exercise")
        for volunteer in available
    )

    return {
        "available_volunteers": [
            volunteer["name"] for volunteer in available
        ],
        "second_room_support": second_room_support,
        "status": "pass" if second_room_support else "needs_support"
    }



def validate_workshop_plan():
    """Run all workshop checks and return one combined report."""

    computer_check = check_computer_availability()
    room_check = check_room_availability()
    equipment_check = check_equipment_timing()
    volunteer_check = check_volunteer_coverage()

    checks = {
        "computers": computer_check,
        "rooms": room_check,
        "equipment": equipment_check,
        "volunteers": volunteer_check
    }

    # Collect all statuses from the checks.
    statuses = []

    statuses.append(computer_check["status"])

    for room in room_check:
        statuses.append(room["status"])

    statuses.append(equipment_check["status"])
    statuses.append(volunteer_check["status"])

    # Determine the overall plan status.
    if "fail" in statuses or "insufficient_capacity" in statuses:
        overall_status = "not_feasible"
    elif (
        "needs_information" in statuses
        or "needs_confirmation" in statuses
        or "needs_support" in statuses
    ):
        overall_status = "needs_attention"
    else:
        overall_status = "feasible"

    return {
        "overall_status": overall_status,
        "checks": checks
    }
