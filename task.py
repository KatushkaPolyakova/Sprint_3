import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

#Задание_1.Геттеры
    @property
    def name_items(self):
        return self.__name_items
    
    @property
    def number_items(self):
        return self.__number_items
#Задание_2.Добавь товар в чек
    def add_item_to_cheque(self, name):
        if len(name) == 0 or len(name) > 40:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        if name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        self.__name_items.append(name)
        self.__number_items +=1
#Задание_3.Удали товар из чека
    def delete_item_from_check(self, name):
        if name not in self.__name_items:
            raise NameError('Позиция отсутствует в чеке')
        self.__name_items.remove(name)
        self.__name_items -= 1
#Задание_4.Общая стоимость товаров
    def check_amount(self):
        total = []
        for price in self.__name_items:
            total.append(self.__item_price[price])
        amount = sum(total)
        if self.__number_items > 10:
            return amount * 0.9
        return amount 
#Задание_5. НДС 20%
    def twenty_percent_tax_calculation(self):
        twenty_percent_tax=[]
        total = []
        for item in self.__name_items:
            if self.__tax_rate[item] == 20:
                twenty_percent_tax.append(item)
        for price in twenty_percent_tax:
            total.append(self.__item_price[price])
        amount = sum(total)
        if self.__number_items > 10:
            amount = amount * 0.9
        nds= amount * 0.2
        return nds 
#Задание_6.НДС 10%
    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []
        for item in self.__name_items:
            if self.__tax_rate[item]==10:
                ten_percent_tax.append(item)
        for price in ten_percent_tax:
            total.append(self.__item_price[price])
        amount = sum(total)
        if self.__number_items > 10:
            amount = amount * 0.9
        nds= amount * 0.1
        return nds     
#Задание_7.Общая Сумма налогов
    def total_tax(self):
        return self.twenty_percent_tax_calculation() + self.ten_percent_tax_calculation()
#Задание_8.Верни номер телефона покупателя
    @staticmethod
    def get_telephone_number(telephone_number):
        if not isinstance(telephone_number, int):
            raise ValueError('Необходимо ввести цифры')
        number_as_str= str(telephone_number)
        if len(number_as_str)> 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        return f'+7{telephone_number}'
#Задание_9. Доп.
    @staticmethod
    def get_date_and_time():
        date_and_time = []
        now = datetime.datetime.now()
        date = [
        ['часы', lambda x:x.hour],
        ['минуты', lambda x:x.minute],
        ['день', lambda x:x.day],
        ['месяц', lambda x:x.month],
        ['год', lambda x:x.year]
        ]
        for i in date:
            name = i[0]
            value = i[1](now)
            date_and_time.append(f'{name}: {value}')
        return date_and_time 

cash = OnlineSalesRegisterCollector()

cash.add_item_to_cheque('чипсы')
cash.add_item_to_cheque('молоко')
cash.add_item_to_cheque('кефир')

print(cash.name_items)
print(cash.number_items)

print(cash.check_amount())
print(cash.twenty_percent_tax_calculation())
print(cash.ten_percent_tax_calculation())
print(cash.total_tax())

print(OnlineSalesRegisterCollector.get_telephone_number(9991234567))
print(OnlineSalesRegisterCollector.get_date_and_time())
