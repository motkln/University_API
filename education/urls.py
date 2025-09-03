from rest_framework.routers import DefaultRouter
from . import views
from django.urls import path,include


router = DefaultRouter()
router.register("universities", views.UniversityViewSet)
router.register("courses", views.CourseViewSet)
router.register("university_courses", views.UniversityCourseViewSet)

urlpatterns = [
    path("",include(router.urls))
]