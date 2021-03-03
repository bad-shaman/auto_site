from django.forms import ModelForm
from django.forms import modelformset_factory
from django.forms import BaseModelFormSet
from app.models.model_polet_class import Marshrut_model
from app.models.model_polet_class import Polet_perevozka_model
from app.models.model_polet_class import ModelVremiaVzleta, Model_vremia_posadki_class

class BaseAuthorFormSet(BaseModelFormSet):
    def __init__(self, *args, **kwargs):
        super(BaseAuthorFormSet, self).__init__(*args, **kwargs)
        self.queryset=ModelVremiaVzleta.objects.filter(marshrut__punkt_1="Москва")
    #     marshrut=kwargs.pop('marshrut')
    class Meta:
        model = ModelVremiaVzleta
        fields = ['marshrut', 'renewal_date', "vremia_nazala"]

class FormVremiaViezdaclass(ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ ВЗЛЕТА А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""

    class Meta:
        model = ModelVremiaVzleta
        fields = ['marshrut', 'renewal_date', "vremia_nazala" ]

class FormVremiaPosadki(ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ ПОСАДКИ А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""
    class Meta:
            model = Model_vremia_posadki_class
            fields = ['marshrut', 'renewal_date', "vremia_nazala"]

