from django.contrib.auth.models import User
from rest_framework import serializers

from .models import (
    StudentProfile,
    Course,
    Lesson,
    Enrollment
)

class StudentProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = StudentProfile
        fields = '__all__'

    def validate_age(self, value):
        if value < 13:
            raise serializers.ValidationError(
                "Student must be at least 13 years old."
            )
        return value
    
class CourseSerializer(serializers.ModelSerializer):

    class Meta:
        model = Course
        fields = '__all__'
        read_only_fields = ['owner']

    def validate_title(self, value):
        if len(value) < 3:
            raise serializers.ValidationError(
                "Title must contain at least 3 characters."
            )
        return value

    def validate_max_students(self, value):
        if value < 1:
            raise serializers.ValidationError(
                "Maximum students must be greater than 0."
            )
        return value
    
class LessonSerializer(serializers.ModelSerializer):

    class Meta:
        model = Lesson
        fields = '__all__'
        read_only_fields = ['owner']

    def validate_duration_minutes(self, value):
        if value < 1:
            raise serializers.ValidationError(
                "Duration must be greater than 0."
            )
        return value
    
class EnrollmentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Enrollment
        fields = '__all__'

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    class Meta:
        model = User

        fields = [
            'username',
            'email',
            'password'
        ]

    def create(self, validated_data):
        return User.objects.create_user(
            username=validated_data["username"],
            email=validated_data["email"],
            password=validated_data["password"]
        )