from django.shortcuts import render
from app.forms import AddCompanyForm, CompanyFormSet
from app.models import Company
from django.views.generic import CreateView
# Create your views here.
class CompanyCreate(CreateView):
    model = Company
    template_name = 'add_company.html'
    form_class = AddCompanyForm
    success_url = '/orders'

    def get(self, request, *args, **kwargs):
        """
        Handles GET requests and instantiates blank versions of the form
        and its inline formsets.
        """
        self.object = None
        form_class = self.get_form_class()
        form = self.get_form(form_class)
        company_form = CompanyFormSet()
        return self.render_to_response(
            self.get_context_data(form=form,
                                  company_form=company_form))

    def post(self, request, *args, **kwargs):
        """
        Handles POST requests, instantiating a form instance and its inline
        formsets with the passed POST variables and then checking them for
        validity.
        """
        self.object = None
        form_class = self.get_form_class()
        form = self.get_form(form_class)
        company_form = CompanyFormSet(self.request.POST)
        if (form.is_valid() and company_form.is_valid()):
            return super(CompanyCreate, self).form_valid(form)
        else:
            return self.form_invalid(form, company_form)

    def form_valid(self, form, company_form):
        """
        Called if all forms are valid. Creates a Recipe instance along with
        associated Ingredients and Instructions and then redirects to a
        success page.
        """
        self.object = form.save()
        company_form.instance = self.object
        company_form.instance.user = self.request.user
        company_form.save()
        return HttpResponseRedirect(self.get_success_url())

    def form_invalid(self, form, company_form):
        """
        Called if a form is invalid. Re-renders the context data with the
        data-filled forms and errors.
        """
        return self.render_to_response(
            self.get_context_data(form=form,
                                  company_form=company_form))