a = int(input("Введите число\n"))
b = True
spicok = []
while b:
    if a == 1:
        print("Готово. Ваше число снизу")
        b = False
        print(*spicok)
        c = input("...")
        break
    else:
        b = a // 2
        a = b
        if a % 2 == 0:
            c = 0
            spicok.insert(0, c)
        else:
            c = 1
            spicok.insert(0, c)
        print(a, "-", c)

        continue
