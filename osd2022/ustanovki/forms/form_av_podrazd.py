from django import forms
from django.core.exceptions import ValidationError  # модуль для вывода сообщений об ошибке

from ustanovki.model.model_av_podrazdelen import Av_Podrazdelenie_Model


class Form_Av_Podrazd(forms.ModelForm):
    '''Класс формы для ав. подразделений'''

    def __init__(self, *args, **kwargs):
        super(Form_Av_Podrazd, self).__init__(*args, **kwargs)
        # self.fields['zaplanirovan_nalet'].inizial = None

    class Meta:
        model = Av_Podrazdelenie_Model
        fields='__all__'

        # fields = ['av_podrazd', 'nalizie_AT', 'nalizie_agob', 'mezregion', 'id_nomer',
        #           'zaplanirovan_nalet', 'resurs_izrashodovan','zaplanirovano_toplivo','razchod_topliva',]
        #
        # # названия выводимых окон в виде словаря требуется при ручном рендеринге шаблона
        # labels = {'av_podrazd': 'Подразделение', 'nalizie_AT': 'Техника',
        #           'nalizie_agob': 'агоб', 'mezregion': 'межрегион', 'id_nomer': 'айдишник'}
        #
        # help_texts = {'av_podrazd': 'Подразделение', 'nalizie_AT': 'Техника',
        #               'nalizie_agob': 'АГОБ', 'mezregion': 'Межрегион', 'id_nomer': 'айдишник'}
        #
        #


    # клин метод для проверки введенных значений айди чтобы оно было больше 10 но меньше 100
    # def clean(self):
    #     # наследуем в /cleaned_data/ свойства родителя класса формы /Form_Av_Podrazd/ а и менно
    #     # его метод /clean/
    #     cleaned_data=super(Form_Av_Podrazd,self).clean()
    #
    #     # провека значения поля формы на условие
    #     if cleaned_data['id_nomer']>=100 or cleaned_data['id_nomer']<10:
    #         # если условие выполнено вызываем сообщениеоб ошибке ввода данных
    #         raise ValidationError("Значение айди не в итеревале от 10 до 100 ")
    #     return cleaned_data

    # клин метод для проверки введенных значений айди чтобы оно было больше 10 но меньше 100
    # def clean(self):
    #     # наследуем в /cleaned_data/ свойства родителя класса формы /Form_Av_Podrazd/ а и менно
    #     # его метод /clean/
    #     cleaned_data=super(Form_Av_Podrazd,self).clean()
    #
    #     # провека значения поля формы на условие
    #     if cleaned_data['id_nomer']>=100 or cleaned_data['id_nomer']<10:
    #         # если условие выполнено вызываем сообщениеоб ошибке ввода данных
    #         raise ValidationError("Значение айди не в итеревале от 10 до 100 ")
    #     #     # бЛОК ПРОВЕРКИ ВВЕДЕННОГО ИДЕНТИФИКАТОРА /id_nomer/ НА УНИКАЛЬНОСТЬ
    #     #     # ищем соврпадение с введенным
    #     spisok_id=Av_Podrazdelenie_Model.objects.filter(id_nomer=self.cleaned_data['id_nomer'])
    #     print(cleaned_data,"))))))")
    #     if spisok_id:
    #         raise ValidationError("Такое Значение айди уже есть")
    #     return cleaned_data




    # клин метод для отдельного поля


    def clean_id_nomer(self):
        cleaned_data=self.cleaned_data['id_nomer']
            # провека значения поля формы на условие
        if cleaned_data>=100 or cleaned_data<10:
                # если условие выполнено вызываем сообщениеоб ошибке ввода данных
            raise ValidationError("Значение айди не в итеревале от 10 до 100 ")
        # бЛОК ПРОВЕРКИ ВВЕДЕННОГО ИДЕНТИФИКАТОРА /id_nomer/ НА УНИКАЛЬНОСТЬ
        # ищем соврпадение с введенным
        # spisok_id=Av_Podrazdelenie_Model.objects.filter(id_nomer=self.cleaned_data['id_nomer'])
        # # если /spisok_id/ не пустой то вызывем исключение
        # if spisok_id :
        #    raise ValidationError("Такое Значение айди уже есть ")

        return cleaned_data

