from django.forms import ModelForm, modelformset_factory
from django import forms
from app.models.model_polet_class import Marshrut_model
from app.models.model_polet_class import Polet_perevozka_model
from django.forms.formsets import formset_factory

class form_marshrut_class(ModelForm):
    class Meta:
        model = Marshrut_model

        fields = ('polet', "punkt_1")


    def __init__(self, *args, **kwargs):
            # ИНЦИЦЛИЗИРУЕМ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ РОДИТЕЛЯ
            super(form_marshrut_class, self).__init__(*args, **kwargs)
            # УСТАНАВЛИВАЕМ ЗНАЧЕНИЕ ПОЛЯ 'polet' НА ПОСЛЕДНЕЕ ВВЕДЕННОЕ
            # ЗНАЧЕНИЕ В БАЗУ
            self.fields['polet'].initial = Polet_perevozka_model.objects.last()
            self.fields['polet'].disabled=True # делаем поле не редактируемым (что бы пользователь случайно не нарушил связи)

# фалидация всех внешних данных введены в в форму
    #def clean(self):
    #    data = self.cleaned_data
    #    value = self.cleaned_data['viezd']
    #    kol_marsh=value.kol_uzastov_marshruta
    #    print (kol_marsh, '%%%%%%')
    #    return data

    # def clean_punkt_1(self):
    #     punkt_1=self.cleaned_data['punkt_1']

