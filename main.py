class Car:
    def __init__(
        self,
        model_name="",
        release_year=0,
        producer="",
        engine_volume=0.0,
        car_color="",
        price=0,
    ):
        self.model_name = model_name
        self.release_year = release_year
        self.producer = producer
        self.engine_volume = engine_volume
        self.car_color = car_color
        self.price = price

    def inputCar(self):
        self.model_name = input("Введіть назву моделі : ")
        self.release_year = int(input("Введіть рік випуску : "))
        self.producer = input("Введіть виробника : ")
        self.engine_volume = float(input("Введіть об'єм двигуна : "))
        self.car_color = input("Введіть колір : ")
        self.price = int(input("Введіть ціну : "))

    def printCar(self):
        print(f"Модель автомобіля : {self.model_name}")
        print(f"Рік випуску : {self.release_year}")
        print(f"Виробник : {self.producer}")
        print(f"Об'єм двигуна : {self.engine_volume} л")
        print(f"Колір : {self.car_color}")
        print(f"Ціна : {self.price} $")

    def applyDiscount(self, percent):
        if 0 <= percent <= 100:
            self.price = int(self.price * (1 - percent / 100))


class Book:
    def __init__(
        self,
        book_name="",
        release_year=0,
        producer="",
        genre="",
        author="",
        price=0,
    ):
        self.book_name = book_name
        self.release_year = release_year
        self.producer = producer
        self.genre = genre
        self.author = author
        self.price = price

    def inputBook(self):
        self.book_name = input("Введіть назву книги : ")
        self.release_year = int(input("Введіть рік видання : "))
        self.producer = input("Введіть видавця : ")
        self.genre = input("Введіть жанр : ")
        self.author = input("Введіть автора : ")
        self.price = int(input("Введіть ціну : "))

    def printBook(self):
        print(f"Назва книги : {self.book_name}")
        print(f"Рік видання : {self.release_year}")
        print(f"Видавець : {self.producer}")
        print(f"Жанр : {self.genre}")
        print(f"Автор : {self.author}")
        print(f"Ціна : {self.price} грн")

    def changePrice(self, new_price):
        if new_price >= 0:
            self.price = new_price


class Stadium:
    def __init__(
        self, stadium_name="", open_date="", country="", city="", volume=0
    ):
        self.stadium_name = stadium_name
        self.open_date = open_date
        self.country = country
        self.city = city
        self.volume = volume

    def inputStadium(self):
        self.stadium_name = input("Введіть назву стадіону : ")
        self.open_date = input("Введіть дату відкриття : ")
        self.country = input("Введіть країну : ")
        self.city = input("Введіть місто : ")
        self.volume = int(input("Введіть місткість стадіону : "))

    def printStadium(self):
        print(f"Назва стадіону : {self.stadium_name}")
        print(f"Дата відкриття : {self.open_date}")
        print(f"Країна : {self.country}")
        print(f"Місто : {self.city}")
        print(f"Місткість : {self.volume}")

    def updateVolume(self, new_volume):
        if new_volume >= 0:
            self.volume = new_volume


ourCar = Car("Toyota", 2013, "Toyota Motor Corporation", 3.5, "срібний", 27000)
ourCar.printCar()
ourCar.applyDiscount(10)
print(f"Ціна після знижки 10% : {ourCar.price} $")
ourCar.inputCar()
ourCar.printCar()

ourBook = Book(
    "На Західному фронті без змін",
    1929,
    "КСД",
    "антивоєнний роман",
    "Еріх Марія Ремарк",
    400,
    )
ourBook.printBook()
ourBook.changePrice(450)
print(f"Нова ціна книги : {ourBook.price} грн")
ourBook.inputBook()
ourBook.printBook()

ourStadium = Stadium("Олімпійський", "12.08.1923", "Україна", "Київ", 70050)
ourStadium.printStadium()
ourStadium.updateVolume(70000)
print(f"Оновлена місткість : {ourStadium.volume}")
ourStadium.inputStadium()
ourStadium.printStadium()
