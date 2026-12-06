# Weekly Study Time Tracker

## Project Description
The Weekly Study Time Tracker is a menu-driven Python application that helps students record and analyse their study time over one week.

## Features
1. Add a study session.
2. View saved study sessions.
3. Display study summaries.
4. Generate charts using Matplotlib.
5. Save and reload sessions using CSV.

## Technologies Used
- Python
- NumPy
- Pandas
- Matplotlib
- CSV file handling
- Object-Oriented Programming

## Project Files
- `study_tracker.py` – Main Python program.
- `study_log.csv` – Saved study sessions.
- `README.md` – Project documentation.
- `subject_chart.png` – Bar chart showing total study time by subject.
- `daily_chart.png` – Line chart showing total study time by day.

## Installation
Install the required libraries:

```bash
python -m pip install numpy pandas matplotlib
```

## How to Run
Open the terminal in the project folder and execute:

```bash
python study_tracker.py
```

## Testing
- Valid study session: Passed.
- Invalid negative minutes: Passed.
- Viewing saved sessions: Passed.
- CSV persistence after restarting: Passed.
- Missing CSV file: Passed.
- Subject and day summaries: Passed.
- Both charts displayed successfully: Passed.

## Observations
1. Monday and Tuesday had the highest study time (100 minutes each), while Sunday had the lowest (30 minutes).
2. Python had the highest subject-wise study time (235 minutes).

## Author
Om Jagdish Behera