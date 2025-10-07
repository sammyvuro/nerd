from django.shortcuts import render
from django.views import View

class Home(View):
    def get(request):
        return render(request, 'home.html')

# Create your views here.
