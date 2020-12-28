from django.forms import ModelForm, modelformset_factory
from django import forms
from app.model_marshrut import model_marshrut_class
from app.model_poezdka import poezdka
from django.forms.formsets import formset_factory

class form_marshrut_class(ModelForm):
    class Meta:
        model = model_marshrut_class

        fields = ('viezd', "punkt_1")


    def __init__(self, *args, **kwargs):
            # ИНЦИЦЛИЗИРУЕМ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ РОДИТЕЛЯ
            super(form_marshrut_class, self).__init__(*args, **kwargs)
            # УСТАНАВЛИВАЕМ ЗНАЧЕНИЕ ПОЛЯ 'polet' НА ПОСЛЕДНЕЕ ВВЕДЕННОЕ
            # ЗНАЧЕНИЕ В БАЗУ
            self.fields['viezd'].initial = poezdka.objects.last()
            self.fields['viezd'].disabled=True # делаем поле не редактируемым (что бы пользователь случайно не нарушил связи)


    #def clean(self):
    #    data = self.cleaned_data
    #    value = self.cleaned_data['viezd']
    #    kol_marsh=value.kol_uzastov_marshruta
    #    print (kol_marsh, '%%%%%%')
    #    return data

