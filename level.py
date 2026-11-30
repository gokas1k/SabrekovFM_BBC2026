class level:
    def __init__(self):
        self.result = None
    
    def menu(self):
        while True:
            print("Выберите уровень:")
            print("1")
            print("2")
            print("3")
            print("4")
            print("5")
            choice = input("Введите номер: ")
            if choice == '1':
                self.lvl_1()
            elif choice == '2':
                self.lvl_2()
            elif choice == '3':
                self.lvl_3()
            elif choice == '4':
                self.lvl4()
            elif choice == '5':
                self.lvl5()
            
                
                
    def lvl_1(self):
        text_1 = "пРиВет_МИР"
        print("Вы выбрали первый уровень, в нём есть такие методы: ")
        print("Метод s.upper() - работает с регистром строк, возвращает исходную строку в верхнем регистре, исходная строка не изменяется.")
        print("Метод s.lower() - работает с регистром строк, возвращает исходную строку в нижнем регистре, исходная строка не изменяется.")
        print("Метод s.cupitalize() - переводит первый символ строки в верхний регистр, а все остальные - в нижний.")
        print("Пример: ")
        print(f"Было введено: {text_1}")
        print("Выведет:")
        print(f"s.upper() - {text_1.upper()}")
        print(f"s.lower() - {text_1.lower()}")
        print(f"s.capitalize() - {text_1.capitalize()}")
        while True:
            choice = input("Выберите метод, который хотите использовать: 1 - s.upper(), 2 - s.lower(), 3 - s.cupitalize() или q для выхода: ")
            if choice == '1':
                words = input("Введите слово: ")
                print(words.upper())
            elif choice == '2':
                words = input("Введите слово: ")
                print(words.lower())
            elif choice == '3':
                words = input("Введите слово: ")
                print(words.capitalize())
            elif choice == 'q':
                break
    def lvl_2(self):
        text_2 = "Ботать_это_круто.Очень_круто"
        print("Вы выбрали второй уровень, в нём есть такие методы: ")
        print("Метод s.find() - возвращает индекс первого вхождения подстроки в строку, если подстрока не найдена, возвращает -1.")
        print("Метод s.replace() - возвращает копию строки, в которой все вхождения подстроки заменены на другую подстроку.")
        print("Метод s.count() - возвращает количество вхождений подстроки в строку.")
        print("Метод s.index() - возвращает индекс первого вхождения подстроки в строку, если подстрока не найдена, вызывает исключение ValueError.")
        print("Пример: ")
        print(f"Было введено: {text_2}")
        print("Выведет:")
        print(f"s.find() - {text_2.find('круто')}")
        print(f"s.replace() - {text_2.replace('круто', 'нужно')}")
        print(f"s.count() - {text_2.count('круто')}")
        print(f"s.index() - {text_2.index('круто')}")
        while True:
            choice = input("Выберите метод: 1 - s.find(), 2 - s.replace(), 3 - s.count(), 4 - s.index() или q для выхода: ")
            if choice == '1':
                words = input("Введите строчку: ")
                slovo_0 = input("Введите слово, индекс которого хотите узнать: ")
                print(words.find(slovo_0))
            elif choice == '2':
                words = input("Введите строчку: ")
                slovo_1 = input("Введите слово, которое хотите заменить: ")
                slovo_2 = input("Введите слово, на которое хотите заменить: ")
                print(words.replace(slovo_1, slovo_2))
            elif choice == '3':
                words = input("Введите строчку: ")
                char = input("Введите символ, количество которого хотите узнать: ")
                print(words.count(char))
            elif choice == '4':
                words = input("Введите строчку: ")
                slovo_3 = input("Введите слово, индекс которого хотите узнать: ")
                if slovo_3 not in words:
                    print("Слово не найдено")
                else:
                    print(words.index(slovo_3))
            elif choice == 'q':
                break
            
    def lvl_3(self):
        print("Вы выбрали третий уровень, в нём есть такие методы: ")
        print("Метод s.split() - разбивает строку на список подстрок по указанному разделителю, если разделитель не указан, используется пробел.")
        print("Метод ''.join(s) - объединяет элементы итерируемого объекта в одну строку, используя выбранный разделитель.")
        print("Пример: ")
        text_4 = "1,2,3,4"
        print(f"Было введено: {text_4}")
        print("Выведет:")
        print(f"s.split() - {text_4.split(',')}, если разделитель это запятая")
        print(f"s.join() - {','.join(text_4)}, если разделитель это запятая")
        while True:
            choice = input("Выберите метод: 1 - s.split(), 2 - ''.join(s) или q для выхода: ")
            if choice == '1':
                words = input("Введите строчку: ")
                razdelitel = input("Введите разделитель: ")
                print(words.split(razdelitel))
            elif choice == '2':
                words = input("Введите строчку: ")
                razdelitel = input("Введите разделитель: ")
                print(razdelitel.join(words))
            elif choice == 'q':
                break
            
    def lvl4(self):
        print("Вы выбрали четвёртый уровень, в нём есть такие методы: ")
        print("Метод s.digit() - возвращает True, если все символы строки являются цифрами, иначе возвращает False.")
        print("Метод s.isalpha() - возвращает True, если все символы строки являются буквами, иначе возвращает False.")
        print("Метод s.strip() - возвращает копию строки с удалёнными выбранными символами с начала и конца строки, если символы не указаны, удаляются пробелы и невидимые символы.")
        print("Метод s.format() - возвращает строку, которая отформатирована с использованием указанных аргументов.")
        print("Метод f-строки - позволяют вставлять значения переменных и выражений в строку, используя фигурные скобки {}.")
        print("Метод r-строки - позволяют создавать строки, в которых обратные слэши интерпретируются буквально, а не как специальные символы.")
        text_4a = "1234*&%^$"
        text_4b = "___abc1234__"
        print("Пример: ")
        print(f"Было введено: {text_4a}")
        print(f"Было введено: {text_4b}")
        print(f"s.isdigit() для первого - {text_4a.isdigit()}")
        print(f"s.isalpha() для второго - {text_4b.isalpha()}")
        print(f"s.strip() для второго - {text_4b.strip('_')}")
        print(f"s.format() для первого - {text_4a.format()}")
        print(f"f-строка для первого - {{text_4a}}")
        print(f"r-строка для первого - {{r{text_4a}}}")
        while True:
            choice = input("Выберите метод: 1 - s.isdigit(), 2 - s.isalpha(), 3 - s.strip(), 4 - s.format(), 5 - f-строки, 6 - r-строки или q для выхода: ")
            if choice == '1':
                words = input("Введите строчку: ")
                print(words.isdigit())
            elif choice == '2':
                words = input("Введите строчку: ")
                print(words.isalpha())
            elif choice == '3':
                words = input("Введите строчку: ")
                char = input("Введите символ, который хотите удалить с начала и конца строки: ")
                print(words.strip(char))
            elif choice == '4':
                words = input("Введите строчку: ")
                print(words.format())
            elif choice == '5':
                words = input("Введите строчку: ")
                print(f"{words}")
            elif choice == '6':
                words = input("Введите строчку: ")
                print(rf"{words}")
            elif choice == 'q':
                break
            
            
    def lvl5(self):
        print("Вы выбрали пятый уровень")
        text_5 = "____pYtHon;is;AWESome____"
        print(f"Было введено: {text_5}")
        print("Применим методы: ")
        print("Метод s.strip('_') - удаляет выбранные символы с начала и конца строки")
        print(text_5.strip('_'))
        print("Метод s.replace(';', ' ') - заменяет выбранные символы на другие")
        print(text_5.replace(';', ' ').strip('_'))
        print("Метод s.capitalize() - переводит первый символ строки в верхний регистр, а все остальные - в нижний.")
        print(text_5.capitalize().strip('_').replace(';', ' '))
        print(f"Получили результат: {text_5.strip('_').replace(';', ' ').capitalize()}")

lvl = level()
lvl.menu()