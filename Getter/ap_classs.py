from datetime import datetime


class Ap:
    __Mi8setclass=1  # начальные значения класса ав. подразделение
    __Kamasetclass=2
    __An26setclass=3

    __slots__ = ['__mi8', '__ka27','__born','__an26']  # список свойств к которые будут
    # изменяться в методе /__init__/ экземпляров класса

    # предооставляется доступ и передаються начальные значения экземпляров класса
    # из класса родителя
    def __init__(self):
        self.__mi8 = Ap.__Mi8setclass
        self.__ka27=Ap.__Kamasetclass
        self.__an26=Ap.__An26setclass


        self.__born = datetime.now()

    @property
    # декоратор для установления функции геттер(функция
    # для получения атрибутов класса), его называют вычисляемым
    # в данном случае мы выводим приватные атрибуты экземпляра класса

    def mi8(self): #ГЕТТЕР
        return self.__mi8, self.__ka27, self.__an26

    @mi8.setter
    # декоратор для установления функции геттер (функция
    # для установления атрибутов класса
    # ВАЖНО!!! НАЗВАНИЯ ФУНКЦИИ ГЕТТЕРА И ССЕТТЕРА ДОЛЖНЫ БЫТЬ ОДИНАКОВЫМИ
    def mi_8(self, number): #Сеттер устанавливаем значения приватных
        # атрибутов экземпляра класса
        self.__mi8 += number
        self.__ka27+= number


    @classmethod # с помощью данной конструкции переопределяем начальные
    # значения класса (Родителя) ВАЖНО не экземпляра класса а самого
    # КЛАССА
    # вызов функции /set_cls_fild/ производиться по имени класса
    def set_cls_fild(cls, mi8=1, Kam=1, An=2):
        cls.__Mi8setclass = Ap.__typeTest(mi8)# вывводи значение статик функции передав
        # ей в качестве параметра текущее заначение атрибута класса //
        cls.__Kamasetclass=Kam
        cls.__An26setclass=An
    @staticmethod
    def __typeTest(value):
        if value> 3:
            massege = "слишком много"
            return massege
        massege="условие выполнено"
        # if rt > 5:
        #     massege = "больше 5"
        #     return massege
        #massege = "гораздо меньше 5"
        return  massege