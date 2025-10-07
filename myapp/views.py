from django.shortcuts import render

class Home(View):
  def get(request):
    return render(request, 'home.htlm')
  def post(request, data):
    

# Create your views here.
