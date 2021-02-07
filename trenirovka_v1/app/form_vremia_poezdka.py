from django.forms import ModelForm, inlineformset_factory
from app.model_marshrut import model_marshrut_class
from app.model_vremia import model_vremia_viezda_class
from app.model_poezdka import poezdka
#from


class form_vremia_viezda_class(ModelForm):
    class Meta:
        model = model_vremia_viezda_class

        fields = ['poezdka', "element",'date_viezda', "vremia_viezda" ]
        # русификация названия полей

    def __init__(self, *args, **kwargs):
        # ИНЦИЦЛИЗИРУЕМ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ РОДИТЕЛЯ
        super(form_vremia_viezda_class, self).__init__(*args, **kwargs)
        # УСТАНАВЛИВАЕМ ЗНАЧЕНИЕ ПОЛЯ 'polet' НА ПОСЛЕДНЕЕ ВВЕДЕННОЕ
        # ЗНАЧЕНИЕ В БАЗУ
        ddd = poezdka.objects.last()
        print('ID крайние  базы поездка', ddd.id)
        # значение поля 'polet' являеться queryset равным значение фильта по теекущему id
        # тоесть текущее значение поля / self.fields['poezdka'/ будет отображать только крайние
        # значения маршрута
        #self.fields['poezdka'].queryset = model_marshrut_class.objects.filter(viezd_id=ddd.id)
        self.fields['poezdka'].queryset = model_marshrut_class.objects.all()
#Setinlene=