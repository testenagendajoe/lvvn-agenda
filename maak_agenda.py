from datetime import datetime
from pathlib import Path
import urllib.request
import json

OUTPUT = "lvvn.ics"

URL = "https://gegevensmagazijn.tweedekamer.nl/OData/v4/2.0/Activiteit?$format=json"

def esc(text):
    if not text:
        return ""
    return (
        str(text)
        .replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\n", "\\n")
    )

print("Tweede Kamer gegevens ophalen...")

with urllib.request.urlopen(URL) as response:
    data = json.loads(response.read())

events = []

for item in data.get("value", []):
    titel = item.get("Titel", "")
    soort = item.get("Soort", "")
    
    if "Commissiedebat" in str(soort) and "LVVN" in str(titel):
        events.append(item)

print("Gevonden:", len(events))

ics = [
    "BEGIN:VCALENDAR",
    "VERSION:2.0",
    "PRODID:-//LVVN Agenda//NL"
]

for i, event in enumerate(events):
    titel = event.get("Titel", "LVVN")
    
    ics.extend([
        "BEGIN:VEVENT",
        f"UID:lvvn-{i}@agenda",
        f"SUMMARY:{esc(titel)}",
        f"DTSTAMP:{datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')}",
        "END:VEVENT"
    ])

ics.append("END:VCALENDAR")

Path(OUTPUT).write_text(
    "\n".join(ics),
    encoding="utf-8"
)

print("Agenda gemaakt:", OUTPUT)
