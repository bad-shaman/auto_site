# не используется

from django.forms import ModelForm
# from app.model_marshrut import model_marshrut_class
# from app.model_vremia import model_vremia_viezda_class
# from app.model_poezdka import poezdka
from app.models.model_polet_class import Marshrut_model
from app.models.model_polet_class import Polet_perevozka_model
from app.models.model_vremia_poleta import Model_vremia_vzleta_class


class form_vremia_viezda_class(ModelForm):
    class Meta:
        model = Model_vremia_vzleta_class

        fields = ['marshrut', 'renewal_date', "vremia_nazala" ]
        # русификация названия полей
    def __init__(self, *args, **kwargs):
        # ИНЦИЦЛИЗИРУЕМ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ РОДИТЕЛЯ
        super(form_vremia_viezda_class, self).__init__(*args, **kwargs)
        # УСТАНАВЛИВАЕМ ЗНАЧЕНИЕ ПОЛЯ 'polet' НА ПОСЛЕДНЕЕ ВВЕДЕННОЕ
        # ЗНАЧЕНИЕ В БАЗУ

        ddd = Polet_perevozka_model.objects.last()
        print('ID крайние  базы поездка', ddd.id)
        # значение поля 'polet' являеться queryset равным значение фильта по теекущему id
        # тоесть текущее значение поля / self.fields['poezdka'/ будет отображать только крайние
        # значения маршрута
        self.fields['marshrut'].queryse=Marshrut_model.objects.filter(polet_id=ddd.id)

        #self.fields['marshrut'].queryset =Marshrut_model.objects.filter(marshrut=ddd.id)
        #self.fields['marshrut'].queryset = Marshrut_model.objects.all()

    # def __init__(self, *args, **kwargs):
    #     # ИНЦИЦЛИЗИРУЕМ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ РОДИТЕЛЯ
    #     super(form_vremia_viezda_class, self).__init__(*args, **kwargs)
    #     # УСТАНАВЛИВАЕМ ЗНАЧЕНИЕ ПОЛЯ 'polet' НА ПОСЛЕДНЕЕ ВВЕДЕННОЕ
    #     # ЗНАЧЕНИЕ В БАЗУ
    #     ddd =Polet_perevozka_model.objects.last()
    #     print('ID крайние  базы поездка', ddd.id)
    #     # значение поля 'polet' являеться queryset равным значение фильта по теекущему id
    #     # тоесть текущее значение поля / self.fields['poezdka'/ будет отображать только крайние
    #     # значения маршрута
    #     #self.fields['poezdka'].queryset = model_marshrut_class.objects.filter(viezd_id=ddd.id)
    #     self.fields['polet'].queryset = Marshrut_model.objects.all()
