fur=input("Собака короткошерстной породы?")
if fur=="да":
    height=input("Рост собаки менее 50 см?")
    if height=="да":
        tail=input("У собаки короткий хвост?")
        if tail=="да":
            print("английский бульдог")
        else:
             ears=input("У собаки длинные уши?")
             if ears=="да":
                 print("гончая")

             else:
                 body=input("У собаки короткое тело?")
                 if body=="да":
                     print("мопс")
                 else:
                     print("чихуахуа")
    else:
        weight=input("Собака весит более 50 кг?")
        if weight=="да":
            print("да"
                  "датский дог")
        else:
            print("фоксхаунд")
else:
    height = input("Рост собаки менее 50 см?")
    if height == "да":
        character=input("У собаки доброжелательный характер?")
        if character=="да":
            print("кокер-спаниэль")
        else:
            print("ирландский сеттер")
    else:
        height1=input("У собаки рост менее 70 см?")
        if height1=="да":
            ears = input("У собаки длинные уши?")
            if ears == "да":
                print("большой вандейский грифон")
            else:
                print("колли")
        else:
            colour=input("Окрас рыжий с белыми отметинами?")
            if colour=="да":
                print("сенбернар")
            else:
                colour1=input("Белоснежный окрас?")
                if colour1=="да":
                    print("ирландский волкодав")
                else:
                    print("ньюфаундленд")
