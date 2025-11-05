from django.shortcuts import render
from .models import notes
# Create your views here.
def self (request):
    if request.method == 'POST':
        name = request.POST['name']
        price = request.POST['price']
        notes.objects.create(name=name,price=price)
        
    note = notes.objects.all()
    return render (request,'index.html',{'notes':note})