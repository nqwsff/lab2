logins = ["ivan", "petro", "anna", "olena"]
passwords = ["1234", "qwerty", "1111", "2222"]

grades = [
    [10, 8, 7, 12, 5],
    [4, 3, 8, 6, 2],
    [9, 10, 12, 7, 11],
    [3, 5, 4, 8, 2],
]

login = input("Введіть логін: ").strip()
password = input("Введіть пароль: ").strip()

user_grades = []

for i in range(len(logins)):
    if login == logins[i] and password == passwords[i]:
        user_grades = grades[i]
        break

if user_grades:
    print("Вхід успішний!")
    print("Ваші оцінки:", user_grades)

    good = sum(1 for grade in user_grades if grade >= 5)
    bad = len(user_grades) - good

    print("Задовільних оцінок:", good)
    print("Незадовільних оцінок:", bad)
else:
    print("Неправильний логін або пароль!")
