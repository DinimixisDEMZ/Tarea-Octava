from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'user', 'is_done')
    list_filter = ('is_done', 'user')
    search_fields = ('title', 'description', 'user__username')
from django.contrib import admin

# Register your models here.
