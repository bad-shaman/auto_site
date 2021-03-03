from django.forms import ModelForm
from django.forms import BaseModelFormSet

from app.models.model_polet_class import Model_zagruzka_klass, Model_vigruzka_klass

class BaseZagruzkaFormSet(BaseModelFormSet):
    def __init__(self, *args, **kwargs):
        super(BaseZagruzkaFormSet, self).__init__(*args, **kwargs)
        self.queryset=Model_zagruzka_klass.objects.filter(marshrut__punkt_1="Москва")
    #     marshrut=kwargs.pop('marshrut')
    class Meta:
        model = Model_zagruzka_klass
        fields = '__all__'

class FormZagruzka(ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ ВЗЛЕТА А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""

    class Meta:
        model = Model_zagruzka_klass
        fields = '__all__'

class FormVigruzka(ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ ПОСАДКИ А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""
    class Meta:
            model = Model_vigruzka_klass
            fields = '__all__'

