from django.shortcuts import render
from django.shortcuts import HttpResponse
from django.views import  View
from .forms import regervation_form
# Create your views here.
def hello(request):
    return HttpResponse("hello")

class Hi(View):
    def get(self, request):
        return HttpResponse("Hi")
    
def home(request):
    form = regervation_form()
    if request.method == 'POST':
        form = regervation_form(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("success")
        
    return render(request, 'index.html', {'form': form})