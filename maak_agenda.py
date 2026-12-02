from pathlib import Path
import urllib.request
import json

URL = "https://gegevensmagazijn.tweedekamer.nl/OData/v5/Activiteit?$top=5"

print("Test ophalen Tweede Kamer data...")

with urllib.request.urlopen(URL) as response:
    data = json.loads(response.read())

print("Aantal gevonden:", len(data["value"]))

for item in data["value"]:
    print(item.get("Onderwerp"))
    print(item.get("Soort"))
    print("---")

Path("test_resultaat.txt").write_text(
    json.dumps(data, indent=2, ensure_ascii=False),
    encoding="utf-8"
)

print("Klaar")
