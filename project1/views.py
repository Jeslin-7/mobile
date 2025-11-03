from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import Person
from .models import mobile
from .form import mobilesForm


# Create your views here.
def home_page(request):
       details=[{
        'name':'John',
        'age':23,
        'palce':'kanyakumari'
    }]
       return render(request, 'home.html',{'details':details})

def about_page(request):
 
    return render(request,'about.html')

def data_page(request):
      data = mobile.objects.all()
      return render(request,'data.html',{'data':data})

def delete_data(request,id):
      data= get_object_or_404 (mobile,id=id)
      data.delete()
      return redirect('data')
      
def view_data(request,id):
      data= get_object_or_404 (mobile,id=id)
      return render(request,'data-view.html',{'data':data})
      
def edit_mobile(request, id):
    product = mobile.objects.get(id=id)
    
    if request.method == 'POST':
        form = mobilesForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('data')
    else:
        form = mobilesForm(instance=product)
    
    return render(request,'edit-mobile.html', {'form': form})
