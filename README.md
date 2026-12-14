# TDA_ML_Task1

# TDA Event Ops Agent

An AI-powered event operations assistant built with Python, Google Gemini, and Streamlit. The project aims to help event organisers assess event feasibility, manage resources, identify scheduling conflicts, and respond to changing event requirements through natural-language interaction.

## Overview

The **TDA Event Ops Agent** is being developed around a Python workshop scenario. It uses an LLM connected to structured event data and custom Python functions to analyse operational requirements.

Instead of manually checking registrations, room availability, computer requirements, equipment, and volunteer schedules, organisers can interact with the agent using natural language.

For example:

- "How many working computers are available in Lab 1?"
- "Give me a complete assessment of the current workshop plan."
- "What is the seating capacity of the Seminar Hall?"

The agent retrieves information using Python tools and provides an assessment based on the available data.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Core application logic |
| Google Gemini API | LLM and natural-language interaction |
| Google GenAI SDK | Gemini API integration and tool calling |
| Streamlit | Planned web-based user interface |
| JSON | Structured event data storage |
| python-dotenv | Environment variable management |

## Current Features

- **AI-powered interaction:** Communicate with the event operations agent using natural language.
- **Function calling:** Gemini can invoke custom Python functions to retrieve event information.
- **Registration tracking:** Retrieve participant registration details and computer requirements.
- **Room management:** Access room booking information, seating capacity, and working PC inventory.
- **Equipment tracking:** Check department device availability and request status.
- **Volunteer tracking:** Retrieve volunteer availability and room assignments.
- **Feasibility validation:** Run checks covering computers, rooms, equipment timing, and volunteer coverage.
- **Missing information detection:** Identify unknown capacities and pending confirmations rather than treating them as approved.

## Project Structure

```text
tda-event-ops-agent/
│
├── data/
│   ├── registrations.json
│   ├── rooms.json
│   ├── equipment.json
│   └── volunteers.json
│
├── tools/
│   ├── __init__.py
│   ├── data_tools.py
│   └── validation.py
│
├── agent.py
├── app.py
├── test_tools.py
├── check_gemini.py
├── requirements.txt
├── .env
└── .gitignore
```

### Main Components

**1. Data Layer — `data/`**

Stores structured information about:
- Event registrations
- Room bookings and facilities
- Department equipment
- Volunteer availability

**2. Data Tools — `tools/data_tools.py`**

Contains Python functions that load JSON data and expose information to the agent.

**3. Validation Engine — `tools/validation.py`**

Contains validation functions for:
- Computer availability
- Room capacity and booking status
- Equipment availability and timing
- Volunteer coverage

The validation engine combines these checks to produce an overall workshop feasibility assessment.

**4. AI Agent — `agent.py`**

Connects Google Gemini with the custom Python functions. It handles organiser queries and uses function calling to retrieve event data and validation results.

**5. User Interface — `app.py`**

Reserved for the Streamlit interface, which will provide a more accessible way for organisers to interact with the agent.

## Example Scenario

The project uses a TDA Python Workshop with the following baseline schedule:

| Activity | Time |
|---|---|
| Live demonstration | 3:30 PM – 4:00 PM |
| Practical session | 4:00 PM – 5:00 PM |
| Total event duration | 3:30 PM – 5:00 PM |

The scenario includes three rooms:

- **Lab 1:** Confirmed booking, projector, 40 PCs in inventory, and 34 working PCs.
- **Lab 2:** Available only during the demonstration period.
- **Seminar Hall:** Seating capacity of 70, projector, and no computers; booking awaits confirmation.

The agent evaluates the available resources against participant requirements and identifies operational constraints.

## Setup and Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd tda-event-ops-agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Obtain an API key from [Google AI Studio](https://aistudio.google.com/apikey).

Never commit your API key or `.env` file to GitHub.

### 5. Run the agent

```bash
python agent.py
```

You can then enter queries in the terminal and interact with the agent.

## Testing

Test the data retrieval functions:

```bash
python test_tools.py
```

Test Gemini API connectivity:

```bash
python check_gemini.py
```

## Development Roadmap

- [x] Project structure and environment setup
- [x] Structured JSON event data
- [x] Python data retrieval tools
- [x] Event feasibility validation engine
- [x] Gemini API integration
- [x] Gemini function calling
- [ ] Automatic updates to event registration and resource data
- [ ] Multi-turn scenario update handling with persistent event state
- [ ] Improved resource allocation and room-splitting logic
- [ ] Streamlit-based organiser dashboard
- [ ] End-to-end scenario testing

## Future Improvements

The planned system will support more advanced operational workflows, including:

- Automatically updating event information from organiser messages.
- Recalculating feasibility after changes in registrations or resource availability.
- Detecting resource shortages and suggesting alternatives.
- Handling room allocation and participant distribution.
- Tracking pending approvals and confirmation requirements.
- Maintaining event state across multiple updates.

## Security

- API keys are stored in environment variables.
- `.env` and virtual environment directories should be excluded from version control.
- Event data is currently stored locally in JSON files.

## Author

**Harshit S**  
Computer Science and Engineering Student

---

*Built as an AI-powered event operations assistant using Python and Google Gemini.*
