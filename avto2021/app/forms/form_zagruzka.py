# from crispy_forms.helper import FormHelper
# from crispy_forms.layout import Layout, Submit, Row, Column
from django import forms

from app.models.model_poezdka import ModelZagruzka, ModelVigruzka

class BaseZagruzkaFormSet(forms.BaseModelFormSet):

    def __init__(self, *args, **kwargs):
        super(BaseZagruzkaFormSet, self).__init__(*args, **kwargs)
    class Meta:
        model = ModelZagruzka
        fields = '__all__'

class FormZagruzka(forms.ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ ВЗЛЕТА А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""

    list1 = forms.CharField(label='Точка маршрута ', required=False)
    list2 = forms.CharField(label='Заказчик', required=False)
    # ФУНКЦИЯ ИНЦИЦИАЛИЗИРУЕТ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ ФОРМЫ
    def __init__(self, *args, **kwargs):
        #ИНЦИЦЛИЗИРУЕМ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ РОДИТЕЛЯ
        super(FormZagruzka, self).__init__(*args, **kwargs)
        self.fields['list1'].disabled = True
        self.fields['list2'].disabled = True
        # self.fields['marshrut'].disabled = True
        # self.fields['organ_bezopasnosti'].disabled = True
        # self.fields['marshrut'].widget = forms.HiddenInput()  # скрываем поле
        # self.fields['organ_bezopasnosti'].widget = forms.HiddenInput()  # скрываем поле
    class Meta:
        model = ModelZagruzka # 'organ_bezopasnosti',
        fields = ['list1','list2','organ_bezopasnosti','marshrut','kol_gruza_zagruzeno',
                  'kol_passazirov_zagruzeno']
        # 'readonly': 'readonly''disabled': 'disabled'
        widgets={
            # 'rubric': forms.Select(attrs={'row':80, 'cols':10}),
            # 'organ_bezopasnosti': forms.TextInput(attrs={'readonly': 'readonly', 'class': 'form-control'}),
            'marshrut':forms.Select(attrs={'readonly': 'readonly'}),
            'kol_gruza_zagruzeno': forms.TextInput(attrs={'placeholder': 'Введите груз в кг'}),
            'kol_passazirov_zagruzeno':forms.TextInput(attrs={'placeholder': 'Введити количество сотрудников= '}),
            # 'kol_passazirov': forms.TextInput(attrs={'placeholder': 'Введити количество сотрудников '}),

        }

class BaseVigruzkaFormSet(forms.BaseModelFormSet):

    def __init__(self, *args, **kwargs):
        super(BaseVigruzkaFormSet, self).__init__(*args, **kwargs)
    class Meta:
        model = ModelVigruzka
        fields = '__all__'

class FormVigruzka(forms.ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ ПОСАДКИ А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""

    list1 = forms.CharField(label='Точка маршрута ', required=False)
    list2 = forms.CharField(label='Заказчик', required=False)
    def __init__(self, *args, **kwargs):
        #ИНЦИЦЛИЗИРУЕМ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ РОДИТЕЛЯ
        super(FormVigruzka, self).__init__(*args, **kwargs)
        self.fields['list1'].disabled = True
        self.fields['list2'].disabled = True
        # self.fields['marshrut'].disabled = True
        # self.fields['organ_bezopasnosti'].disabled = True
        self.fields['marshrut'].widget = forms.HiddenInput()  # скрываем поле
        self.fields['organ_bezopasnosti'].widget = forms.HiddenInput()  # скрываем поле
    class Meta:
            model = ModelVigruzka
            fields = ['list1', 'list2', 'organ_bezopasnosti', 'marshrut', 'kol_gruza_vigruzeno',
                      'kol_passazirov_vigruzeno']

            widgets={
                # 'organ_bezopasnosti': forms.Select(attrs={'readonly': 'readonly'}),
                'marshrut':forms.Select(attrs={'readonly': 'readonly'}),
                'kol_gruza_vigruzeno': forms.TextInput(attrs={'placeholder': 'Введите груз в кг'}),
                'kol_passazirov_vigruzeno':forms.TextInput(attrs={'placeholder': 'Введити количество сотрудников= '}),
                # 'kol_passazirov': forms.TextInput(attrs={'placeholder': 'Введити количество сотрудников '}),
                # 'rubric': forms.TextInput(attrs={'placeholder': 'Введити количество '})
            }

class FormVigruzka1(forms.ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ ПОСАДКИ А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""


    def __init__(self, *args, **kwargs):
        #ИНЦИЦЛИЗИРУЕМ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ РОДИТЕЛЯ
        super(FormVigruzka1, self).__init__(*args, **kwargs)

        self.fields['marshrut'].disabled = True
        self.fields['organ_bezopasnosti'].disabled = True
        # self.fields['marshrut'].widget = forms.HiddenInput()  # скрываем поле
        # self.fields['organ_bezopasnosti'].widget = forms.HiddenInput()  # скрываем поле
    class Meta:
            model = ModelVigruzka
            fields = [ 'organ_bezopasnosti', 'marshrut', 'kol_gruza_vigruzeno',
                      'kol_passazirov_vigruzeno']

            # widgets={
            #     # 'organ_bezopasnosti': forms.Select(attrs={'readonly': 'readonly'}),
            #     'marshrut':forms.Select(attrs={'readonly': 'readonly'}),
            #     'kol_gruza_vigruzeno': forms.TextInput(attrs={'placeholder': 'Введите груз в кг'}),
            #     'kol_passazirov_vigruzeno':forms.TextInput(attrs={'placeholder': 'Введити количество сотрудников= '}),
            #     # 'kol_passazirov': forms.TextInput(attrs={'placeholder': 'Введити количество сотрудников '}),
            #     # 'rubric': forms.TextInput(attrs={'placeholder': 'Введити количество '})
            # }





# для формы редактирования данных
class FormZagruzka1(forms.ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ ВЗЛЕТА А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""

    # ФУНКЦИЯ ИНЦИЦИАЛИЗИРУЕТ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ ФОРМЫ
    def __init__(self, *args, **kwargs):
        #ИНЦИЦЛИЗИРУЕМ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ РОДИТЕЛЯ
        super(FormZagruzka1, self).__init__(*args, **kwargs)

        self.fields['marshrut'].disabled = True
        self.fields['organ_bezopasnosti'].disabled = True

     # класс для изменения форм в шаблоне
        self.helper = FormHelper()
        # элементы форматировани (верстки) через модуль
        self.helper.layout=Layout(
            # колонки
            Row(
                Column('marshrut',css_class='form-group col-md-6 mb-0'),
                # Column('organ_bezopasnosti', css_class='form-group col-md-6 mb-0'),
                Column('kol_gruza_zagruzeno', css_class='form-group col-md-6 mb-0'),
                Column('kol_passazirov_zagruzeno', css_class='form-group col-md-6 mb-0'),
                # Column('rubric', css_class='form-group col-md-6 mb-0'),
            ),

        )

        # form tag attributes

        self.helper.form_class = 'form-horizontal'# форма будет горизонтальной
        self.helper.form_method = 'post'# форма передается методом пост
        # self.helper.form_action = reverse('contact_admin')

        # twitter bootstrap styles
        # БЛОК СТИЛЕЙ БУТСТРАП
        self.helper.help_text_inline = True
        self.helper.html5_required = True
        self.helper.label_class = 'col-sm-2 control-label'
        self.helper.field_class = 'col-sm-10'
        self.helper.help_text_inline = True
        self.helper.html5_required = True
        self.helper.label_class = 'col-sm-2 control-label'
        self.helper.field_class = 'col-sm-10'

        # form buttons
        self.helper.add_input(Submit('send_button', u'Отправить'))

    class Meta:
        model = ModelZagruzka # 'organ_bezopasnosti',
        fields = ['organ_bezopasnosti','marshrut','kol_gruza_zagruzeno',
                  'kol_passazirov_zagruzeno']

        widgets={

            # 'rubric': forms.Select(attrs={'row':80, 'cols':10}),
            # 'organ_bezopasnosti': forms.TextInput(attrs={'readonly': 'readonly', 'class': 'form-control'}),
            'marshrut':forms.Select(attrs={'placeholder': 'текущая точка маршрута '}),
            'kol_gruza_zagruzeno': forms.TextInput(attrs={'placeholder': 'Введите груз в кг'}),
            'kol_passazirov_zagruzeno':forms.TextInput(attrs={'placeholder': 'Введити количество сотрудников= '}),
            # 'kol_passazirov': forms.TextInput(attrs={'placeholder': 'Введити количество сотрудников '}),

        }