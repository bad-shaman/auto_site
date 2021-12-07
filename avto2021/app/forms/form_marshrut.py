
from django.forms import BaseModelFormSet
from app.models.model_poezdka import PoezdkaModel,MarshrutModel
from django import forms

# класс формы для ввода данных маршрута
class FormMarshrut(forms.ModelForm):

    # добавляем поле для отображения последнего поля поездки /вылета/
    list2 = forms.CharField(label="Данные текущего выезда")
    def __init__(self, *args, **kwargs): #конструктор
        # ИНЦИЦЛИЗИРУЕМ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ РОДИТЕЛЯ
        super(FormMarshrut, self).__init__(*args, **kwargs)
        df = PoezdkaModel.objects.last()# находи последнее значения поля таблицы /PoezdkaModel/
        self.fields['list2'].initial=df # устанавливаем начальные значения
        self.fields['pezdka'].widget = forms.HiddenInput()# скрываем поле ввода
        self.fields['list2'].disabled = True# делаем поле не редактируемым

    class Meta:
        model=MarshrutModel
        fields=['list2','pezdka','punkt' ]

# класс для создания набора форм
class BaseMarshrutFormSet(BaseModelFormSet):
    def __init__(self, *args, **kwargs):#конструктор
        # ИНЦИЦЛИЗИРУЕМ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ РОДИТЕЛЯ
        super(BaseMarshrutFormSet, self).__init__(*args, **kwargs)
        # устанавливам что в наборах форм поля будут пустые, если нужны будут
        # значения то после /objects/ устанавливаем например параметр /all/
        self.queryset = MarshrutModel.objects.none()

    class Meta:
        model = MarshrutModel
        fields = ['pezdka','punkt' ]










# class BaseAuthorFormSet(BaseModelFormSet):
#     def __init__(self, *args, **kwargs):
#         super().__init__(*args, **kwargs)
        #self.queryset = Polet_perevozka_model.objects.order_by('id').all()
