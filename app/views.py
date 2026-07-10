from django.shortcuts import render
from django.utils.translation import gettext as _

# Create your views here.

def main(request):
    output = _("Welcome to my site Kacper!")
    print(request.LANGUAGE_CODE)
    return render(request, 'app/base.html', {'message': output})