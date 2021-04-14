from django.forms import BaseModelFormSet
from app.models.model_polet_class import Polet_perevozka_model,Marshrut_model
from django.contrib.auth.models import User

from django import forms


class LoginForm(forms.ModelForm):
    password=forms.CharField(widget=forms.PasswordInput)
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['user'].label='Логин'
        self.filds["password"].label="Пароль"
    def clean(self):
        username=self.cleaned_data["username"]
        password=self.cleaned_data["lastname"]
        # если пользователь отсутствует в бд User то
        # выводим ошибку формы
        if not User.objects.filter(username=username).exists():
            raise forms.ValidationError(f"Пользователя {username} нет в базе")
        # далее если пользователь был найден в бд
        # то считывем его данные из бд User
        user=User.objects.filter(username=username).first()
        # если в бд существует такая запись  то входи в условие
        if user:
            # если введенный пароль не соответствует значению в бд
            if not user.check_password(password):
                raise forms.ValidationError("Неверный пароль")
        # если все условия проверки выполнены возвращаем
        # клин_дата
        return  self.cleaned_data




class FormPolet(forms.ModelForm):
    class Meta:
        model = Polet_perevozka_model

        fields = ['renewal_date', "vremia_nazala",'reg_nomer',  'av_podrazd', 'kvs',
                  'organ_bezopasnosti','zadaza_shastnaia','obshi_nalet','kol_posadok','poputno','kol_poputo_organov','toplivo']
        # русификация названия полей

        labels = {

            "renewal_date": 'Дата выезда фактическое (UTS)!',
            'reg_nomer': 'Регистрационный номер или другое ',
        }
    def __init__(self, *args, **kwargs):
    #         # ИНЦИЦЛИЗИРУЕМ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ РОДИТЕЛЯ
        super(FormPolet, self).__init__(*args, **kwargs)
    #         # УСТАНАВЛИВАЕМ ЗНАЧЕНИЕ ПОЛЯ 'polet' НА ПОСЛЕДНЕЕ ВВЕДЕННОЕ
    #         # ЗНАЧЕНИЕ В БАЗУ
    #         self.fields['polet'].initial = Polet_perevozka_model.objects.last()
        if self.fields['poputno']==False:
            self.fields['kol_poputo_organov'].disabled = True
    #         self.fields['polet'].disabled=True # делаем поле не редактируемым (что бы пользователь случайно не нарушил связи)

class FormPolet1(forms.ModelForm):
    class Meta:
        model = Polet_perevozka_model

        fields = ['renewal_date', "vremia_nazala",'reg_nomer',  'av_podrazd', 'kvs',
                  'organ_bezopasnosti','zadaza_shastnaia','obshi_nalet','kol_posadok','poputno','kol_poputo_organov','toplivo']
        # русификация названия полей

        labels = {

            "renewal_date": 'Дата выезда фактическое (UTS)!',
            'reg_nomer': 'Регистрационный номер или другое ',
        }
    def __init__(self, *args, **kwargs):
    #         # ИНЦИЦЛИЗИРУЕМ НАЧАЛЬНЫЕ ЗНАЧЕНИЯ РОДИТЕЛЯ
        super(FormPolet1, self).__init__(*args, **kwargs)
        self.fields['kol_posadok'].disabled = True
        self.fields['kol_poputo_organov'].disabled = True

    #     if self.fields['poputno']==False:
    #         self.fields['kol_poputo_organov'].disabled = True
    # #         self.fields['polet'].disabled=True # делаем поле не редактируемым (что бы пользователь случайно не нарушил связи)

class FormMarshrut(forms.ModelForm):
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