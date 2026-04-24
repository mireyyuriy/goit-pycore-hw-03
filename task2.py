import random
#Функція що генерує набір унікальних випадкових чисел для лотереї
def get_numbers_ticket(min, max, quantity):
    random_set = {}
    #Проводимо перевірки
    if min < 1 or max > 1000:
        return []
    if min > max:
        return []
    #Перевіряємо, що в проміжку між мін і макс достатньо чисел для або кількість більше нуля
    available_numbers = max - min + 1
    if quantity < 1 or quantity > available_numbers:
        return []
    # Генеруємо унікальниі випадкові числа між мін та макс (включно)
    random_set = random.sample(range(min, max + 1), quantity)
    # Повертаємо відсортований список
    return sorted(random_set)


lottery_numbers = get_numbers_ticket(1, 49, 6)
print("Ваші лотерейні числа:", lottery_numbers)