def log_event(event_type, *messages, **options):
    """Создать строки журнала. Неизвестный ключ даёт ValueError, неверный тип — TypeError."""
    if options.keys() - {"level", "source"}:
        raise ValueError("Неизвестная настройка")
    level = options.get("level", "INFO")
    source = options.get("source", "SYSTEM")
    if not all(isinstance(s, str) for s in (event_type, level, source, *messages)):
        raise TypeError("Требуются строки")
    return [f"[{level}] ({source}) {event_type}: {s}" for s in messages]


def main():
    """Показать пустой журнал, настройки и повторения."""
    print(log_event("start", "Готово", source="Core"))
    print(log_event("test", "A", "A", level="DEBUG"))
    assert log_event("start") == []
    assert log_event("id", "1") == ["[INFO] (SYSTEM) id: 1"]


if __name__ == "__main__":
    raise SystemExit(main())
