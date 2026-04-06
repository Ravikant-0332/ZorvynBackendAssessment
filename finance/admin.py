from django.contrib import admin
from .models import Transaction


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    # The columns that will show up in the main list view
    list_display = ('id', 'transaction_type', 'amount', 'category', 'user', 'date')

    # Adds a sidebar to filter by these fields
    list_filter = ('transaction_type', 'category', 'date')

    # Adds a search bar at the top to search within these fields
    search_fields = ('notes', 'category', 'user__username')

    # Default ordering in the admin view
    ordering = ('-date', '-created_at')