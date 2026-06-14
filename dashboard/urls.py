from django.urls import path, include
from django.contrib.auth.views import LogoutView
from rest_framework.routers import DefaultRouter
from .views import (
    DashboardOverviewView,
    DashboardUserViewSet,
    ToggleUserStatusView,
    DashboardCategoryViewSet,
    DashboardExerciseViewSet,
    DashboardProgramViewSet,
    DashboardChallengeViewSet,
    DashboardAnalyticsView,

    dashboard_home,
    dashboard_logout,
    dashboard_user_toggle,
    dashboard_users,
    dashboard_categories,
    dashboard_programs,
    dashboard_exercises,
    dashboard_challenges,
    dashboard_category_create,
    dashboard_category_edit,
    dashboard_category_delete,
    dashboard_program_create,
    dashboard_program_edit,
    dashboard_program_delete,
    dashboard_exercise_create,
    dashboard_exercise_edit,
    dashboard_exercise_delete,
    dashboard_challenge_create,
    dashboard_challenge_edit,
    dashboard_challenge_delete,
    dashboard_program_days,
    dashboard_program_day_create,
    dashboard_program_day_edit,
    dashboard_program_day_delete,
    dashboard_program_day_exercises,
    dashboard_program_day_exercise_create,
    dashboard_program_day_exercise_edit,
    dashboard_program_day_exercise_delete,
)

router = DefaultRouter()
router.register('api/users', DashboardUserViewSet, basename='dashboard-users')
router.register('api/categories', DashboardCategoryViewSet, basename='dashboard-categories')
router.register('api/exercises', DashboardExerciseViewSet, basename='dashboard-exercises')
router.register('api/programs', DashboardProgramViewSet, basename='dashboard-programs')
router.register('api/challenges', DashboardChallengeViewSet, basename='dashboard-challenges')

urlpatterns = [
    path('', dashboard_home, name='dashboard_home'),
    path('users/', dashboard_users, name='dashboard_users'),
    path('categories/', dashboard_categories, name='dashboard_categories'),
    path('programs/', dashboard_programs, name='dashboard_programs'),
    path('exercises/', dashboard_exercises, name='dashboard_exercises'),
    path('challenges/', dashboard_challenges, name='dashboard_challenges'),

    path('api/', include(router.urls)),
    path('api/overview/', DashboardOverviewView.as_view(), name='dashboard-overview'),
    path('api/analytics/', DashboardAnalyticsView.as_view(), name='dashboard-analytics'),
    path('api/users/<int:user_id>/toggle-status/', ToggleUserStatusView.as_view(), name='toggle-user-status'),
    path('logout/', dashboard_logout, name='dashboard_logout'),
    path('users/<int:user_id>/toggle/', dashboard_user_toggle, name='dashboard_user_toggle'),
    path('categories/add/', dashboard_category_create, name='dashboard_category_create'),
    path('categories/<int:category_id>/edit/', dashboard_category_edit, name='dashboard_category_edit'),
    path('categories/<int:category_id>/delete/', dashboard_category_delete, name='dashboard_category_delete'),
    path('programs/add/', dashboard_program_create, name='dashboard_program_create'),
    path('programs/<int:program_id>/edit/', dashboard_program_edit, name='dashboard_program_edit'),
    path('programs/<int:program_id>/delete/', dashboard_program_delete, name='dashboard_program_delete'),
    path('exercises/add/', dashboard_exercise_create, name='dashboard_exercise_create'),
    path('exercises/<int:exercise_id>/edit/', dashboard_exercise_edit, name='dashboard_exercise_edit'),
    path('exercises/<int:exercise_id>/delete/', dashboard_exercise_delete, name='dashboard_exercise_delete'),
    path('challenges/add/', dashboard_challenge_create, name='dashboard_challenge_create'),
    path('challenges/<int:challenge_id>/edit/', dashboard_challenge_edit, name='dashboard_challenge_edit'),
    path('challenges/<int:challenge_id>/delete/', dashboard_challenge_delete, name='dashboard_challenge_delete'),
    path('program-days/', dashboard_program_days, name='dashboard_program_days'),
    path('program-days/add/', dashboard_program_day_create, name='dashboard_program_day_create'),
    path('program-days/<int:program_day_id>/edit/', dashboard_program_day_edit, name='dashboard_program_day_edit'),
    path('program-days/<int:program_day_id>/delete/', dashboard_program_day_delete, name='dashboard_program_day_delete'),

    path('program-day-exercises/', dashboard_program_day_exercises, name='dashboard_program_day_exercises'),
    path('program-day-exercises/add/', dashboard_program_day_exercise_create, name='dashboard_program_day_exercise_create'),
    path('program-day-exercises/<int:day_exercise_id>/edit/', dashboard_program_day_exercise_edit, name='dashboard_program_day_exercise_edit'),
    path('program-day-exercises/<int:day_exercise_id>/delete/', dashboard_program_day_exercise_delete, name='dashboard_program_day_exercise_delete'),


]