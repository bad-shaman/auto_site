from django import forms
from django.forms import ModelForm, TextInput, DateInput, Textarea
from django.core.exceptions import ValidationError
from app.model_poezdka import poezdka
from django import forms

class form_poezdka_class(ModelForm):
    class Meta:
        model = poezdka

        fields = ['renewal_date', "vremia_nazala",'reg_nomer',  'av_park', 'voditel',
                  'zakazic','zadaza_shastnaia','obshi_vremia_poezki','kol_uzastov_marshruta']
        # русификация названия полей

        labels = {

            "renewal_date": 'Дата выезда фактическое (UTS)!+',
            'reg_nomer': 'Регистрационный номер или другое ',


        }
        # свойства элементов ввода данных
        widgets={
            'voditel': TextInput(attrs={'class':'form-control',
                                              'placeholder':'ФИО водителя'}),
            'renewal_date':DateInput (attrs={'class':'form-control','placeholder':'Дата выезда' }),
            # 'cols' -- количестов столбцов, 'rows' 'rows' -- строки, 'Textarea' -- c возможностью регулирования на странице
            'reg_nomer': Textarea(attrs={'cols': 20, 'rows': 2}),

        }


    # Polet = forms.ModelChoiceField(queryset=Polet.objects.all(),
    #                               label='Выполненые полеты',
    #                               help_text='Сведения о полете!',
    #                               widget=forms.widgets.Select(attrs={'size': 24}))
