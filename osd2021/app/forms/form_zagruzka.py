from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column, Field,Fieldset
from django import forms
from app.models.model_polet import ModelZagruzka, ModelVigruzka, PoletModel, ModelPoputnoOrgani

class BaseZagruzkaFormSet(forms.BaseModelFormSet):
    def __init__(self, *args, **kwargs):
        super(BaseZagruzkaFormSet, self).__init__(*args, **kwargs)

        # forms.fields['marshrut'].widget.attrs['disabled'] = 'disabled'
        # forms.fields_for_model('marshrut').widget.attrs['disabled'] = 'disabled'
        # if kwargs['instance'].status:  # check field status
        #     forms.fields['marshrut'].widget.attrs['disabled'] = 'disabled'
        # instatce=getattr(self,'instance',None)
        # if instatce and instatce.id:
        #     self.fields['marshrut'].required=False
        #     self.fields['marshrut'].widget.attrs["disabled"]="disabled"
        # nnn=PoletModel.objects.last()
        # nnn1=nnn.id
        # self.queryset=ModelZagruzka.objects.filter(polet)
        # self.queryset=PoletModel.objects.filter()
    #     marshrut=kwargs.pop('marshrut')

    class Meta:
        model = ModelZagruzka
        fields = '__all__'

class FormZagruzka(forms.ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ ВЗЛЕТА А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""


    # ФУНКЦИЯ ИНЦИЦИАЛИЗИРУЕТ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ ФОРМЫ
    def __init__(self, *args, **kwargs):
        #ИНЦИЦЛИЗИРУЕМ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ РОДИТЕЛЯ
        super(FormZagruzka, self).__init__(*args, **kwargs)
        # self.fields['organ']=self.initial.organ_bezopasnosti
        try:
            print(self.initial.organ_bezopasnosti, "$$$$$$$$")
        except:
            pass

        self.fields['organ_bezopasnosti'].disabled = False
        # mock=self.fields['organ_bezopasnosti'].initial
        # self.fields['rubric'].initial = self.fields['organ_bezopasnosti']
        # self.initial[' marrhr'] = self.organ_bezopasnosti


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

    def save(self, commit=True):
        self.fields['organ_bezopasnosti']='EEE'
        return self.fields['organ_bezopasnosti']
    # def save(self, commit=True):
    #     instance = super(FormZagruzka, self).save(commit=False)
    #     cleaned_fname = self.cleaned_data['organ']
    #     if cleaned_fname:
    #         f, f_created = ModelPoputnoOrgani.objects.get_or_create(organ_bezopasnosti=cleaned_fname)
    #         instance.organ_bezopasnosti = f
    #         print(f, "ПРИМЕР")
    #     else:
    #         instance.organ_bezopasnosti = None
    #     if commit:
    #         instance.save()
    #     return instance

    # def get_initial_for_field(self, field, field_name):

    class Meta:
        model = ModelZagruzka # 'organ_bezopasnosti',
        fields = 'organ_bezopasnosti','marshrut','kol_gruza_zagruzeno','kol_passazirov_zagruzeno'
        # 'readonly': 'readonly''disabled': 'disabled'
        widgets={

            # 'rubric': forms.Select(attrs={'row':80, 'cols':10}),
            # 'organ_bezopasnosti': forms.TextInput(attrs={'readonly': 'readonly', 'class': 'form-control'}),
            'marshrut':forms.Select(attrs={'readonly': 'readonly'}),
            'kol_gruza_zagruzeno': forms.TextInput(attrs={'placeholder': 'Введите груз в кг'}),
            'kol_passazirov_zagruzeno':forms.TextInput(attrs={'placeholder': 'Введити количество сотрудников= '}),
            # 'kol_passazirov': forms.TextInput(attrs={'placeholder': 'Введити количество сотрудников '}),

        }
    #
    # def clean(self):
    #     clean_data=super().clean()
    #     rubric=self.cleaned_data.get("organ_bezopasnosti")
    #     clean_data['rubric']=rubric
    #     return clean_data
        # marrhr = forms.TextInput()

    # def clean(self):
    #     cl

    # def clean_organ_bezopasnosti(self):
    #         organ_bezopasnosti=self.organ_bezopasnosti
    #         print(organ_bezopasnosti, " ОРГАН+++")
    #         # # As shown in the above answer.
    #         # instance = getattr(self, 'instance', None)
    #         # if instance:
    #         #     return instance.organ_bezopasnosti
    #         # else:
    #         return organ_bezopasnosti

class BaseVigruzkaFormSet(forms.BaseModelFormSet):
    def __init__(self, *args, **kwargs):
        super(BaseVigruzkaFormSet, self).__init__(*args, **kwargs)
        # nnn=PoletModel.objects.last()
        # nnn1=nnn.id
        # self.queryset=ModelZagruzka.objects.filter(polet)
        # self.queryset=PoletModel.objects.filter()
    #     marshrut=kwargs.pop('marshrut')

    class Meta:
        model = ModelVigruzka
        fields = '__all__'



class FormVigruzka(forms.ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ ПОСАДКИ А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""

    class Meta:
            model = ModelVigruzka
            fields = '__all__'
            widgets={
                'organ_bezopasnosti': forms.Select(attrs={'readonly': 'readonly'}),
                'marshrut':forms.Select(attrs={'readonly': 'readonly'}),
                'kol_gruza_vigruzeno': forms.TextInput(attrs={'placeholder': 'Введите груз в кг'}),
                'kol_passazirov_vigruzeno':forms.TextInput(attrs={'placeholder': 'Введити количество сотрудников= '}),
                # 'kol_passazirov': forms.TextInput(attrs={'placeholder': 'Введити количество сотрудников '}),
                # 'rubric': forms.TextInput(attrs={'placeholder': 'Введити количество '})
            }
