# подключам клаасс форм
from django import forms
# подключам модели
from app.models.model_poezdka import ModelPoputno
from app.models.model_poezdka import PoezdkaModel

# форма ввода данных заказчиков (кого везли)
class FormPerevezeno(forms.ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ  А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""

    # поле для отображения текущей записи главной таблицы
    list2=forms.CharField(label="Данные текущего выезда")
    def __init__(self, *args, **kwargs):# конструктор класса формы для установки начальных значений
        super(FormPerevezeno, self).__init__(*args, **kwargs)
        # устанавливаем последнее значение главной таблицы
        df = PoezdkaModel.objects.last()
        # вновь созданной записи передаем полученное последнее значение
        self.fields['list2'].initial=df
        # устанавливаем начальные значения равные основному заказчику
        # self.fields['poputno'].initial=df.zakazshik_gl
        # делаем поле не редактируемым
        self.fields['list2'].disabled = True
        # скрываем от пользователя поле /'pezdka'/ так как оно заполняется
        # автоматом и что бы пользователь случайно не нарушил целосность
        self.fields['pezdka'].widget = forms.HiddenInput()
    class Meta:
        model = ModelPoputno
        fields = ['list2','pezdka','poputno']

# КЛАСС ДЛЯ СОЗДАНИЯ НАБОР МОДЕЛЬНЫХ ФОРМ для заказчиков
class BasePerevezenoFormSet(forms.BaseModelFormSet):

    def __init__(self, *args, **kwargs):
        super(BasePerevezenoFormSet, self).__init__(*args, **kwargs)
        self.queryset=ModelPoputno.objects.none()# cоздание пустого набора форм,тоесть
        # без данных если не указать будут выводиться данные из базы
    class Meta:
        model = ModelPoputno
        fields = ['pezdka', 'poputno']

