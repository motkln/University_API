from django.db import models


class University(models.Model):
    name = models.CharField(max_length=200)
    country = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.name} in {self.country}"


class Course(models.Model):
    title = models.CharField()
    description = models.CharField(max_length=10000)

    def __str__(self):
        return f"{self.title} - {self.description[:20]}"


class UniversityCourse(models.Model):
    university = models.ForeignKey(University, on_delete=models.CASCADE, related_name='courses')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="universities")
    semestr = models.CharField()
    duration_week = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.semestr} lasts {self.duration_week}"

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['course', 'semestr'], name='unique course in semestr')]
