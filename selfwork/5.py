def sort_strings(strings: list[str]) -> list[str]:
    """Сортирует список строк по длине, а при равенстве длин - по алфавиту"""
    return sorted(strings, key=lambda s: (len(s), s.lower()))


if __name__ == "__main__":
    words = [
        "algorithm",
        "framework",
        "database",
        "interface",
        "development",
        "automation",
        "integration",
        "architecture",
        "testing",
        "documentation",
        "optimization",
        "community",
        "security",
        "deployment",
        "innovation",
    ]
    print("Исходный список:", words)
    print("Отсортированный список:", sort_strings(words))
