from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product_title", "product_sku", "unit_price", "quantity", "line_total")

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("order_number", "email", "status", "total", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("order_number", "email", "first_name", "last_name", "company")
    readonly_fields = ("order_number", "subtotal", "shipping", "total", "created_at")
    inlines = [OrderItemInline]
