from django.forms import modelformset_factory
from django.forms import BaseModelFormSet
from app.models.model_polet_class import Marshrut_model, Polet_perevozka_model

class BaseAuthorFormSet(BaseModelFormSet):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.queryset = Polet_perevozka_model.objects.all()

#MarshrutFormset=Marshrut(queryset=Marshrut_model.objects.all())
Marshrut= modelformset_factory(Polet_perevozka_model, fields="__all__", formset=BaseAuthorFormSet)
print(Marshrut)