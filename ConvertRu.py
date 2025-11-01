Number = int(input("Введите число: "))


def Conversion_from_decimal_to_binary_number_system():
    spicok = []
    povtor = True
    temp_number = Number

    while povtor:
        if temp_number == 0:
            spicok.insert(0, 0)
            povtor = False
        elif temp_number == 1:
            spicok.insert(0, 1)
            povtor = False
            print("Готово. Ваше число снизу")
            print(*spicok, sep="")
            c = input("...")
            break
        else:
            if temp_number % 2 == 0:
                c = 0
                spicok.insert(0, c)
            else:
                c = 1
                spicok.insert(0, c)
            temp_number //= 2
            print(temp_number, "-", c)

    binary_string = ""
    for number in spicok:
        binary_string = binary_string + str(number)
    return binary_string
