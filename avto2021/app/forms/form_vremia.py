from django.forms import BaseModelFormSet
from django import forms

from app.models.model_poezdka import ModelVremiaVzleta, ModelVremiaPosadki


# класс формы для ввода данных о взлете(выезде)
class FormVremiaVzleta(forms.ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ Поездки А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""

    # поле для отображения текущего значения маршрута, не берется из модели
    # label-название поля,required=False- значение необязательного поля
    list2 = forms.CharField(label='Точка маршрута+', required=False)
    def __init__(self, *args, **kwargs):
        super(FormVremiaVzleta, self).__init__(*args, **kwargs)
        self.fields['list2'].disabled = True # значение поля защищаем от редактирования
        self.fields['marshrut'].widget = forms.HiddenInput()# скрываем поле
    class Meta:
        model = ModelVremiaVzleta
        # указываем какие поля отображать и очередность отображения
        fields = ['list2','marshrut', 'renewal_date',"vremia_nazala",]

class FormVremiaVzleta1(forms.ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ Поездки А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""
    # list2 = forms.CharField(widget=forms.TextInput(attrs={'readonly': 'readonly', 'class': 'form-control'}), label='Точка маршрута+')
    def __init__(self, *args, **kwargs):
        super(FormVremiaVzleta1, self).__init__(*args, **kwargs)
        # self.fields['renewal_date'].disabled = True

        self.fields['marshrut'].disabled = True
        # self.fields['marshrut'].widget = forms.HiddenInput()
    class Meta:
        model = ModelVremiaVzleta
        fields = ['marshrut', 'renewal_date',"vremia_nazala",]


class BaseVremiaVzletaFormSet(BaseModelFormSet):
    def __init__(self, *args, **kwargs):
        super(BaseVremiaVzletaFormSet, self).__init__(*args, **kwargs)

        self.queryset = ModelVremiaVzleta.objects.none()

    class Meta:
        model = ModelVremiaVzleta
        fields = ['marshrut', 'renewal_date', "vremia_nazala"]




class FormVremiaPosadki(forms.ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""
    list2 = forms.CharField(widget=forms.TextInput(attrs={'readonly': 'readonly', 'class': 'form-control'}), label='Точка маршрута+', required=False)
    #                         label='Точка маршрута')
    def __init__(self, *args, **kwargs):
        super(FormVremiaPosadki, self).__init__(*args, **kwargs)
        self.fields['list2'].disabled = True
        self.fields['marshrut'].widget = forms.HiddenInput()
    class Meta:
        model = ModelVremiaPosadki
        fields = ['list2','marshrut', 'renewal_date', "vremia_nazala"]

class FormVremiaPosadki1(forms.ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""

    def __init__(self, *args, **kwargs):
        super(FormVremiaPosadki1, self).__init__(*args, **kwargs)
        self.fields['marshrut'].disabled = True

    class Meta:
        model = ModelVremiaPosadki
        fields = ['marshrut', 'renewal_date', "vremia_nazala"]



class BaseVremiaPosadkiFormSet(BaseModelFormSet):
    def __init__(self, *args, **kwargs):
        super(BaseVremiaPosadkiFormSet, self).__init__(*args, **kwargs)
        self.queryset = ModelVremiaPosadki.objects.none()

    class Meta:
        model = ModelVremiaPosadki
        fields = ['marshrut', 'renewal_date', "vremia_nazala"]