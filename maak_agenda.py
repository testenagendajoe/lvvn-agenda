from datetime import datetime, timedelta, timezone
from pathlib import Path
import urllib.request
import xml.etree.ElementTree as ET
import html

# Bestand dat Outlook straks kan lezen
OUTPUT = "lvvn.ics"

# Alleen toekomstige vergaderingen
vandaag = datetime.now(timezone.utc)

# Tweede Kamer Open Data feed (vergaderingen)
URL = "https://gegevensmagazijn.tweedekamer.nl/OData/v4/2.0/Activiteiten?$format=xml"

def escape_ics(text):
    if not text:
        return ""
    return (
        str(text)
        .replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\n", "\\n")
    )

def datum_ics(value):
    # eenvoudige omzetting naar ICS-formaat
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    return dt.strftime("%Y%m%dT%H%M%SZ")

print("Gegevens ophalen...")

with urllib.request.urlopen(URL) as response:
    data = response.read()

root = ET.fromstring(data)

events = []

# Deze versie maakt eerst de agenda-structuur.
# Daarna verfijnen we de filters op LVVN + Commissiedebat.
for item in root.iter():
    titel = None
    if item.tag.endswith("Title"):
        titel = item.text

    if titel:
        if "LVVN" in titel or "Landbouw" in titel:
            events.append(titel)

ics = [
    "BEGIN:VCALENDAR",
    "VERSION:2.0",
    "PRODID:-//LVVN agenda//ChatGPT//NL",
]

for i, titel in enumerate(events):
    ics.extend([
        "BEGIN:VEVENT",
        f"UID:lvvn-{i}@agenda",
        f"SUMMARY:{escape_ics('LVVN - ' + titel)}",
        f"DTSTAMP:{datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')}",
        "END:VEVENT",
    ])

ics.append("END:VCALENDAR")

Path(OUTPUT).write_text("\n".join(ics), encoding="utf-8")

print(f"Klaar: {OUTPUT}")
