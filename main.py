import json
import argparse


def add_expense(budget, expenses):
    description = input("Введите описание своей траты: ")
    amount = float(input("Введите кол-во потраченых денег: "))
    if budget-amount>=0:
        expenses.append({
            "description" : description,
            "amount" : amount
        })
        print(f"Добавлена трата {description}  с суммой {amount}")
        return budget-amount
    else:
        print("Трата не может быть добавленна, так как недостаточно финансов")
        return budget


def show_budget_details(first_budget,budget,expenses,new_budget):
    print(f"Изначальное колличество денег {first_budget}")
    print("Траты: ")
    for expense in expenses:
        print(f"{expense['description']} : {expense['amount']}")
    print(f"Текущий бюджет {budget}")
    print(f"всего потрачено: {get_total_expenses(expenses)}")
    print(f"добавленно к бюджету {new_budget}")


def get_total_expenses(expenses):
    all_expenses_summ = 0
    for expense in expenses:
        all_expenses_summ+=expense["amount"]
    return all_expenses_summ


def save_budget_details(initial_budget, expenses, first_budget,filepath):
    data = {
        "first_budget": first_budget,
        "initial_budget": initial_budget,
        "expenses": expenses,
    }
    with open(filepath, 'w') as file:
        json.dump(data, file)


def load_budget_data(filepath):
   try:
       with open(filepath, "r", encoding = "utf8") as file:
           data = json.load(file)
       return data["initial_budget"], data["expenses"], data["first_budget"]
   except (FileNotFoundError,json.JSONDecodeError):
       return 0, [], 0


def update_budget(budget):
    added_money = float(input("сколько денег вы получили? "))
    return added_money,budget+added_money


def main():
    parser = argparse.ArgumentParser(description="программа отслеживает финансы")
    parser.add_argument("--filepath",type=str,help="путь к файлу")
    args = parser.parse_args()
    print("Добро пожаловать, здесь мы можете отслеживать свои финансы")
    initial_budget, expenses, first_budget = load_budget_data(args.filepath)
    if initial_budget==0:
        initial_budget = float(input("Введите имеющееся кол-во денег: "))
        first_budget = initial_budget
    if not expenses:
        expenses = []
    budget = initial_budget
    new_budget = 0
    while True:
        choise = int(input("""Что бы вы хотели сделать?
        1.Добавить траты
        2.Показать кол-во оставшихся денег
        3.Обновить бюджет
        4.Выйти
        Ваш выбор: 1/2/3/4: """))
        if choise==1:
            budget = add_expense(budget, expenses)
        elif choise==2:
            show_budget_details(first_budget,budget,expenses,new_budget)
        elif choise==3:
            new_budget,budget = update_budget(budget)
        elif  choise==4:
            save_budget_details(initial_budget, expenses, first_budget,args.filepath)
            break
        else:
            print("выберите существующее действие")


if __name__=="__main__":
    main()

