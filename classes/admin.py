from django.contrib import admin
from .models import FitnessClass, ClassBooking, Attendance

@admin.register(FitnessClass)
class FitnessClassAdmin(admin.ModelAdmin):
    list_display = ('name', 'date', 'start_time', 'end_time', 'instructor', 'capacity')
    search_fields = ('name', 'instructor__email')

@admin.register(ClassBooking)
class ClassBookingAdmin(admin.ModelAdmin):
    list_display = ('member', 'fitness_class', 'booked_at')
    search_fields = ('member__email', 'fitness_class__name')

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('member', 'fitness_class', 'attended', 'marked_at')
    list_filter = ('attended',)
