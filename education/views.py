from rest_framework.viewsets import ModelViewSet
from .models import UniversityCourse, University, Course
from .serializers import UniversitySerializer, CourseSerializer, UniversityCourseSerializer, UniversityDetailsSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.filters import OrderingFilter, SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Avg

class UniversityViewSet(ModelViewSet):
    queryset = University.objects.all()
    serializer_class = UniversitySerializer


    @action(detail=True, url_path="courses", methods=["GET"], serializer_class=UniversityDetailsSerializer)
    def get_courses(self, request, pk=None):
        university = self.get_object()
        courses = university.courses.all()
        serializer = self.get_serializer(courses, many=True)

        return Response(serializer.data)

    @action(detail=True, url_path="course-stats", methods=["GET"])
    def get_stats(self, request, pk=None):
        university = self.get_object()
        courses = university.courses.all()
        courses_quantity = courses.count()
        avg_duration = courses.aggregate(avg_dur=Avg("duration_week"))["avg_dur"]


        return Response({
            "quantity_of_courses":courses_quantity,
            "average_duration_courses":avg_duration
        })




class CourseViewSet(ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer


class UniversityCourseViewSet(ModelViewSet):
    queryset = UniversityCourse.objects.all()
    serializer_class = UniversityCourseSerializer
    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    search_fields = ["course__title","university__name"]
    ordering_fields = ["duration_week"]
    filterset_fields = {
        "course__title":["contains","exact"],
        "semestr":["in"]
    }