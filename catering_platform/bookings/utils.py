from .models import Booking

def is_date_available(event_date):
    return not Booking.objects.filter(
        event__event_date=event_date,
        status__in=["pending", "confirmed"]
    ).exists()


from services.models import MenuItem, RentalItem

def calculate_quote(menu_ids, rental_ids, guest_count):
    menu_total = sum(
        item.price_per_person * guest_count
        for item in MenuItem.objects.filter(id__in=menu_ids)
    )
    rental_total = sum(
        item.price for item in RentalItem.objects.filter(id__in=rental_ids)
    )
    return menu_total + rental_total