
import random
import json

from datetime import datetime, timedelta, date
from zoneinfo import ZoneInfo
from pathlib import Path

from fit_tool import FitFileBuilder
from fit_tool.profile.messages.file_id_message import FileIdMessage
from fit_tool.profile.messages.session_message import SessionMessage
from fit_tool.profile.messages.activity_message import ActivityMessage
from fit_tool.profile.messages.lap_message import LapMessage
from fit_tool.profile.profile_type import (
    FileType, Manufacturer, Sport, SubSport
)


# ==========================================
# GENERAL SETTINGS
# ==========================================

TIMEZONE = ZoneInfo("Europe/Tallinn")

BASE_FOLDER = Path(__file__).parent
OUTPUT_FOLDER = BASE_FOLDER / "workouts"
CONFIG_FILE = BASE_FOLDER / "config.json"

OUTPUT_FOLDER.mkdir(exist_ok=True)


# ==========================================
# SPORT TYPES
# ==========================================

SPORTS = {
    "basketball": Sport.BASKETBALL,
    "volleyball": Sport.VOLLEYBALL,
    "gym": Sport.TRAINING,
    "running": Sport.RUNNING
}

SPORT_OPTIONS = {
    "1": "basketball",
    "2": "volleyball",
    "3": "gym",
    "4": "running"
}

DAYS = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]


# ==========================================
# DEFAULT CONFIGURATION
# ==========================================

DEFAULT_CONFIG = {

    "basketball": {
        "time": "19:30",
        "min_duration": 90,
        "max_duration": 110,
        "time_variation": 0
    },

    "volleyball": {
        "time": "19:30",
        "min_duration": 90,
        "max_duration": 95,
        "time_variation": 0
    },

    # Empty weekly schedule
    "schedule": {},

    # Default date range
    "history_start": date.today().isoformat(),
    "history_end": date.today().isoformat(),

    # No excluded periods by default
    "excluded_dates": []
}


# ==========================================
# LOAD AND SAVE CONFIGURATION
# ==========================================

def load_config():

    settings = json.loads(
        json.dumps(DEFAULT_CONFIG)
    )

    if CONFIG_FILE.exists():

        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as file:

                saved = json.load(file)

                if isinstance(saved, dict):
                    settings.update(saved)

        except (json.JSONDecodeError, OSError):
            print("Invalid config. Using defaults.")

    return settings


config = load_config()


def save_config():

    with open(CONFIG_FILE, "w", encoding="utf-8") as file:

        json.dump(config, file, indent=4)


# ==========================================
# GENERAL HELPERS
# ==========================================

def pause():

    input("\nPress ENTER to continue...")


def header(title):

    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def format_duration(seconds):

    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    seconds = seconds % 60

    return f"{hours:02}:{minutes:02}:{seconds:02}"


def read_date(prompt):

    while True:

        entered = input(prompt).strip()

        if entered == "0":
            return None

        for fmt in ("%d.%m.%Y", "%Y-%m-%d"):

            try:
                return datetime.strptime(
                    entered, fmt
                ).date()

            except ValueError:
                pass

        print("Invalid date. Use DD.MM.YYYY.")


# ==========================================
# SELECT SPORT
# ==========================================

def select_sport():

    header("SELECT SPORT")

    print("1. Basketball")
    print("2. Volleyball")
    print("3. Gym")
    print("4. Running")
    print("0. Cancel")

    choice = input("Select sport: ").strip()

    return SPORT_OPTIONS.get(choice)


# ==========================================
# CONFIGURE SPORT
# ==========================================

def configure_sport(sport_name):

    header(f"{sport_name.upper()} SETTINGS")

    old = config.get(sport_name, {})

    while True:

        default = old.get("time", "18:00")

        start_time = input(
            f"Typical start time [{default}]: "
        ).strip() or default

        try:
            datetime.strptime(start_time, "%H:%M")
            break

        except ValueError:
            print("Use HH:MM format.")

    while True:

        try:
            minimum = int(
                input("Minimum duration (min): ")
            )

            maximum = int(
                input("Maximum duration (min): ")
            )

            variation = int(
                input("Start time uncertainty (+/- min): ")
            )

            if 0 < minimum <= maximum and variation >= 0:
                break

        except ValueError:
            pass

        print("Invalid values.")

    config[sport_name] = {
        "time": start_time,
        "min_duration": minimum,
        "max_duration": maximum,
        "time_variation": variation
    }

    save_config()

    print("Settings saved.")


# ==========================================
# EDIT WEEKLY SCHEDULE
# ==========================================

def edit_schedule():

    while True:

        header("WEEKLY SCHEDULE")

        schedule = config["schedule"]

        for index, day in enumerate(DAYS):

            sport = schedule.get(
                str(index), "rest"
            )

            print(
                f"{index + 1}. "
                f"{day:<12} "
                f"{sport.capitalize()}"
            )

        print("0. Back")

        choice = input("\nSelect day: ").strip()

        if choice == "0":
            return

        if choice not in [
            "1", "2", "3", "4", "5", "6", "7"
        ]:
            print("Invalid day.")
            continue

        index = int(choice) - 1
        key = str(index)

        header(DAYS[index].upper())

        print("1. Basketball")
        print("2. Volleyball")
        print("3. Gym")
        print("4. Running")
        print("5. Rest day")
        print("0. Cancel")

        sport_choice = input(
            "\nSelect sport: "
        ).strip()

        if sport_choice == "5":

            schedule.pop(key, None)

        elif sport_choice in SPORT_OPTIONS:

            sport_name = SPORT_OPTIONS[sport_choice]

            if sport_name not in config:
                configure_sport(sport_name)

            # Replaces the previous workout
            schedule[key] = sport_name

        else:
            continue

        save_config()

        print(f"{DAYS[index]} updated.")


# ==========================================
# SHOW SETTINGS
# ==========================================

def show_settings():

    header("CURRENT SPORT SETTINGS")

    print(
        f"{'Sport':<15}"
        f"{'Start':<10}"
        f"{'Duration':<18}"
        f"{'Variation'}"
    )

    print("-" * 60)

    for name in SPORTS:

        if name not in config:

            print(
                f"{name.capitalize():<15}"
                "Not configured"
            )

            continue

        s = config[name]

        duration = (
            f"{s['min_duration']}-"
            f"{s['max_duration']} min"
        )

        variation = (
            f"+/- {s['time_variation']} min"
        )

        print(
            f"{name.capitalize():<15}"
            f"{s['time']:<10}"
            f"{duration:<18}"
            f"{variation}"
        )

    header("WEEKLY SCHEDULE")

    for index, day in enumerate(DAYS):

        sport = config["schedule"].get(
            str(index), "rest"
        )

        print(
            f"{day:<15} {sport.capitalize()}"
        )

    header("HISTORICAL SETTINGS")

    print(f"Start date: {config['history_start']}")
    print(f"End date:   {config['history_end']}")

    print("\nExcluded periods:")

    for period in config["excluded_dates"]:

        print(
            f"{period['start']} - "
            f"{period['end']}"
        )

    print(f"\nOutput folder: {OUTPUT_FOLDER}")
    print(f"Config file:   {CONFIG_FILE}")

    pause()


# ==========================================
# CHANGE HISTORICAL DATE RANGE
# ==========================================

def change_history_range():

    header("CHANGE HISTORICAL DATE RANGE")

    print(f"Current start: {config['history_start']}")
    print(f"Current end:   {config['history_end']}")

    start = read_date(
        "\nNew start date (0 = cancel): "
    )

    if start is None:
        return

    end = read_date(
        "New end date (0 = cancel): "
    )

    if end is None:
        return

    if end < start:
        print("End date cannot be before start date.")
        pause()
        return

    if end > datetime.now(TIMEZONE).date():
        print("End date cannot be in the future.")
        pause()
        return

    config["history_start"] = start.isoformat()
    config["history_end"] = end.isoformat()

    save_config()

    print("Date range saved.")


# ==========================================
# MANAGE EXCLUDED DATES
# ==========================================

def manage_excluded_dates():

    while True:

        header("EXCLUDED DATE PERIODS")

        periods = config["excluded_dates"]

        if not periods:
            print("No excluded periods.")

        for index, period in enumerate(periods):

            print(
                f"{index + 1}. "
                f"{period['start']} - "
                f"{period['end']}"
            )

        print("\n1. Add excluded period")
        print("2. Remove excluded period")
        print("0. Back")

        choice = input("Select option: ").strip()

        if choice == "0":
            return

        elif choice == "1":

            start = read_date(
                "Start date (0 = cancel): "
            )

            if start is None:
                continue

            end = read_date(
                "End date (0 = cancel): "
            )

            if end is None:
                continue

            if end < start:
                print("Invalid date range.")
                continue

            periods.append({
                "start": start.isoformat(),
                "end": end.isoformat()
            })

            save_config()

            print("Excluded period added.")

        elif choice == "2":

            try:

                index = int(
                    input("Period number: ")
                ) - 1

                if 0 <= index < len(periods):

                    periods.pop(index)
                    save_config()

                    print("Period removed.")

                else:
                    print("Invalid number.")

            except ValueError:
                print("Invalid number.")


def is_excluded(day):

    for period in config["excluded_dates"]:

        start = date.fromisoformat(period["start"])
        end = date.fromisoformat(period["end"])

        if start <= day <= end:
            return True

    return False


# ==========================================
# SELECT WORKOUT DATE
# ==========================================

def select_date():

    today = datetime.now(TIMEZONE).date()

    header("SELECT WORKOUT DATE")

    print(f"1. Today ({today})")
    print(f"2. Yesterday ({today - timedelta(days=1)})")
    print("3. Custom date")
    print("0. Cancel")

    choice = input("Select date: ").strip()

    if choice == "1":
        return today

    elif choice == "2":
        return today - timedelta(days=1)

    elif choice == "3":

        day = read_date(
            "Enter date (DD.MM.YYYY): "
        )

        if day is None:
            return None

        if day > today:
            print("Cannot log future workouts.")
            return None

        return day

    return None


# ==========================================
# GET ESTIMATED WORKOUT DATA
# ==========================================

def get_workout_data(day, sport_name):

    if sport_name not in config:
        configure_sport(sport_name)

    settings = config[sport_name]

    hour, minute = map(
        int, settings["time"].split(":")
    )

    start = datetime(
        day.year,
        day.month,
        day.day,
        hour,
        minute,
        tzinfo=TIMEZONE
    )

    variation = settings["time_variation"]

    # Estimated start time

    start += timedelta(
        minutes=random.randint(
            -variation, variation
        )
    )

    # Estimated duration, rounded to minutes

    duration = random.randint(
        settings["min_duration"],
        settings["max_duration"]
    ) * 60

    return start, duration


# ==========================================
# CHECK FOR EXISTING WORKOUT
# ==========================================

def workout_exists(day):

    files = list(
        OUTPUT_FOLDER.glob(f"{day}_*.fit")
    )

    return bool(files)


# ==========================================
# GENERATE FIT FILE
# ==========================================

def generate_fit(day, sport_name):

    if workout_exists(day):

        print(f"SKIPPED: {day} | File already exists")
        return False

    start, duration = get_workout_data(
        day, sport_name
    )

    end = start + timedelta(seconds=duration)

    if end > datetime.now(TIMEZONE):

        print(f"SKIPPED: {day} | Workout not finished")
        return False

    start_ms = int(start.timestamp() * 1000)
    end_ms = int(end.timestamp() * 1000)

    builder = FitFileBuilder(auto_define=True)

    # File identification

    file_id = FileIdMessage()

    file_id.type = FileType.ACTIVITY
    file_id.manufacturer = Manufacturer.DEVELOPMENT
    file_id.product = 0
    file_id.time_created = start_ms

    builder.add(file_id)

    # Lap information

    lap = LapMessage()

    lap.start_time = start_ms
    lap.timestamp = end_ms
    lap.total_elapsed_time = duration
    lap.total_timer_time = duration

    builder.add(lap)

    # Session information

    session = SessionMessage()

    session.start_time = start_ms
    session.timestamp = end_ms
    session.sport = SPORTS[sport_name]

    if sport_name == "gym":

        session.sub_sport = (
            SubSport.STRENGTH_TRAINING
        )

    session.total_elapsed_time = duration
    session.total_timer_time = duration
    session.num_laps = 1

    builder.add(session)

    # Activity information

    activity = ActivityMessage()

    activity.timestamp = end_ms
    activity.total_timer_time = duration
    activity.num_sessions = 1

    builder.add(activity)

    # Save FIT file

    filename = OUTPUT_FOLDER / (
        f"{day}_{sport_name}_estimated.fit"
    )

    builder.build().to_file(str(filename))

    print(
        f"CREATED: {day} | "
        f"{sport_name.upper():<12} | "
        f"{start.strftime('%H:%M')} | "
        f"{format_duration(duration)} "
        f"(estimated)"
    )

    return True


# ==========================================
# GENERATE HISTORICAL WORKOUTS
# ==========================================

def generate_history():

    header("GENERATE HISTORICAL WORKOUTS")

    start = date.fromisoformat(
        config["history_start"]
    )

    end = date.fromisoformat(
        config["history_end"]
    )

    schedule = config["schedule"]

    print(f"Start date: {start}")
    print(f"End date:   {end}")

    print("\nWeekly schedule:")

    for index, day in enumerate(DAYS):

        sport = schedule.get(str(index), "rest")

        print(
            f"{day:<15} {sport.capitalize()}"
        )

    print("\nDurations are estimated.")

    confirm = input(
        "\nConfirm scheduled workouts occurred (y/n): "
    ).strip().lower()

    if confirm != "y":
        return

    current = start

    generated = 0
    skipped = 0

    while current <= end:

        weekday = str(current.weekday())

        if is_excluded(current):

            current += timedelta(days=1)
            continue

        if weekday not in schedule:

            current += timedelta(days=1)
            continue

        sport_name = schedule[weekday]

        if generate_fit(current, sport_name):
            generated += 1
        else:
            skipped += 1

        current += timedelta(days=1)

    header("GENERATION COMPLETE")

    print(f"Generated files: {generated}")
    print(f"Skipped files:   {skipped}")
    print(f"Output folder:   {OUTPUT_FOLDER}")

    pause()


# ==========================================
# ADD INDIVIDUAL WORKOUT
# ==========================================

def add_workout():

    sport_name = select_sport()

    if sport_name is None:
        return

    day = select_date()

    if day is None:
        return

    header("WORKOUT SUMMARY")

    print(f"Sport: {sport_name.capitalize()}")
    print(f"Date:  {day}")

    if workout_exists(day):

        print("A workout file already exists for this day.")
        pause()
        return

    confirm = input(
        "Did this workout take place? (y/n): "
    ).strip().lower()

    if confirm != "y":
        return

    generate_fit(day, sport_name)

    pause()


# ==========================================
# CHANGE SPORT SETTINGS
# ==========================================

def change_settings():

    sport_name = select_sport()

    if sport_name is not None:

        configure_sport(sport_name)

        pause()


# ==========================================
# MAIN MENU
# ==========================================

def main():     

    save_config()

    while True:

        header("MAPMYRUN WORKOUT GENERATOR")

        print("1. Generate workouts")
        print("2. Change sport settings")
        print("3. Show current settings")
        print("4. Edit weekly schedule")
        print("5. Change date range")
        print("6. Manage excluded dates")
        print("0. Exit")

        print("=" * 60)

        choice = input("Select option: ").strip()

        if choice == "1":
            generate_history()

        elif choice == "2":
            change_settings()

        elif choice == "3":
            show_settings()

        elif choice == "4":
            edit_schedule()

        elif choice == "5":
            change_history_range()

        elif choice == "6":
            manage_excluded_dates()

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
