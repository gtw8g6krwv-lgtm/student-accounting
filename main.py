from student_registry import StudentRegistry


def main():
    registry = StudentRegistry()

    add_student = "Добавить студента"
    check_student = "Проверить наличие студента"
    show_students_count = "Показать общее количество студентов"
    show_full_name_students = "Показать всех студентов"
    registry_exit = "Выйти"
    first_menu_pont = "1"
    second_menu_pont = "2"
    third_menu_pont = "3"
    fourth_menu_pont = "4"
    fifth_menu_pont = "5"

    user_choice = None

    while user_choice != fifth_menu_pont:
        print("\nРЕЕСТР СТУДЕНТОВ")
        print(f"{first_menu_pont}. {add_student}")
        print(f"{second_menu_pont}. {check_student}")
        print(f"{third_menu_pont}. {show_students_count}")
        print(f"{fourth_menu_pont}. {show_full_name_students}")
        print(f"{fifth_menu_pont}. {registry_exit}")

        user_choice = input(f"Выберите действие ({first_menu_pont}-{fifth_menu_pont}): ")

        if user_choice == first_menu_pont:
            student_name = input("Введите ФИО студента: ").strip().lower()

            if student_name:
                registry.add(student_name)
                print(f"Студент '{student_name}' добавлен!")
            else:
                print("Имя не может быть пустым!")

        elif user_choice == second_menu_pont:
            student_name = input("Введите имя студента для проверки: ").strip().lower()

            if registry.check(student_name):
                print(f"Студент '{student_name}' найден в списке!")
            else:
                print(f"Студент '{student_name}' не найден!")

        elif user_choice == third_menu_pont:
            student_count = registry.count()
            print(f"Общее количество студентов: {student_count}")

        elif user_choice == fourth_menu_pont:
            registry.show_all()

        elif user_choice == fifth_menu_pont:
            print("До свидания!")

        else:
            print("Неверный выбор! Попробуйте снова.")


if __name__ == "__main__":
    main()