# from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from .forms import BookingForm
from .models import Menu



# Create your views here.
def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def book(request):
    form = BookingForm()
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            # Redirect after a successful POST so a page refresh doesn't
            # submit the same booking again.
            return redirect('book')
    context = {'form':form}
    return render(request, 'book.html', context)

# Add your code here to create new views
def menu(request):
    menu_data = Menu.objects.all()
    return render(request, 'menu.html', {'menu': menu_data})

def display_menu_iteam(request,pk= None):
    if pk:
        menu_iteam = get_object_or_404(Menu, pk=pk)

    else:
        menu_iteam =""
    return render(request,'menu_iteam.html',{'menu_iteam':menu_iteam})
