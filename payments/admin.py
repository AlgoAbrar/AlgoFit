from django.contrib import admin
from .models import Payment

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('member', 'subscription', 'amount', 'status', 'paid_at', 'transaction_id')
    list_filter = ('status',)
    search_fields = ('member__email', 'transaction_id')
