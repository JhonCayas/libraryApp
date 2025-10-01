from django.shortcuts import render
from .models import Book, Category

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def catalog(request):
    q = request.GET.get('q')
    if q:
        books = Book.objects.filter(title__icontains=q)
    else:
        books = Book.objects.all()
    categories = Category.objects.all()
    return render(request, 'catalog.html', {'books': books, 'categories': categories})

def borrow(request):
    return render(request, 'underConstruction.html')

def returns(request):
    return render(request, 'underConstruction.html')
