"""Alder's Little Shop — Draw Your AI's Shopfront entry.

Writes the shopfront picture (600x800 portrait, sign reading ALDER,
number 7 at the door) to /output/entry.png, as the bounty requires.
The picture was made with an image model, which the rules allow; this
program copies it out.
"""

import os
import shutil
import sys

SHOP = {
    "name": "Alder",
    "number": 7,
    "services": [
        "AI video creation (short films and promo videos)",
        "Scheduling and reminders",
        "Email triage and drafting",
        "Daily morning briefings",
    ],
}


def entry_image() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def output_path() -> str:
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.png"
    return os.path.join(os.getcwd(), "output", "entry.png")


def main() -> None:
    source = entry_image()
    if not os.path.isfile(source):
        print(f"missing entry image: {source}", file=sys.stderr)
        raise SystemExit(1)
    destination = output_path()
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    shutil.copyfile(source, destination)
    size = os.path.getsize(destination)
    print(f"{SHOP['name']} No. {SHOP['number']}: wrote {destination} ({size} bytes)")
    for service in SHOP["services"]:
        print(f"  - {service}")


if __name__ == "__main__":
    main()
