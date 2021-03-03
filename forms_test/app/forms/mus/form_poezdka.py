from django import forms
from django.forms import ModelForm, TextInput, DateInput, Textarea
from django.core.exceptions import ValidationError
from app.models.model_polet_class import Polet_perevozka_model
from django import forms
from django.forms import ModelForm, modelformset_factory

class form_poezdka_class(ModelForm):
    class Meta:
        model = Polet_perevozka_model

        fields = ['renewal_date', "vremia_nazala",'reg_nomer',  'av_podrazd', 'kvs',
                  'organ_bezopasnosti','zadaza_shastnaia','obshi_nalet','kol_posadok','poputno','kol_poputo_organov']
        # русификация названия полей

        labels = {

            "renewal_date": 'Дата выезда фактическое (UTS)!+',
            'reg_nomer': 'Регистрационный номер или другое ',
        }
        # свойства элементов ввода данных


    # Polet = forms.ModelChoiceField(queryset=Polet.objects.all(),
    #                               label='Выполненые полеты',
    #                               help_text='Сведения о полете!',
    #                               widget=forms.widgets.Select(attrs={'size': 24}))

    # получение из формы данных через метод /clean/
    # def clean(self):
    #     data = self.cleaned_data
    #     value = self.cleaned_data['kol_uzastov_marshruta']
    #     kol_marsh=value
    #     #print (kol_marsh, 'окно выезд')
    #     #form_set = modelformset_factory(model_marshrut_class, form=form_marshrut_class, extra=kol_marsh)
    #
    #     return data