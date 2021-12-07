from django.core.exceptions import ValidationError
from django.forms import BaseModelFormSet
from app.models.model_polet import PoletModel,MarshrutModel
from django import forms


class FormPolet(forms.ModelForm):
    class Meta:
        model = PoletModel

        fields = ['renewal_date', "vremia_nazala",'vemia_sutok','reg_nomer',  'av_podrazd', 'kvs',
                  'organ_bezopasnosti','zadaza_shastnaia','obshi_nalet','kol_posadok','poputno','kol_poputo_organov','toplivo']
        # русификация названия полей
        labels = {

            "renewal_date": 'Дата выезда фактическое (UTS)!',
            'reg_nomer': 'Регистрационный номер или другое ',
        }

    def __init__(self, *args, **kwargs):
    #         # ИНЦИЦЛИЗИРУЕМ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ РОДИТЕЛЯ
        super(FormPolet, self).__init__(*args, **kwargs)
    #         # УСТАНАВЛИВАЕМ ЗНАЧЕНИЕ ПОЛЯ 'polet' НА ПОСЛЕДНЕЕ ВВЕДЕННОЕ
    #         # ЗНАЧЕНИЕ В БАЗУ
    #
    #     self.fields['kol_poputo_organov'].disabled = True
    #     self.fields['kol_posadok'].disabled = True

# метод для обработки ошибок поля топливо 'toplivo',
#     если возникает условие то выводиться ошибка
    def clean(self):
        cleaned_data=super(FormPolet,self).clean()
        if cleaned_data['toplivo']<=0:
            raise  ValidationError("Значение должно быть положительным", code="invalid")
        return cleaned_data


class FormMarshrut(forms.ModelForm):
    list2 = forms.CharField()
    def __init__(self, *args, **kwargs):
        super(FormMarshrut, self).__init__(*args, **kwargs)

        df = PoletModel.objects.last()

        self.fields['list2'].initial=df # устанавливаем начальные значения
        self.fields['polet'].widget = forms.HiddenInput()# скрываем поле ввода

        self.fields['list2'].disabled = True# делаем поле не редактируемым

    class Meta:
        model=MarshrutModel
        fields=['polet','punkt' ]

    # def __init__(self, *args, **kwargs):
    #         # ИНЦИЦЛИЗИРУЕМ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ РОДИТЕЛЯ
    #         super(FormPolet, self).__init__(*args, **kwargs)
    #         # УСТАНАВЛИВАЕМ ЗНАЧЕНИЕ ПОЛЯ 'polet' НА ПОСЛЕДНЕЕ ВВЕДЕННОЕ
    #         # ЗНАЧЕНИЕ В БАЗУ
    #         self.fields['polet'].initial = Polet_perevozka_model.objects.last()
    #         self.fields['polet'].disabled=True # делаем поле не редактируемым (что бы пользователь случайно не нарушил связи)


class BaseAuthorFormSet(BaseModelFormSet):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        #self.queryset = Polet_perevozka_model.objects.order_by('id').all()


class BaseMarshrutFormSet(BaseModelFormSet):
    def __init__(self, *args, **kwargs):
        super(BaseMarshrutFormSet, self).__init__(*args, **kwargs)
        self.queryset = MarshrutModel.objects.none()

    class Meta:
        model = MarshrutModel
        fields = ['polet','punkt' ]