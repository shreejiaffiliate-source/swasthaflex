from rest_framework import serializers
from django.contrib.auth import get_user_model
from content.models import Category, Program, Exercise, Challenge, WorkoutProgress

User = get_user_model()


class DashboardUserSerializer(serializers.ModelSerializer):
    total_workouts = serializers.SerializerMethodField()
    total_minutes = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'phone',
            'fitness_level',
            'daily_goal',
            'primary_goal',
            'is_active',
            'is_staff',
            'date_joined',
            'total_workouts',
            'total_minutes',
        ]

    def get_total_workouts(self, obj):
        return obj.workout_progress.count()

    def get_total_minutes(self, obj):
        return sum(w.total_minutes for w in obj.workout_progress.all())


class DashboardCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class DashboardExerciseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exercise
        fields = '__all__'


class DashboardProgramSerializer(serializers.ModelSerializer):
    class Meta:
        model = Program
        fields = '__all__'


class DashboardChallengeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Challenge
        fields = '__all__'


class DashboardWorkoutProgressSerializer(serializers.ModelSerializer):
    user_email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = WorkoutProgress
        fields = [
            'id',
            'user_email',
            'program_title',
            'total_exercises',
            'total_minutes',
            'completed_at',
        ]