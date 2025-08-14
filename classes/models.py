from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL

class FitnessClass(models.Model):
    CLASS_TYPE_CHOICES = (
        ('yoga', 'Yoga'),
        ('zumba', 'Zumba'),
        ('cardio', 'Cardio'),
        ('strength', 'Strength Training'),
    )

    name = models.CharField(max_length=50, choices=CLASS_TYPE_CHOICES)
    description = models.TextField(blank=True)
    instructor = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, limit_choices_to={'role': 'staff'})
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    capacity = models.PositiveIntegerField(default=20)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - {self.date} ({self.start_time} - {self.end_time})"


class ClassBooking(models.Model):
    fitness_class = models.ForeignKey(FitnessClass, on_delete=models.CASCADE, related_name='bookings')
    member = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'member'})
    booked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.member.email} booked {self.fitness_class.name}"


class Attendance(models.Model):
    fitness_class = models.ForeignKey(FitnessClass, on_delete=models.CASCADE, related_name='attendance')
    member = models.ForeignKey(User, on_delete=models.CASCADE)
    attended = models.BooleanField(default=False)
    marked_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('fitness_class', 'member')

    def __str__(self):
        return f"{self.member.email} - {self.fitness_class.name} - {'Present' if self.attended else 'Absent'}"
