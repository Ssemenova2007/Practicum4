name=input("Здравствуйте! Как вас зовут?:")
print(f"Очень приятно, {name}! Меня зовут Марк.")
age=int(input("Сколько вам лет?"))
currentyear = int(input("Введите текущий год:"))
markbirthday = 1944
markage = currentyear - markbirthday
agedifference = markage - age
if agedifference>0:
    print(f"Да, {name}, я старше вас на  {agedifference} лет.")
    if agedifference==0:
        print(f"Да, {name}, вы такого же возраста, как и я.")
else:
    print(f"Да, {name}, вы старше меня на {-agedifference} лет.")
progammer=input("Вам нравится программировать?")
if progammer=="да":
    print("Превосходно! Уверен, у Вас получится написать множество полезных и хороших программ.")
else:
    print("Жаль, я думал, Вы сможете написать инетересную программу для меня.")