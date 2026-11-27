from django.contrib import admin
from .models import Prediction, Property, PropertyImage

admin.site.register(Prediction)

class PropertyImageInline(admin.TabularInline):
    model = PropertyImage
    extra = 0

@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ('title', 'location', 'price', 'seller', 'is_active', 'created_at')
    list_filter = ('is_active', 'furnishing', 'ownership', 'location')
    search_fields = ('title', 'location', 'contact_name', 'contact_phone')
    inlines = [PropertyImageInline]
