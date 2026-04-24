from datetime import datetime

#Функція що розраховує кількість днів між заданою датою і поточною датою
def get_days_from_today(date):
    #Перевірка корректності формату 
    try:
        #Переведення із формату стрінг в дейттайм та відкиданням часу
        user_date = datetime.strptime(date, "%Y-%m-%d").date()
    except ValueError:
        #Якщо формат неправильний повертаємо Error
        return "Error"
    #Отримуємо сьогоднішню дату без часу
    today = datetime.today().date()
    #Вираховуємо різницю між датами
    delta = today - user_date
    #Повертаємо кількість днів
    return delta.days



#Вічний цикл
while True:
    #Отримуємо дату від користувача та переводимо її в стрінг
    input_date = str(input("Введіть дату у форматі РРРР-ММ-ДД, або exit для виходу >>> "))
    #Якщо введено exit виходимо з циклу
    if input_date == "exit":
        break
    else:
        #Отримуємо результат виконання функції
        result = get_days_from_today(input_date)
        #Якщо результат не Error то виводимо різницю між датами
        if result != "Error":
            print(f"Різниця між {input_date} та поточною датою = {result} днів")
        #Якщо результат Error виводимо попередження про невірний формат дати
        else:
            print(f"Невірний формат дати: '{input_date}'. Очікується формат 'РРРР-ММ-ДД'.")