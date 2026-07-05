from django.contrib import admin
from .models import UserData

@admin.register(UserData)
class UserDataAdmin(admin.ModelAdmin):
    """
    Admin configuration for UserData model.
    """
    # Fields to display in the list view
    list_display = ('title', 'author_name', 'created_date', 'is_published')
    
    # Fields that can be used to filter the data
    list_filter = ('is_published', 'created_date')
    
    # Fields that can be searched
    search_fields = ('title', 'content', 'author_name')
    
    # Fields that can be edited directly in the list view
    list_editable = ('is_published',)
    
    # Pagination
    list_per_page = 20