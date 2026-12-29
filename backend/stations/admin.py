from django.contrib import admin
from .models import Station
@admin.register(Station)
class StationAdmin(admin.ModelAdmin):
 list_display=('name','address','power_kw','price_per_kwh','is_active')
 list_filter=('is_active',)
 search_fields=('name','address')
