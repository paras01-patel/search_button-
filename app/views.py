from django.shortcuts import render
from django.db.models import Q
from .models import Product

def search(request):
    query = request.GET.get("q")

    if query:
        products = Product.objects.filter(
            Q(name__icontains=query) |
            Q(category__icontains=query) |
            Q(description__icontains=query)
        )
    else:
        products = Product.objects.all()

    return render(request, "search.html", {
        "products": products,
        "query": query,
    })

def home(req):
    return render(req,'home.html')