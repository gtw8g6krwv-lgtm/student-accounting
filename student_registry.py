class StudentRegistry:
    def __init__(self):
        self.__students = []

    def add(self, name):
        self.__students.append(name)

    def check(self, name):
        return name in self.__students

    def count(self):
        return len(self.__students)

    def show_all(self):
        if self.__students:
            print("\nСписок всех студентов:")

            for i, student in enumerate(self.__students, 1):
                print(f"  {i}. {student}")
        else:
            print("Список студентов пуст!")