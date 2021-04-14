from django.forms import ModelForm
from django.forms import BaseModelFormSet

from app.models.model_polet_class import Model_zagruzka_klass, Model_vigruzka_klass, Marshrut_model
from app.models.model_polet_class import Polet_perevozka_model, PoputnoOrgani

class BaseZagruzkaFormSet(BaseModelFormSet):
    def __init__(self, *args, **kwargs):
        super(BaseZagruzkaFormSet, self).__init__(*args, **kwargs)
        # ddd=Polet_perevozka_model.objects.last()
        # self.queryset=Model_zagruzka_klass.objects.all()
        # self.initial=
        # self.fields['marshrut'].disabled = True
        # self.initial['marshrut'].disabled = True

        # ddd=Polet_perevozka_model.objects.last()
        # # print('полет последний ', ddd.id)
        # # self.queryset=PoputnoOrgani.objects.filter(polet_id=ddd.id)
        # self.queryset=Marshrut_model.objects.filter(polet_id=ddd.id)
        # self.queryset=Model_zagruzka_klass.objects.filter(marshrut__punkt_1="Москва")
    #     marshrut=kwargs.pop('marshrut')
    class Meta:
        model = Model_zagruzka_klass
        fields = '__all__'


class FormZagruzka(ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ ВЗЛЕТА А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['marshrut'].disabled = True
        self.fields['organ_bezopasnosti'].disabled = True
        # self.queryset = Model_zagruzka_klass.objects.all()
                # #self.queryset = Marshrut_model.objects.order_by('id').all()
                # punkt_1=kwargs.get('punkt_1','')
        # self.fields['organ_bezopasnosti'].initial =PoputnoOrgani.objects.last()
        # ddd=Polet_perevozka_model.objects.last()
        # # print('полет последний ', ddd.id)
        # self.queryset=PoputnoOrgani.objects.filter(polet_id=ddd.id)
        # self.queryset=Marshrut_model.objects.filter(polet_id=ddd.id)
    class Meta:
        model = Model_zagruzka_klass
        fields = '__all__'

class FormVigruzka(ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ ПОСАДКИ А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""
    class Meta:
            model = Model_vigruzka_klass
            fields = '__all__'

