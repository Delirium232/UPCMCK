# Переменная с ссылкой на GitHub
gitHub = "https://github.com/Delirium232/UPCMCK.git"

# Список для хранения истории
history = []

# Функция для вычислений
def calculate(a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            return "error"
        return a / b

# Главный цикл
while True:
    try:
        # Ввод данных
        num1 = float(input("Введите первое число: "))
        
        # Выбор операции
        print("Выберите операцию (+, -, *, /): ")
        oper = input()
        while oper not in ["+", "-", "*", "/"]:
            print("Неверная операция! Выберите (+, -, *, /): ")
            oper = input()
        
        num2 = float(input("Введите второе число: "))
        
        # Вычисление
        result = calculate(num1, num2, oper)
        
        # Проверка деления на ноль
        if result == "error":
            print("Ошибка: Деление на ноль.")
            continue
        
        # Вывод результата
        print(f"Результат: {result}")
        
        # Сохраняем в историю
        history.append(f"{num1} {oper} {num2} = {result}")
        
    except ValueError:
        print("Ошибка: Введите числа!")
        continue
    
    # Спрашиваем о продолжении
    cont = input("Хотите продолжить? (да/нет): ").lower()
    if cont != "да":
        break

# Выводим историю
print("\nИстория вычислений:")
for h in history:
    print(h)

# Выводим ссылку на GitHub
print(f"\nGitHub репозиторий: {gitHub}")