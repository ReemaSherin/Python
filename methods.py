# PDF-6
class Book:
    total=0
    def __init__(self,t,a):
        self.title=t
        self.author=a
        Book.total+=1
    @classmethod
    def from_string(cls,book_str):
        t,a=book_str.split()
        if cls.is_valid(t):
            b=Book(t,A)
            return b
        else:
            print("Invalid title")
    @staticmethod
    def is_valid(t):
        return len(t)>3


# PDF-8
class course:
    total=0
    def __init__(self,sn):
        self.studentname=sn
    def enroll(self):
        course.total+=1
    @classmethod
    def show_total(cls,b):
        print(cls.total)
    @staticmethod
    def is_eligible(age):
        if(age>=18):
            return True
        else:
            return False
    
# PDF-9
class BankAccount:
    bank_name = "SBI"
    def __init__(self, h, b):
        self.holder = h
        self.balance = b
    def deposit(self, amount):
        if BankAccount.validate_amount(amount):
            self.balance += amount
            print("Amount Deposited:", amount)
            print("Balance:", self.balance)
        else:
            print("Invalid Amount")
    @classmethod
    def change_bank_name(cls, new_name):
        cls.bank_name = new_name
        print("Bank Name:", cls.bank_name)
    @staticmethod
    def validate_amount(amount):
        return amount > 0
a1 = BankAccount("Reshe", 5000)
a1.deposit(1000)             
print(BankAccount.bank_name) 
BankAccount.change_bank_name("HDFC")
print(BankAccount.bank_name) # HDFC
print(BankAccount.validate_amount(500))   
print(BankAccount.validate_amount(-100))

# PDF
class HotelRoom:
    base_price = 2000
    def __init__(self, room_number, nights_booked, guest_name):
        self.room_number = room_number
        self.nights_booked = nights_booked
        self.guest_name = guest_name
    def calculate_bill(self):
        return self.nights_booked * HotelRoom.base_price
    @classmethod
    def update_base_price(cls, new_price):
        cls.base_price = new_price
    @staticmethod
    def valid_nights(nights):
        return isinstance(nights, int) and nights > 0
room1 = HotelRoom(101, 3, "Reshe")
room2 = HotelRoom(102, 5, "Rahul")
print("Base Price per Night:", HotelRoom.base_price)
print("\nRoom 1")
print("Room Number:", room1.room_number)
print("Guest Name:", room1.guest_name)
print("Nights Booked:", room1.nights_booked)
print("Total Bill:", room1.calculate_bill())
print("\nRoom 2")
print("Room Number:", room2.room_number)
print("Guest Name:", room2.guest_name)
print("Nights Booked:", room2.nights_booked)
print("Total Bill:", room2.calculate_bill())
HotelRoom.update_base_price(2500)
print("\nAfter Updating Base Price")
print("New Base Price:", HotelRoom.base_price)
print("Room 1 Updated Bill:", room1.calculate_bill())
print("Room 2 Updated Bill:", room2.calculate_bill())
print("\nValidation")
print("4 Nights:", HotelRoom.valid_nights(4))
print("-2 Nights:", HotelRoom.valid_nights(-2))
print("3.5 Nights:", HotelRoom.valid_nights(3.5))

#PDF
class Theatre:
    def __init__(self,m,t):
        self.movie=m
        self.ticket=t
        self.tickets_booked=0
    def booking(self,t):
        self.tickets_booked+=t
    def __str__(self):
        k= f"Movie : {self.movie}"
        g=f"Tickets : {self.tickets_booked}"
        return k,g
t1=Theatre("The Atmos",22)
t2=Theatre("Lenin",3)
print(t1)