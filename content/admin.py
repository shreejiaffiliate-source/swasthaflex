from django.contrib import admin
from .models import UserPreference, Category, Program, Exercise, ProgramDay, ProgramDayExercise, WorkoutProgress, Challenge, UserChallenge

# UserPreference 
@admin.register(UserPreference)
class UserPreferenceAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'primary_goal',
        'fitness_level',
        'daily_minutes',
        'onboarding_completed'
    )
    search_fields = (
        'user__username',
        'user__email'
    )
    list_filter = (
        'fitness_level',
        'onboarding_completed'
    )

# Category
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug', 'sort_order', 'is_active')
    prepopulated_fields = {'slug': ('name',)}
    list_filter = ('is_active',)
    search_fields = ('name',)

# Program
@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'category',
        'difficulty',
        'total_minutes',
        'is_premium',
        'sort_order',
        'is_active'
    )
    prepopulated_fields = {'slug': ('title',)}
    list_filter = (
        'category',
        'difficulty',
        'is_premium',
        'is_active'
    )
    search_fields = (
        'title',
        'category__name'
    )

# EXercise
@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'difficulty',
        'duration_seconds_default',
        'rest_seconds_default',
        'body_area',
        'is_active'
    )
    prepopulated_fields = {'slug': ('name',)}
    list_filter = ('difficulty', 'body_area', 'is_active')
    search_fields = ('name', 'body_area')


class ProgramDayExerciseInline(admin.TabularInline):
    model = ProgramDayExercise
    extra = 1

# ProgramDay
@admin.register(ProgramDay)
class ProgramDayAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'program',
        'day_number',
        'title',
        'estimated_minutes'
    )
    list_filter = ('program',)
    search_fields = ('title', 'program__title')

# ProgramDayExercise
@admin.register(ProgramDayExercise)
class ProgramDayExerciseAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'program_day',
        'exercise',
        'sequence',
        'duration_seconds',
        'rest_seconds'
    )
    list_filter = ('program_day__program',)
    search_fields = ('exercise__name', 'program_day__title')

# WorkoutProgress 
@admin.register(WorkoutProgress)
class WorkoutProgressAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'program_title',
        'total_exercises',
        'total_minutes',
        'completed_at',
    )
    list_filter = ('completed_at',)
    search_fields = ('user__username', 'program_title')

# Challenge
@admin.register(Challenge)
class ChallengeAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'slug',
        'duration_days',
        'is_active',
    )
    prepopulated_fields = {'slug': ('title',)}
    list_filter = ('is_active',)
    search_fields = ('title',)

# UserChallenge 
@admin.register(UserChallenge)
class UserChallengeAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'challenge',
        'start_date',
        'completed_days',
        'status',
    )
    list_filter = ('status', 'start_date')
    search_fields = ('user__username', 'challenge__title')