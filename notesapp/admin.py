from django.contrib import admin

# Register your models here.
from .models import Notes

class NoteAdmin(admin.ModelAdmin):
    list_display = ['note_name','date_at_created','time_at_created']
    search_fields = ['note_name']
    
admin.site.register(Notes,NoteAdmin)

    
    
    