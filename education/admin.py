from .models import University,UniversityCourse,Course
from django.contrib import admin


@admin.register(University)
class UniversityAdmin(admin.ModelAdmin):
    list_display = ('name','country')

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title','description')


@admin.register(UniversityCourse)
class UniversityCoureseAdmin(admin.ModelAdmin):
    list_display = ('university','course','semestr','duration_week')
    list_filter = ('university','course','semestr','duration_week')
    search_fields = ('university','course','semestr','duration_week')
