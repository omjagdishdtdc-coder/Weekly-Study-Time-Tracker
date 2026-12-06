# Weekly Study Time Tracker

import csv
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


CSV_FILE = "study_log.csv"


class StudySession:
    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes

def add_session():
    try:
        day = int(input("Enter day (1=Monday to 7=Sunday): "))

        if day < 1 or day > 7:
            print("Invalid day. Enter a number from 1 to 7.")
            return

        subject = input("Enter subject name: ").strip()

        if not subject:
            print("Subject cannot be empty.")
            return

        minutes = int(input("Enter minutes studied: "))

        if minutes <= 0:
            print("Minutes must be a positive number.")
            return

        session = StudySession(day, subject, minutes)

        file_exists = os.path.exists(CSV_FILE)

        with open(CSV_FILE, "a", newline="") as file:
            writer = csv.writer(file)

            if not file_exists:
                writer.writerow(["day", "subject", "minutes"])

            writer.writerow([session.day, session.subject, session.minutes])

        print("Study session saved successfully!")

    except ValueError:
        print("Invalid input. Please enter whole numbers for day and minutes.")
    except OSError as error:
        print(f"File error: {error}")

def view_sessions():
    try:
        with open(CSV_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)

            print("\n========== SAVED STUDY SESSIONS ==========")

            found = False

            for row in reader:
                found = True
                day_names = {
                    1: "Monday",
                    2: "Tuesday",
                    3: "Wednesday",
                    4: "Thursday",
                    5: "Friday",
                    6: "Saturday",
                    7: "Sunday"
                }

                day = int(row["day"])

                print(
                    f"{day_names[day]} | "
                    f"{row['subject']} | "
                    f"{row['minutes']} minutes"
                )

            if not found:
                print("No study sessions found.")

    except FileNotFoundError:
        print("No study log found. Add your first study session!")
    except (ValueError, KeyError) as error:
        print(f"Invalid data in CSV file: {error}")
    except OSError as error:
        print(f"File error: {error}")

def show_summary():
    try:
        df = pd.read_csv(CSV_FILE)

        if df.empty:
            print("No study sessions available.")
            return

        # Convert minutes column into a NumPy array
        minutes_array = np.array(df["minutes"])

        total = np.sum(minutes_array)
        average = np.mean(minutes_array)
        longest = np.max(minutes_array)

        print("\n========== STUDY SUMMARY ==========")
        print(f"Total study time: {total} minutes")
        print(f"Average session: {average:.2f} minutes")
        print(f"Longest session: {longest} minutes")

        print("\nTotal minutes by subject:")
        print(df.groupby("subject")["minutes"].sum())

        print("\nTotal minutes by day:")
        print(df.groupby("day")["minutes"].sum().sort_index())

    except FileNotFoundError:
        print("Study log not found. Please add a session first.")

    except (ValueError, KeyError) as error:
        print(f"Data error: {error}")

    except OSError as error:
        print(f"File error: {error}")

def display_charts():
    try:
        df = pd.read_csv(CSV_FILE)

        if df.empty:
            print("No study data available to display charts.")
            return

        # Bar chart: Total study minutes by subject
        subject_data = df.groupby("subject")["minutes"].sum()

        plt.figure(figsize=(8, 5))
        subject_data.plot(kind="bar")

        plt.title("Total Study Time by Subject")
        plt.xlabel("Subject")
        plt.ylabel("Minutes Studied")
        plt.tight_layout()
        plt.savefig("subject_chart.png")
        plt.show()

        # Line chart: Total study minutes by day
        day_data = df.groupby("day")["minutes"].sum().sort_index()

        plt.figure(figsize=(8, 5))
        day_data.plot(kind="line", marker="o")

        plt.title("Daily Study Time")
        plt.xlabel("Day of Week (1=Monday)")
        plt.ylabel("Minutes Studied")
        plt.xticks(range(1, 8))
        plt.tight_layout()
        plt.tight_layout()
        plt.savefig("daily_chart.png")
        plt.show()

    except FileNotFoundError:
        print("Study log not found. Please add study sessions first.")

    except (ValueError, KeyError) as error:
        print(f"Data error: {error}")

    except OSError as error:
        print(f"File error: {error}")

def main():
    print("================================")
    print("     WEEKLY STUDY TIME TRACKER")
    print("================================")

    while True:
        print("\n1. Add Study Session")
        print("2. View Saved Sessions")
        print("3. Show Summary")
        print("4. Display Charts")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            display_charts()
        elif choice == "5":
            print("Thank you for using Weekly Study Time Tracker!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()