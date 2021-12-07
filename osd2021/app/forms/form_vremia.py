from django.forms import BaseModelFormSet
from django.forms import ModelForm

from app.models.model_polet import ModelVremiaVzleta, ModelVremiaPosadki


class BaseAuthorFormSet(BaseModelFormSet):

    def __init__(self, *args, **kwargs):
        super(BaseAuthorFormSet, self).__init__(*args, **kwargs)
        self.queryset = ModelVremiaVzleta.objects.filter(marshrut__punkt_1="Москва")

    #     marshrut=kwargs.pop('marshrut')
    class Meta:
        model = ModelVremiaVzleta
        fields = ['marshrut', 'renewal_date', "vremia_nazala"]


class FormVremiaVzleta(ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ ВЗЛЕТА А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""

    class Meta:
        model = ModelVremiaVzleta
        fields = ['marshrut', 'renewal_date', "vremia_nazala"]

class BaseVremiaVzletaFormSet(BaseModelFormSet):
    def __init__(self, *args, **kwargs):
        super(BaseVremiaVzletaFormSet, self).__init__(*args, **kwargs)
        self.queryset = ModelVremiaVzleta.objects.none()

    class Meta:
        model = ModelVremiaVzleta
        fields = ['marshrut', 'renewal_date', "vremia_nazala"]



class FormVremiaPosadki(ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ ПОСАДКИ А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""

    class Meta:
        model = ModelVremiaPosadki
        fields = ['marshrut', 'renewal_date', "vremia_nazala"]
