from django.forms import ModelForm
from django.forms import BaseModelFormSet
from app.models.model_polet_class import PoputnoOrgani, Polet_perevozka_model

class FormPoputnoclass(ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ ВЗЛЕТА А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""


    class Meta:
        model = PoputnoOrgani
        fields = ['polet','organ_bezopasnosti' ]
    # def __init__(self, *args, **kwargs):
    # # #         # ИНЦИЦЛИЗИРУЕМ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ РОДИТЕЛЯ
    #     super(FormPoputnoclass, self).__init__(*args, **kwargs)
    # # #         # УСТАНАВЛИВАЕМ ЗНАЧЕНИЕ ПОЛЯ 'polet' НА ПОСЛЕДНЕЕ ВВЕДЕННОЕ
    # # #         # ЗНАЧЕНИЕ В БАЗУ
    #     self.fields['polet'].initial = Polet_perevozka_model.objects.last()
    # #     if self.fields['poputno']==False:
    # #         self.fields['kol_poputo_organov'].disabled = True
    #     self.fields['polet'].disabled=True # делаем поле не редактируемым (что бы пользователь случайно не нарушил связи)

class BasePoputnFormSet(BaseModelFormSet):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
                # #self.queryset = Marshrut_model.objects.order_by('id').all()
                # punkt_1=kwargs.get('punkt_1','')
        ddd=Polet_perevozka_model.objects.last()
        # print('полет последний ', ddd.id)
        self.queryset=PoputnoOrgani.objects.filter(polet_id=ddd.id)
        # self.queryset=Marshrut_model.objects.filter(polet_id=ddd.id)
    class Meta:
        model = PoputnoOrgani
        fields = ['polet','organ_bezopasnosti' ]