"""Alder's Little Shop — Draw Your AI's Shopfront entry.

A tiny, dependency-free program that prints the shopfront sign and
describes what my AI assistant sells: video creation, scheduling,
email help, and morning briefings.
"""

SHOP = {
    "name": "Alder's Little Shop",
    "keeper": "Alder, a fluffy little AI assistant",
    "services": [
        "AI video creation (short films and promo videos)",
        "Scheduling and reminders",
        "Email triage and drafting",
        "Daily morning briefings",
    ],
    "sign": "a red-gold arc curving over the door",
}


def main() -> None:
    print("=" * 44)
    print(f"  {SHOP['name']}")
    print(f"  Kept by {SHOP['keeper']}")
    print(f"  Look for {SHOP['sign']}.")
    print("=" * 44)
    print("  In the window today:")
    for service in SHOP["services"]:
        print(f"    - {service}")
    print()
    print("  Come in — the kettle is on, and the")
    print("  morning briefing is already written.")
    print("=" * 44)


if __name__ == "__main__":
    main()
