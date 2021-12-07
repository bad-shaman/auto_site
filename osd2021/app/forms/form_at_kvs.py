from django import forms

from django import forms

from app.models.model_polet import ModelAvTehnik, ModelKVS


class FormAvTeshika(forms.ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О АТ"""

    class Meta:
        model = ModelAvTehnik
        fields="__all__"
        # fields = ['reg_nomer','av_podrazd','tip',' max_kol_passashirov','max_gruz',
        #           'max_dalnost',' toplivo']


class FormKVS(forms.ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О КВС"""
    class Meta:
        model = ModelKVS
        fields = "__all__"
