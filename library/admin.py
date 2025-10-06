from django.contrib import admin
from .models import Book, Review, Category

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title','author','category')
    search_fields = ('title','author')
    list_filter = ('category',)

admin.site.register(Review)
admin.site.register(Category)
