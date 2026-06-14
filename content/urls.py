from django.urls import path
from .views import ActiveChallengeView, ChallengeListView, CompleteChallengeDayView, JoinChallengeView, ProgramDayDetailView, ProgramDetailView, ProgramListView, UserPreferenceView, CategoryListView, CompleteWorkoutView, ProgressOverviewView, WorkoutCalendarView

urlpatterns = [
    path('preferences/', UserPreferenceView.as_view(), name='user-preferences'),
    path('categories/', CategoryListView.as_view(), name='category-list'),
    path('programs/', ProgramListView.as_view(), name='program-list'),
    path('programs/<int:pk>/', ProgramDetailView.as_view(), name='program-detail'),

    path('program-days/<int:pk>/', ProgramDayDetailView.as_view(), name='program-day-detail'),
    path('progress/complete-workout/', CompleteWorkoutView.as_view(), name='complete-workout'),

    path('progress/overview/', ProgressOverviewView.as_view(), name='progress-overview'),

    path('challenges/', ChallengeListView.as_view(), name='challenge-list'),
    path('challenges/<int:pk>/join/', JoinChallengeView.as_view(), name='join-challenge'),
    path('challenges/active/', ActiveChallengeView.as_view(), name='active-challenge'),
    path('user-challenges/<int:pk>/complete-day/', CompleteChallengeDayView.as_view(), name='complete-challenge-day'),
    path(
    'progress/calendar/',
    WorkoutCalendarView.as_view(),
    name='progress_calendar'
),

]