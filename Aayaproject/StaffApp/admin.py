from django.contrib import admin
from .models import MusicalModel

# Register your models here.
# @admin.register(MusicalModel)
class ProductsAdminModel(admin.ModelAdmin):
    list_display = ('Name','Brand','Category','Price','Rating','Free_delivery')
    list_filter = ('Category','Free_delivery')
    search_fields = ('Name','Brand',)

admin.site.register(MusicalModel, ProductsAdminModel)