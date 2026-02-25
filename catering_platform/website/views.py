from django.shortcuts import render

# Create your views here.
# HOMEPAGE
from django.shortcuts import render
from services.models import MenuItem, RentalItem

def home(request):
    featured_menus = MenuItem.objects.filter(is_available=True)[:6]
    rentals = RentalItem.objects.all()[:6]

    return render(request, "website/home.html", {
        "featured_menus": featured_menus,
        "rentals": rentals,
    })
    
# CATERING MENU PAGE
from services.models import MenuCategory

def menu(request):
    categories = MenuCategory.objects.prefetch_related('menuitem_set')
    return render(request, "website/menu.html", {"categories": categories})


# RENTAL CATALOG PAGE
from services.models import RentalCategory

def rentals(request):
    categories = RentalCategory.objects.prefetch_related('rentalitem_set')
    return render(request, "website/rentals.html", {"categories": categories})



