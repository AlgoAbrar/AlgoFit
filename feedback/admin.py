from django.contrib import admin
from .models import Feedback

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('member', 'fitness_class', 'rating', 'created_at')
    list_filter = ('rating',)
    search_fields = ('member__email', 'fitness_class__name')
