from django import forms

from django import forms

from app.models.model_poezdka import ModelAvTehnik, ModelVoditel, ModelResursTOB
from app.data.organ_nomer import ap_tekushi

class FormAvTeshika(forms.ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О Авто"""

    class Meta:
        model = ModelAvTehnik
        fields="__all__"



class FormVoditel(forms.ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О Водителе"""
    class Meta:
        model = ModelVoditel
        fields = "__all__"


class FormResurs(forms.ModelForm):
    """ ФУНКЦИЯ ФОРМЫ БАЗЫ ДАННЫХ О Авто"""
    # , choices = ModelAvTehnik.objects.filter(av_podrazd=ap_tekushi)
    # tip_vs=forms.ChoiceField(initial=ModelAvTehnik.objects.filter(av_podrazd=ap_tekushi))
    def __init__(self, *args, **kwargs):
        super(FormResurs, self).__init__(*args, **kwargs)
        self.fields['tip_vs'].inizial=ModelAvTehnik.objects.filter(av_podrazd=ap_tekushi)

    class Meta:
        model = ModelResursTOB
        fields="__all__"
        widgets={
              'tip_vs':forms.Select(),

        }
