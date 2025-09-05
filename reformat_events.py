import re
import unicodedata
import os

# Expanded month map (supports short + long forms)
month_map = {
    "JAN": "01", "JANUARY": "01",
    "FEB": "02", "FEBRUARY": "02",
    "MAR": "03", "MARCH": "03",
    "APR": "04", "APRIL": "04",
    "MAY": "05",
    "JUN": "06", "JUNE": "06",
    "JUL": "07", "JULY": "07",
    "AUG": "08", "AUGUST": "08",
    "SEP": "09", "SEPT": "09", "SEPTEMBER": "09",
    "OCT": "10", "OCTOBER": "10",
    "NOV": "11", "NOVEMBER": "11",
    "DEC": "12", "DECEMBER": "12"
}

def sanitize_filename(name: str) -> str:
    """
    Convert accented characters to ASCII equivalents,
    replace spaces with underscores,
    and remove all unsafe filename chars.
    Allowed: A-Z, a-z, 0-9, underscore, dash
    """
    name = unicodedata.normalize('NFKD', name)
    name = name.encode('ascii', 'ignore').decode('ascii')
    name = name.replace(" ", "_")
    name = re.sub(r'[^A-Za-z0-9_-]', "", name)
    return name

# Read input file
with open("events.txt") as f:
    lines = f.read().splitlines()

events = []

for i in range(0, len(lines), 4):
    month_raw = lines[i].strip().upper()
    day_raw = lines[i+1].strip()
    title_raw = lines[i+2].strip()

    # Map month
    if month_raw not in month_map:
        print(f"⚠️ Unknown month format: {month_raw}")
        continue
    month = month_map[month_raw]

    # Parse day
    day = int(day_raw)

    # Parse time (start time only)
    time_str = lines[i+3].split(",")[1].strip().split("–")[0]
    match = re.match(r"(\d{1,2})(?::(\d{2}))? (a|p)\.m\.", time_str)
    if match:
        hour = int(match.group(1))
        minute = int(match.group(2) or 0)
        ampm = match.group(3)
        if ampm == "p" and hour != 12:
            hour += 12
        if ampm == "a" and hour == 12:
            hour = 0
        time_fmt = f"{hour:02d}-{minute:02d}"
    else:
        time_fmt = "00-00"

    # Clean title
    title = sanitize_filename(title_raw)

    # Build event line in YYMMDD_HH-MM format
    event_line = f"22{month}{day:02d}_{time_fmt}_{title}"
    events.append(event_line)

# Write text file
with open("events_2022.txt", "w") as f:
    f.write("\n".join(events))

print("✅ events_2022.txt created.")

# Create folders
parent_folder = "2022_Events"
os.makedirs(parent_folder, exist_ok=True)

for event in events:
    folder_path = os.path.join(parent_folder, event)
    os.makedirs(folder_path, exist_ok=True)

print(f"✅ Folders created inside '{parent_folder}'")
