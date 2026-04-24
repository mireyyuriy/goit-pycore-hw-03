from datetime import datetime, timedelta


def get_upcoming_birthdays(users):
    #Визначаємо сьогоднішню дату
    today = datetime.today().date()
    upcoming_bd = []

    for user in users:
        #Переводимо день народження в формат дейттайм дату
        birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        #Визначаємо дату поздоровлення (замінюємо рік народження на сьогодняшній) 
        congratulation_date = birthday.replace(year=today.year)

        #Переносимо дату поздоровлення з вихідного на понеділок
        if congratulation_date.weekday() == 5:      # субота
            congratulation_date += timedelta(days=2)
        elif congratulation_date.weekday() == 6:    # неділя
            congratulation_date += timedelta(days=1)

        #Якщо дата привітання вже минула — беремо наступний рік
        if congratulation_date < today:
            congratulation_date = birthday.replace(year=today.year + 1)
            if congratulation_date.weekday() == 5:
                congratulation_date += timedelta(days=2)
            elif congratulation_date.weekday() == 6:
                congratulation_date += timedelta(days=1)
        #Визначаємо кількість днів між датою поздоровлення і сьогодні
        delta_days = (congratulation_date - today).days
        #Якщо це 7 днів із сьогодні включно то додаємо в список на повернення з функції
        if 0 <= delta_days <= 6:
            upcoming_bd.append({
                "name": user["name"],
                "congratulation_date": congratulation_date.strftime("%Y.%m.%d")
            })

    return upcoming_bd

users = [
    {"name": "John Doe", "birthday": "1985.04.24"},
    {"name": "Jane Smith", "birthday": "1990.04.25"}
]

upcoming_birthdays = get_upcoming_birthdays(users)
print("Список привітань на цьому тижні:", upcoming_birthdays)