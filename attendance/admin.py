from django.contrib import admin
from classes.models import Attendance

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('member', 'fitness_class', 'attended', 'marked_at')
    list_filter = ('attended', 'fitness_class')
    search_fields = ('member__email', 'fitness_class__name')
