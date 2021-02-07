from django.forms import ModelForm, inlineformset_factory
from app.models import Company, CompanyImage
class AddCompanyForm(ModelForm):
    class Meta:
        model = Company
        fields = '__all__'
        #exclude = ['user']

CompanyFormSet = inlineformset_factory(Company, CompanyImage, fields = '__all__')