from django.forms.models import ModelForm, inlineformset_factory
from django.forms import BaseModelFormSet
from app.models.model_polet_class import Polet_perevozka_model, Marshrut_model


class AddPoletForm(ModelForm):
    class Meta:
        model = Polet_perevozka_model
        fields = '__all__'
        # exclude = ['user']


# class BaseAuthorFormSet(BaseModelFormSet):
#     def __init__(self, *args, **kwargs):
#         super(BaseAuthorFormSet, self).__init__(*args, **kwargs)
#         #self.queryset = Company.objects.all()


#  AuthorFormSet(queryset=Author.objects.none())
PoletFormSet = inlineformset_factory(Polet_perevozka_model, Marshrut_model,
                                       fields='__all__', exclude=['marshrut_is_save',],extra=3)  # , formset=BaseAuthorFormSet
# exclude=('birth_date',)
# AuthorFormSet = modelformset_factory(Author, form=AuthorForm)
