from django.urls import path

from .views import (
    RegisterView,
    CourseListView,
    CourseDetailView,
    CourseCreateView,
    CourseUpdateView,
    CourseDeleteView,
    LessonListView,
    LessonDetailView,
    LessonCreateView,
    LessonUpdateView,
    LessonDeleteView,
    StudentProfileListView,
    StudentProfileDetailView,
    StudentProfileUpdateView,
    StudentProfileDeleteView,
    enrollment_view,
)

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)

urlpatterns = [

    path(
        "register/",
        RegisterView.as_view(),
        name="register"
    ),

    path(
        "login/",
        TokenObtainPairView.as_view(),
        name="token_obtain_pair"
    ),

    path(
        "refresh/",
        TokenRefreshView.as_view(),
        name="token_refresh"
    ),

    path("courses/", CourseListView.as_view(), name="course-list"),
    path("courses/<uuid:pk>/", CourseDetailView.as_view(), name="course-detail"),
    path("courses/create/", CourseCreateView.as_view(), name="course-create"),
    path("courses/<uuid:pk>/update/", CourseUpdateView.as_view(), name="course-update"),
    path("courses/<uuid:pk>/delete/", CourseDeleteView.as_view(), name="course-delete"),

    path("lessons/", LessonListView.as_view(), name="lesson-list"),
    path("lessons/<uuid:pk>/", LessonDetailView.as_view(), name="lesson-detail"),
    path("lessons/create/", LessonCreateView.as_view(), name="lesson-create"),
    path("lessons/<uuid:pk>/update/", LessonUpdateView.as_view(), name="lesson-update"),
    path("lessons/<uuid:pk>/delete/", LessonDeleteView.as_view(), name="lesson-delete"),

    path("profiles/", StudentProfileListView.as_view(), name="profile-list"),
    path("profiles/<uuid:pk>/", StudentProfileDetailView.as_view(), name="profile-detail"),
    path("profiles/<uuid:pk>/update/", StudentProfileUpdateView.as_view(), name="profile-update"),
    path("profiles/<uuid:pk>/delete/", StudentProfileDeleteView.as_view(), name="profile-delete"),

    path("enrollments/", enrollment_view, name="enrollment-view"),
]