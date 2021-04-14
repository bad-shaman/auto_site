from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column, Fieldset, Div, \
    Field
from crispy_forms.bootstrap import Field, InlineRadios, TabHolder, Tab
from django import forms


from app.models.model_polet import ModelZagruzka, ModelVigruzka, PoletModel, MarshrutModel

class BaseZagruzkaFormSet(forms.BaseModelFormSet):
    def __init__(self, *args, **kwargs):
        super(BaseZagruzkaFormSet, self).__init__(*args, **kwargs)


    # def add_fields(self, form, index):
    #     super(BaseZagruzkaFormSet, self).add_fields(form, index)
    #     form.fields["Помощь"] = forms.CharField(required=True)



    class Meta:
        model = ModelZagruzka
        fields = '__all__'

class FormZagruzka(forms.ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ ВЗЛЕТА А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""
    # ФУНКЦИЯ ИНЦИЦИАЛИЗИРУЕТ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ ФОРМЫ
    def __init__(self, *args, **kwargs):
        #ИНЦИЦЛИЗИРУЕМ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ РОДИТЕЛЯ
        super(FormZagruzka, self).__init__(*args, **kwargs)
        # self.initial['organ_bezopasnosti'] = self.instance.organ_bezopasnosti
        # self.initial[' marrhr'] = self.organ_bezopasnosti
     # this helper object allows us to customize form
        self.helper = FormHelper()

        # form tag attributes
        self.helper.form_class = 'form-horizontal'
        self.helper.form_method = 'post'
        # self.helper.form_action = reverse('contact_admin')
        self.helper.form_tag = False
        # twitter bootstrap styles
        self.helper.help_text_inline = True
        self.helper.html5_required = True
        self.helper.label_class = 'col-sm-2 control-label'
        self.helper.field_class = 'col-sm-10'
        self.helper.help_text_inline = True
        self.helper.html5_required = True
        self.helper.label_class = 'col-sm-2 control-label'
        self.helper.field_class = 'col-sm-10'

        # self.helper.layout = Layout(
        #     Column('marshrut'),
        #     Fieldset('marshrut',
        #              Field('organ_bezopasnosti', placeholder='Your first name', css_class="some-class")),
        #              # Div('kol_gruza_zagruzeno', title="Your last name"), ),
        #     Fieldset('kol_gruza_zagruzeno', 'kol_passazirov_zagruzeno', style="color: brown;"),
        #     InlineRadios('color'),)
            # TabHolder(Tab('Address', 'address'),
            #           Tab('More Info', 'more_info')))


        # form buttons
        self.helper.add_input(Submit('send_button', u'Отправить'))
    # organ_bezopasnosti=forms.ChoiceField()
    # marshrut=forms.ModelChoiceField(queryset=MarshrutModel.objects.all())
    class Meta:
        model = ModelZagruzka
        fields = '__all__'
        # 'readonly': 'readonly''disabled': 'disabled'
        widgets={
            'organ_bezopasnosti': forms.Select(attrs={'readonly': 'readonly'}),
            'marshrut':forms.Select(attrs={'readonly': 'readonly'}),
            'kol_gruza_zagruzeno': forms.TextInput(attrs={'placeholder': 'Введите груз в кг'})
        }

        # marrhr = forms.TextInput()
    def clean_organ_bezopasnosti(self):
            organ_bezopasnosti=self.cleaned_data["organ_bezopasnosti"]
            print(organ_bezopasnosti)
            # # As shown in the above answer.
            # instance = getattr(self, 'instance', None)
            # if instance:
            #     return instance.organ_bezopasnosti
            # else:
            return organ_bezopasnosti


class BaseVigruzkaFormSet(forms.BaseModelFormSet):
    def __init__(self, *args, **kwargs):
        super(BaseVigruzkaFormSet, self).__init__(*args, **kwargs)

    class Meta:
        model = ModelVigruzka
        fields = '__all__'



class FormVigruzka(forms.ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О ВРЕМЕНИ ПОСАДКИ А ТАКЖЕ ИНИЦИАЛИЗАЦИИ НАЧАЛЬНЫХ ЗНАЧЕНИЙ"""
    organ_bezopasnosti = forms.TextInput()
    class Meta:
            model = ModelVigruzka
            fields = '__all__'
            # widgets={
            # 'organ_bezopasnosti': forms.TextInput(attrs={'readonly': 'readonly'}),
            # 'marshrut':forms.TextInput(attrs={'readonly': 'readonly'}),
            # 'kol_gruza_zagruzeno': forms.TextInput(attrs={'placeholder': 'Введите груз в кг'})
            # }


#     # def clean(self):
#     #    data = self.cleaned_data
#     #    self.dd = data['polet']
#     #    nn = self.dd.id
#     #    data = self.dd.renewal_date
#     #    data_2 = self.dd.vremia_nazala
#     #    nomer = self.dd.reg_nomer
#     #    ddd = polet_utoshnenie()
#     #    form=polet_form_utoshnenie()
#     #    ddd.vremia_nazal = data_2
#     #    ddd.renewal_dat = data
#     #    ddd.reg_nome = nomer
#     #    #polet = polet_utoshnenie()
#     #    #polet.renewal_dat = data
#     #    form.renewal_dat=data
#     #    form.vremia_nazal=data_2
#     #    form.reg_nome=nomer
#
#     # form.save()
#     # polet.save()
#     # data['renewal_date']=data
#     #    print('дата____', data, '_время взлета', data_2, " номер", nomer)
#     #    return
#     # ddd = polet_obshee.objects.last()
#     # idd = ddd.id
#     # nnnn=list(polet_utoshnenie.objects.filter(polet_id=idd))
#     # print(nnnn,'+++++++',idd)
#     # polet_list = forms.ModelChoiceField(queryset=polet_utoshnenie.objects.filter(polet_id=idd),
#     #                               label='Выполненые полеты',required=False,
#     #                               help_text='Сведения о полете!',
#     #                               widget=forms.widgets.Select(attrs={'size': 24}))
#
#     # ddd = Polet_obshee.objects.all().last().id
#     # данный метод в автомате инициализирует в поле 'polet' последнее значение поля в
#     # таблице polet_obshee, таким образом выставляет последнее значение и упрощает поиск
#
#     # ФУНКЦИЯ ИНЦИЦИАЛИЗИРУЕТ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ ФОРМЫ
#     def __init__(self, *args, **kwargs):
#         #ИНЦИЦЛИЗИРУЕМ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ РОДИТЕЛЯ
#         super(polet_form_utoshnenie, self).__init__(*args, **kwargs)
#         # УСТАНАВЛИВАЕМ ЗНАЧЕНИЕ ПОЛЯ 'polet' НА ПОСЛЕДНЕЕ ВВЕДЕННОЕ
#         # ЗНАЧЕНИЕ В БАЗУ
#         self.fields['polet'].initial = polet_obshee.objects.last()
#         ddd = polet_obshee.objects.last()
#         # ДЕЛАЕМ СКРЫТЫМИ ПОЛЯ 'renewal_dat''vremia_nazal' 'reg_nome'
#         # ПОЛЯ ПРИСУТСТВУЮ НО ПОЛЬЗОВАТЕЛЬ ИХ НЕ ВИДИТ, НЕОБХОДИМО ЕСЛИ
#         # ВДРУГ ДАННЫЕ ПОЛЯ ПОНАДОБЯТЬСЯ В РЕЖИМЕ ОТЛАДКИ
#         self.fields['renewal_dat'].widget=forms.HiddenInput()
#         self.fields['vremia_nazal'].widget=forms.HiddenInput()
#         self.fields['reg_nome'].widget=forms.HiddenInput()
#
#         #data = ddd.renewal_date
#         #vremia_naz = ddd.vremia_nazala
#         #data = ddd.renewal_date
#         #nomer = ddd.reg_nomer
#         #vremia = ddd.vremia_nazala
#         #idd = ddd.id
#         # print(nomer, '++_______', idd)
#         #self.fields['reg_nome'].initial = nomer
#         #self.fields['renewal_dat'].initial = data
#         #self.fields['vremia_nazal'].initial = vremia
#         # nnnn=list(polet_utoshnenie.objects.filter(polet_id=idd))
#         # print(nnnn,'@@@@')
#         # ss=[]
#         # ss.append(nnnn)
#         # self.fields['polet_list'].initial = ss
#
#         # self.fields['polet_list'].queryset=polet_utoshnenie.objects.filter(polet_id=idd)
#
#     # polet_list = forms.CharField(help_text='Сведения о полете!', label='Выполненые полеты',
#     #                             widget=forms.TextInput(attrs={'size': 250}))
#     #renewal_dat = forms.DateField(widgets=forms.HiddenInput())
#     class Meta:
#         model = polet_utoshnenie
#         # sss=add_polet.get_queryset
#         # print(sss,'___')
#         # polet = forms.ModelChoiceField(queryset=polet_utoshnenie.objects.all())
#
#         fields = ['renewal_dat','vremia_nazal','reg_nome','polet', 'zadaza', "organ_bezopasnost", "vremia_vzleta",
#                   'vremia_sutok',
#                   "vremia_posadki", 'kolizestvo_passagirov', 'gruz', 'punkt_1', 'punkt_2']
#         # русификация названия полей
#         # polet = forms.ModelChoiceField(queryset=Polet.objects.get(pk=Polet_obshee.objects.all().last().id),
#         #                               label='Выполненые полеты',
#         #                               help_text='Сведения о полете!',
#         #                               widget=forms.widgets.Select(attrs={'size': 24}))
#
#         #'renewal_dat', 'vremia_nazal', 'reg_nome',
#         #exclude=('renewal_dat','vremia_nazal','reg_nome')
#         labels = {
#             'renewal_dat': 'Дата вылета',
#             'vremia_nazal': 'Время начала',
#             'polet': ' Вылет сведения которого уточняються выполнявшее задачу',
#             "organ_bezopasnost": 'орган безопасности',
#             'vremia_vzleta': 'Время взлета фактическое (UTS)!',
#             'vremia_sutok': 'время суток',
#
#             'Zadaza': 'Задача на участке полета',
#             'kolizestvo_passagirov': 'Количество пасажиров',
#             'gruz': "Количнство груза (кг)"
#         }
#         # определяет по каким полям будет осуществляться сортировка
#         ordering = ['id']
#
#     CHOICES = [('АП', 'Авиационное подразделение'), ('ПО', 'Пограничный орган'), ('ТОБ', 'территориальный орган'), ]
#     choice_field = forms.ChoiceField(widget=forms.RadioSelect, choices=CHOICES,
#                                      label='Орнан безопасности в интересах которого выполнялся полет')
#     # 'queryset=Polet_obshee.objects.all()' выбирает все значения из
#     # таблицы 'widget=forms.widgets.CheckboxSelectMultiple(attrs={'size': 24})' виджет для отобажения данных в
#     # виде списка, "required=False ' указывает что данный парамет не обязателен
#
#     # Polet1 = forms.ModelChoiceField(queryset=polet_utoshnenie.objects.all(), required=False,
#     #                               label='Выполненые полеты',
#     #                               help_text='Сведения о полете!',
#     #                               widget=forms.widgets.Select(attrs={'size': 24}))
#
#     organ_bezopasnost = forms.CharField(widget=forms.Select(choices=organ))
#
#     # organ_bezopasnost = forms.CharField(default='ПУ по РК', max_length=60,
#     #                                     verbose_name=" В чьих интресах выполнялась задача",
#     #                                     choices=organ)
#     # выбор последнего элемента id в таблице Polet_obshee
#     # ddd = Polet_obshee.objects.all().last ().id
#     # print(ddd,'___________')
#
#     # Polet = forms.ModelChoiceField(queryset=Polet.objects.all(),
#     #                               label='Выполненые полеты',
#     #                               help_text='Сведения о полете!',
#     #                               widget=forms.widgets.Select(attrs={'size': 24}))
#
#
#     def clean(self):
#         #value=super.(polet_form_utoshnenie,self).clean(value)
#         data=self.cleaned_data
#         value = self.cleaned_data['polet']
#         polet=data.get('polet')
#         renewal_date =value.renewal_date
#         vremia_nazal=value.vremia_nazala
#         reg_nome=value.reg_nomer
#         data['renewal_dat']=renewal_date
#         data['vremia_nazal']=vremia_nazal
#         data['reg_nome'] = reg_nome
#         print(renewal_date, '_________',reg_nome)
#         zadaza=data.get('zadaza')
#
#         organ_bezopasnost=data.get('organ_bezopasnost')
#         vremia_vzleta = data.get('vremia_vzleta')
#         vremia_sutok = data.get('vremia_sutok')
#         vremia_posadki = data.get('vremia_posadki')
#         kolizestvo_passagirov = data.get('kolizestvo_passagirov')
#         gruz = data.get('gruz')
#         #punkt_1 = data.get('punkt_1')
#         #punkt_2 = data.get('punkt_2')
#         return data
#     '''polet = self.cleaned_data['polet']
#         zadaza=self.cleaned_data['zadaza']
#         organ_bezopasnost=self.cleaned_data['organ_bezopasnost']
#         vremia_vzleta=self.cleaned_data['vremia_vzleta']
#         vremia_sutok=self.cleaned_data['vremia_sutok']
#         vremia_posadki=self.cleaned_data['vremia_posadki']
#         kolizestvo_passagirov=self.cleaned_data['kolizestvo_passagirov']
#         gruz = self.cleaned_data['gruz']
#         punkt_1 = self.cleaned_data['punkt_1']
#         punkt_2 = self.cleaned_data['punkt_2']
#
#         print(polet.reg_nomer, organ_bezopasnost)
#        '''
#
#     '''def clean_polet(self):
#         value = self.cleaned_data['polet']
#         dd = value.renewal_date
#
#         dddd = polet_utoshnenie()
#         dddd.renewal_dat = value.renewal_date
#         dddd.vremia_nazal = value.vremia_nazala
#         dddd.reg_nome = value.reg_nomer
#         dddd.polet_id = value.id
#         print(dd, '+++++', dddd.reg_nome, '__', dddd.vremia_nazal, '__', dddd.renewal_dat)
#         #dddd.save()
#         return value
# '''
