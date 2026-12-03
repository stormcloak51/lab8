import pow_utils
import geometry


def show_menu() -> None:
    """Выводит текстовое меню программы"""
    print("\n--- Меню ---")
    print("1. Площадь круга")
    print("2. Площадь прямоугольника")
    print("3. Площадь треугольника")
    print("4. Возведение числа в степень (recursive)")
    print("5. Возведение числа в степень (iterative)")
    print("6. Сравнить производительность возведения в степень")
    print("0. Выход")


def main() -> None:
    while True:
        show_menu()
        choice = input("Выберите пункт меню: ").strip()
        try:
            if choice == "0":
                print("Выход из программы.")
                break
            elif choice == "1":
                r = float(input("Введите радиус: "))
                print(f"Площадь круга: {geometry.circle_area(r):.4f}")
            elif choice == "2":
                w = float(input("Введите ширину: "))
                h = float(input("Введите высоту: "))
                print(f"Площадь прямоугольника: {geometry.rectangle_area(w, h):.4f}")
            elif choice == "3":
                b = float(input("Введите основание: "))
                h = float(input("Введите высоту: "))
                print(f"Площадь треугольника: {geometry.triangle_area(b, h):.4f}")
            elif choice == "4":
                base = float(input("Введите основание: "))
                exp = int(input("Введите целую степень: "))
                print(f"Результат: {pow_utils.power_recursive(base, exp)}")
            elif choice == "5":
                base = float(input("Введите основание: "))
                exp = int(input("Введите целую степень: "))
                print(f"Результат: {pow_utils.power_iterative(base, exp)}")
            elif choice == "6":
                pow_utils.benchmark_power()
            else:
                print("Неизвестный пункт меню.")
        except ValueError as err:
            print(f"Ошибка ввода: {err}")


if __name__ == "__main__":
    main()
