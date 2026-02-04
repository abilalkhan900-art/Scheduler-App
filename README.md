Scheduler & Time Tracker (Full-Stack Docker)
A robust, containerized scheduling application built with FastAPI, PostgreSQL, and FullCalendar. This project features a color-coded event management system and a real-time work shift tracker.

Quick Start
Ensure you have Docker Desktop installed.

Clone the repository:

Bash

git clone https://github.com/abilalkhan900-art/Scheduler-App.git
cd scheduler-app
Launch with Docker Compose:

Bash

docker compose up --build
Access the App:

Dashboard/Calendar: http://localhost:8000

Clock In/Out: http://localhost:8000/clock-page

The Tech Stack
Backend: FastAPI (Python 3.12)

Database: PostgreSQL 16

ORM: SQLAlchemy (Async)

Frontend: Jinja2 Templates, Bootstrap 5, FullCalendar JS

Infrastructure: Docker & Docker Compose

Architecture Overview
The system runs two main services in parallel:

web: The FastAPI application handling routing, API logic, and template rendering.

db: A PostgreSQL instance storing events and time logs in a persistent volume.

The "Trial & Error" Log (The 'lol' Section)
Building this wasn't just a straight line. We hit some classic development hurdles that provided great learning moments:

1. The "Chicken and the Egg" Foreign Key Crisis
The Problem: We wiped the database and tried to start fresh, but the app crashed on startup with a NoReferencedTableError.

The Cause: The Event model was looking for a users table to link a Foreign Key, but we hadn't built the User system yet.

The Fix: We decoupled the models by removing the strict ForeignKey constraint and using a simple Integer for user_id, allowing the app to run independently while we focused on core features.

2. The Database Connection Race Condition
The Problem: Docker would start both the web and db containers, but the web app would crash with ConnectionRefusedError.

The Cause: The Python app was faster than the Postgres database. It tried to connect before Postgres was "ready to accept connections."

The Fix: Implemented a "Restart Policy" in docker-compose.yml and learned that sometimes the database needs a few extra seconds to wake up!

3. The "Ghost of Schemas Past"
The Problem: We changed the table columns (adding all_day and type), but the new features weren't working.

The Cause: SQLAlchemy's create_all doesn't modify existing tables. The old database structure was still haunting the Postgres volume.

The Fix: Used docker compose down -v to nuking the old volumes and force a fresh schema synchronization.

4. The "Page Inception" Bug
The Problem: Navigating to the Clock page just showed the Calendar again.

The Cause: clock.html had accidentally become a duplicate of dashboard.html.

The Fix: Built a dedicated UI for the Time Tracker with a custom JavaScript interval timer.

Feature Breakdown
Color-Coded Events
Events are categorized and styled dynamically:

Appointment: Green

Internal Meeting: Blue

Bathroom Break: Yellow

Normal Break: Orange

Dinner Break: Brown

Sick Leave: Pink (Solid bar)

Time Tracking
Real-time stopwatch UI.

Shift history table with automatic duration calculation.

Persistence: Even if you refresh the page, your timer stays active because the state is stored in the database.

Future Roadmap
[ ] Implement actual User Authentication (OAuth2).

[ ] Add "Edit/Delete" functionality for calendar events.

[ ] Export shift history to PDF/CSV.
