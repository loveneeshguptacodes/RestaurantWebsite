from django.shortcuts import render, redirect
from django.db.models import Q
from .models import MenuItem, Reservation

def home(request):
    return render(request, 'home.html')

def menu(request):
    query = request.GET.get('q')
    category = request.GET.get('category')

    items = MenuItem.objects.all()
    if query:
        items = items.filter(Q(name__icontains=query) | Q(description__icontains=query))
    if category and category != "All":
        items = items.filter(category=category)

    categories = ['All', 'Starters', 'Main Course', 'Desserts', 'Drinks']
    return render(request, 'menu.html', {'items': items, 'query': query, 'category': category, 'categories': categories})

def history(request):
    return render(request, 'history.html')

def contact(request):
    return render(request, 'contact.html')

def dinein(request):
    reservations = Reservation.objects.all().order_by('-date')[:5]
    if request.method == 'POST':
        Reservation.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            date=request.POST.get('date'),
            time=request.POST.get('time'),
            num_people=request.POST.get('num_people'),
        )
        return redirect('dinein')
    return render(request, 'dinein.html', {'reservations': reservations})
