from django.forms import BaseModelFormSet
from app.models.model_polet_class import Polet_perevozka_model,Marshrut_model

from django.forms import ModelForm

class FormPolet(ModelForm):
    class Meta:
        model = Polet_perevozka_model

        fields = ['renewal_date', "vremia_nazala",'reg_nomer',  'av_podrazd', 'kvs',
                  'organ_bezopasnosti','zadaza_shastnaia','obshi_nalet','kol_posadok','poputno','kol_poputo_organov']
        # русификация названия полей

        labels = {

            "renewal_date": 'Дата выезда фактическое (UTS)!+',
            'reg_nomer': 'Регистрационный номер или другое ',
        }

class FormMarshrut(ModelForm):
    class Meta:
        model=Marshrut_model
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
                # #self.queryset = Marshrut_model.objects.order_by('id').all()
                # punkt_1=kwargs.get('punkt_1','')
        # ddd=Polet_perevozka_model.objects.last()
        # print('полет последний ', ddd.id)
        # self.queryset=Marshrut_model.objects.filter(punkt_1='Москва')
        # self.queryset=Marshrut_model.objects.filter(polet_id=ddd.id)
    class Meta:
        model = Marshrut_model
        fields = "__all__"