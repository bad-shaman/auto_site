from django import forms
from django.core.exceptions import ValidationError  # модуль для вывода сообщений об ошибке

from app.models.model_poezdka import PoezdkaModel, ModelResursTOB
from app.data.organ_nomer import ap_tekushi

# класс формы поездки или полета для ввода данных
class FormPoezdka(forms.ModelForm):

    # конструктор класса формы для установки начальных значений
    def __init__(self, *args, **kwargs):
        super(FormPoezdka, self).__init__(*args, **kwargs)
        # self.fields['av_podrazd'].disabled = True# делаем поле нередактируемым
        self.fields['av_podrazd'].initial = ap_tekushi  # установка начальных значений , фиксированно
        self.fields['zakazshik_gl'].initial = "РЖД"


    # класс для установки пользовательских общих значений элементов формы
    class Meta:
        model = PoezdkaModel
        # список выводимых записей в виде списка порядок имеет значение
        fields = ['renewal_date', 'vremia_nazala', 'reg_nomer', 'av_podrazd', 'voditl','vemia_sutok', 'zakazshik_gl',
                  'obshi_nalet',
                  'kol_posadok', 'toplivo', 'zadaza_shastnaia',  'kol_poputo','nomer_zadania','primezanie']

        # названия выводимых окон в виде словаря требуется при ручном рендеринге шаблона
        labels = {'renewal_date': "Дата выезда", 'vremia_nazala': "Время выезда"}
        help_texts = {'vremia_nazala': "Время начала выполнения задачи", 'renewal_date':'Дата поездки',
                      'reg_nomer':"Регистрационнй номер авто",'av_podrazd':"Авто подразделение выполняевшее задачу",
                      'vemia_sutok':"время суток выполнения задачи",'zakazshik_gl':"Заказчик в интересах которога"
                      , 'voditl':"ФИО водитель", 'obshi_nalet':"Общее время поездки",'kol_posadok':"Количество поездок"
                      ,'toplivo':"Топливо затраченное на выполнение задачи",'zadaza_shastnaia':"Задача основная",
                      'kol_poputo':'Общее количество перевозимых заказчиков'}


    # клин метод для утановления пользовательских условий проверки вводимых значений
    def clean(self):
        cleaned_data = super(FormPoezdka, self).clean()
        #  если возникает условие то выводиться ошибка
        if cleaned_data['toplivo'] <= 10:
            raise ValidationError("Значение маленькое", code="invalid")
        print("$$$",cleaned_data['zakazshik_gl'])
        # print("::::::",ModelResursTOB.objects.filter(cleaned_data['zakazshik_gl']))
        zakazik1=ModelResursTOB.objects.filter(zakazshik=cleaned_data['zakazshik_gl'])
        print("@@@", zakazik1)
        if not zakazik1:
            raise ValidationError("Начальный ресурс не установлен, Утановите ресурс в настройках", code="invalid")
        return cleaned_data
    # def clean_zakazshik_gl(self):


# класс формы поездки или полета для редактирования данных некоторые
# поля будут защищены от изменений так как изменения их может существенно нарушить
# связи в таблицах ВАЖНО!!!!!!!!!!!!!
class FormPoezdka2(forms.ModelForm):

    # конструктор класса формы для установки начальных значений
    def __init__(self, *args, **kwargs):
        super(FormPoezdka2, self).__init__(*args, **kwargs)
        # защищаем поле ап так как для кажого АП оно будет фиксировано
        # self.fields['av_podrazd'].disabled = True
        # защищаем заказчика так изменение наружит логическую цепь
        self.fields['zakazshik_gl'].disabled = True
        # защищаем количество посадок так как при изменении нарушиться маршрут
        self.fields['kol_posadok'].disabled = True
        # защищаем так как изменения отразятся на загрузке разгрузке
        self.fields['kol_poputo'].disabled = True

    # класс для установки пользовательских общих значений элементов формы
    class Meta:
        model = PoezdkaModel
        # список выводимых записей в виде списка
        fields = ['renewal_date', 'vremia_nazala', 'reg_nomer', 'av_podrazd', 'vemia_sutok', 'zakazshik_gl', 'voditl',
                  'obshi_nalet',
                  'kol_posadok', 'toplivo', 'zadaza_shastnaia',  'kol_poputo','nomer_zadania','primezanie']

        # названия выводимых окон в виде словаря
        labels = {'renewal_date': "Дата выезда", 'vremia_nazala': "Время выезда"}
        help_texts = {'vremia_nazala': "Время начала выполнения задачи"}
