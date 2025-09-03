from rest_framework import serializers
from .models import University, Course, UniversityCourse


class UniversitySerializer(serializers.ModelSerializer):
    class Meta:
        model = University
        read_only_fields = ["id"]
        fields = [
            "id",
            "name",
            "country"
        ]


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        read_only_fields = ["id"]
        fields = [
            "id",
            "title",
            "description"
        ]


class UniversityCourseSerializer(serializers.ModelSerializer):
    course = CourseSerializer(required=False)
    university = UniversitySerializer(required=False)


    class Meta:
        model = UniversityCourse
        read_only_fields = ["id"]
        fields = [
            "id",
            "semestr",
            "duration_week",
            "course",
            "university"
        ]

    def create(self, validated_data):
        university_data = validated_data.pop("university", None)
        course_data = validated_data.pop("course", None)

        course = None
        university = None

        if course_data:
            course, _ = Course.objects.get_or_create(**course_data)

        if university_data:
            university, _ = University.objects.get_or_create(**university_data)

        return UniversityCourse.objects.create(**validated_data,course=course,university=university)


class UniversityDetailsSerializer(serializers.ModelSerializer):

    course = CourseSerializer()

    class Meta:
        model = UniversityCourse
        fields = ["id","semestr","duration_week","course"]

