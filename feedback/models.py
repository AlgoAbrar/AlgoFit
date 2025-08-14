from django.db import models
from django.conf import settings
from classes.models import FitnessClass

User = settings.AUTH_USER_MODEL

class Feedback(models.Model):
    fitness_class = models.ForeignKey(FitnessClass, on_delete=models.CASCADE, related_name='feedbacks')
    member = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'member'})
    rating = models.IntegerField(default=5)  # 1-5 stars
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('fitness_class', 'member')

    def __str__(self):
        return f"{self.member.email} - {self.fitness_class.name} ({self.rating})"
