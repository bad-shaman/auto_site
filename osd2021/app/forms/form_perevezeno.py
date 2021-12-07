from django import forms
from django import forms
from app.models.model_polet import ModelPoputnoOrgani, PoletModel

class FormPerevezeno(forms.ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ ВЗЛЕТА А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""
    list2 = forms.CharField()
    def __init__(self, *args, **kwargs):
        super(FormPerevezeno, self).__init__(*args, **kwargs)

        df = PoletModel.objects.last()

        self.fields['list2'].initial=df # устанавливаем начальные значения
        self.fields['polet'].widget = forms.HiddenInput()# скрываем поле ввода

        self.fields['list2'].disabled = True# делаем поле не редактируемым
    class Meta:
        model = ModelPoputnoOrgani
        fields = ['polet','organ_bezopasnosti' ]

class BasePerevezenoFormSet(forms.BaseModelFormSet):
    def __init__(self, *args, **kwargs):
        super(BasePerevezenoFormSet, self).__init__(*args, **kwargs)
        self.queryset = ModelPoputnoOrgani.objects.none()

    class Meta:
        model = ModelPoputnoOrgani
        fields = ['polet','organ_bezopasnosti' ]

        # def __init__(self, *args, **kwargs):
        #     super(FormPerevezeno, self).__init__(*args, **kwargs)
        #     self.fields['polet'].initial = PoletModel.objects.last()
            # def __init__(self, *args, **kwargs):
        # # #         # ИНЦИЦЛИЗИРУЕМ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ РОДИТЕЛЯ
        #     super(FormPoputnoclass, self).__init__(*args, **kwargs)
        # # #         # УСТАНАВЛИВАЕМ ЗНАЧЕНИЕ ПОЛЯ 'polet' НА ПОСЛЕДНЕЕ ВВЕДЕННОЕ
        # # #         # ЗНАЧЕНИЕ В БАЗУ
        #     self.fields['polet'].initial = Polet_perevozka_model.objects.last()
        # #     if self.fields['poputno']==False:
        # #         self.fields['kol_poputo_organov'].disabled = True
        #     self.fields['polet'].disabled=True # делаем поле не редактируемым (что бы пользователь случайно не нарушил связи)

        # last=PoletModel.objects.last()
        # last2=last.id
        # self.queryset=ModelPoputnoOrgani.objects.filter(polet_id=last2)
    # def clean(self):
    #     super().clean()
    #     nn=self.polet.id
    #     nomer1 = self.polet_id
    #     spisok = ModelPoputnoOrgani.objects.filter(polet_id=nomer1)
    #     spis1 = []
    #     for tut in spisok:
    #         spis1.append(tut.organ_bezopasnosti)
    #     print(spis1)
    #     if self.organ_bezopasnosti in spis1:
    #         raise forms. ValidationError ('Ораганы безопасности повторяютьяс')

    # def __init__(self, *args, **kwargs):
    #     super().__init__(*args, **kwargs)
    #             # #self.queryset = Marshrut_model.objects.order_by('id').all()
    #             # punkt_1=kwargs.get('punkt_1','')
    #     # ddd=PoletModel.objects.last()
    #     # self.queryset=ModelPoputnoOrgani.objects.filter(polet_id=ddd.id)
    # def clean_organ_bezopasnosti(self):
    #     organ_bezopasnosti=self.cleaned_data["organ_bezopasnosti"]
    #     nn=self.polet.id
    #     nomer1 = self.polet_id
    #     spisok = ModelPoputnoOrgani.objects.filter(polet_id=nomer1)
    #     spis1 = []
    #     for tut in spisok:
    #         spis1.append(tut.organ_bezopasnosti)
    #     print(spis1)
    #     if self.organ_bezopasnosti in spis1:
    #         raise forms. ValidationError ('Ораганы безопасности повторяютьяс')
    #     return organ_bezopasnosti
    #     #     print(nomer1,'повторение есть', self.organ_bezopasnosti)
    #     #     return
