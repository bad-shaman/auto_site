from django.forms.models import ModelForm,inlineformset_factory
from django.forms import BaseModelFormSet
from .models import Company, CompanyImage
class AddCompanyForm(ModelForm):
    class Meta:
        model = Company
        fields = '__all__'
        exclude = ['user']

# class BaseAuthorFormSet(BaseModelFormSet):
#     def __init__(self, *args, **kwargs):
#         super(BaseAuthorFormSet, self).__init__(*args, **kwargs)
#         #self.queryset = Company.objects.all()


#  AuthorFormSet(queryset=Author.objects.none())
CompanyFormSet = inlineformset_factory(Company, CompanyImage, fields = '__all__')#, formset=BaseAuthorFormSet
# exclude=('birth_date',)
#AuthorFormSet = modelformset_factory(Author, form=AuthorForm)