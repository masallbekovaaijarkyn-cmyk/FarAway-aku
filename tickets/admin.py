from django.contrib import admin
from .models import Ticket

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ('origin', 'destination', 'depart_date', 'return_date', 'price', 'airline', 'flight_type')
    search_fields = ('origin', 'destination', 'airline')
    list_filter = ('flight_type', 'airline', 'depart_date')
