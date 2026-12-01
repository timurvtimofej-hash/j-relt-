print("Vali programm:")
print("1 - Suurim arv")
print("2 - Valuutavahetus")
print("3 - Jõusaali kuutasu")

valik = input("Sisesta valik (1-3) => ")

if valik == "1":

    print("Suurim arv")  # ИСПРАВЛЕНО: закрыты кавычки

    try:
        a = float(input("Sisesta 1. arv => "))  # ИСПРАВЛЕНО: добавлен float
        b = float(input("Sisesta 2. arv => "))  # ИСПРАВЛЕНО: закрыта скобка
        c = float(input("Sisesta 3. arv => "))  # ИСПРАВЛЕНО: закрыта скобка

        if a >= b and a >= c:  # ИСПРАВЛЕНО: or заменено на and, добавлено :
            print("Suurim on", a)

        elif b >= a and b >= c:
            print("Suurim on", b)

        else:  # ИСПРАВЛЕНО: добавлено :
            print("Suurim on", c)  # ИСПРАВЛЕНО: добавлен отступ

        print("Vähim on", min(a, b, c))  # ДОБАВЛЕНО: поиск наименьшего числа

    except ValueError:  # ДОБАВЛЕНО: защита от неправильного ввода
        print("Vigane sisend! Sisesta arvud.")

elif valik == "2":

    print()
    print("Valuutavahetus")

    try:
        summa = float(input("Sisesta summa eurodes => "))

        if summa <= 0:  # ДОБАВЛЕНО: сумма должна быть больше нуля
            print("Summa peab olema suurem kui 0")

        else:
            valuuta = input("Sisesta valuuta (USD/GBP) => ")

            if valuuta.lower() == "usd":  # ИСПРАВЛЕНО: and заменено на правильную проверку
                print("Saad", round(summa * 1.08, 2), "USD")  # ИСПРАВЛЕНО: + заменено на *

            elif valuuta.upper() == "GBP":  # ИСПРАВЛЕНО: = заменено на ==
                print("Saad", round(summa * 0.85, 2), "GBP")

            else:
                print("Tundmatu valuuta")

    except ValueError:  # ДОБАВЛЕНО: защита от текста вместо числа
        print("Vigane sisend! Sisesta arv.")

elif valik == "3":

    print()
    print("Jõusaali kuutasu")

    try:
        vanus = int(input("Sisesta vanus => "))
        tudeng = input("Kas oled tudeng (jah/ei)? => ")

        if vanus < 16:  # ИСПРАВЛЕНО: =< заменено на <
            print("Alla 16-aastased jõusaali ei pääse")

        elif vanus >= 65:  # ИСПРАВЛЕНО: условие 65+ проверяется раньше
            print("Kuutasu: 20 €")

        elif tudeng.lower() == "jah":  # ИСПРАВЛЕНО: else if заменено на elif
            print("Kuutasu: 25 €")

        else:  # ИСПРАВЛЕНО: исправлено условие else
            print("Kuutasu: 40 €")  # ИСПРАВЛЕНО: добавлена закрывающая скобка

    except ValueError:  # ДОБАВЛЕНО: защита от неправильного возраста
        print("Vigane sisend! Sisesta vanus arvuna.")

else:
    print("Vigane valik")  # ДОБАВЛЕНО: проверка неправильного выбора
