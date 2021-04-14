from django.forms import BaseModelFormSet
from django.core.exceptions import ValidationError

from app.models.model_polet import PoletModel,MarshrutModel


from django.forms import ModelForm

class FormPolet(ModelForm):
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

# функция валидл
    def clean_kol_posadok(self):
        kol_posadok=self.cleaned_data['kol_posadok']
        if kol_posadok>20:
            raise  ValidationError("количество посадок нарушает статью 12 НДАП")
        return kol_posadok


class FormMarshrut(ModelForm):
    class Meta:
        model=MarshrutModel
        fields="__all__"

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
        super().__init__(*args, **kwargs)

    class Meta:
        model = MarshrutModel
        fields = "__all__"