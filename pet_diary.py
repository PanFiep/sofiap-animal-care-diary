"""Дневник ухода за домашними питомцами."""

diary_records = []


def add_care_event(pet_name, event_type, notes):
    """Добавить запись об уходе за питомцем."""
    record = {
        "pet": pet_name,
        "event": event_type,
        "notes": notes,
    }
    diary_records.append(record)
    return record


if __name__ == "__main__":
    add_care_event("Мурка", "Кормление", "Утреннее кормление")
    add_care_event("Боня", "Прогулка", "Вечерняя прогулка")

    for record in diary_records:
        print(record)