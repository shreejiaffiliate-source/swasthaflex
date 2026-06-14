from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django.db.models import Sum
from utils.translator import translate_text
from django.utils import timezone
from .models import Category, Program, ProgramDay, UserPreference, WorkoutProgress, Challenge, UserChallenge
from .serializers import (
    CategorySerializer,
    ProgramSerializer,
    ProgramDetailSerializer,
    ProgramDaySerializer,
    UserPreferenceSerializer,
    WorkoutProgressSerializer, 
    ChallengeSerializer,
    UserChallengeSerializer
)

# UserPreference 
class UserPreferenceView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        preference, created = UserPreference.objects.get_or_create(user=request.user)
        serializer = UserPreferenceSerializer(preference)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        preference, created = UserPreference.objects.get_or_create(user=request.user)
        serializer = UserPreferenceSerializer(
            preference,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save(onboarding_completed=True)
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request):
        preference, created = UserPreference.objects.get_or_create(user=request.user)
        serializer = UserPreferenceSerializer(
            preference,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# CategoryList
class CategoryListView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        categories = Category.objects.filter(is_active=True)

        user_level = request.user.fitness_level

        if user_level:
            categories = categories.filter(
                programs__difficulty=user_level.lower(),
                programs__is_active=True
            ).distinct()

        categories = categories.order_by('sort_order', 'id')

        serializer = CategorySerializer(
            categories,
            many=True,
            context={'request': request}
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )
    
# ProgramList
class ProgramListView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        programs = Program.objects.filter(is_active=True).order_by('sort_order', 'id')

        category_id = request.GET.get('category_id')
        if category_id:
            programs = programs.filter(category_id=category_id)

        user_level = request.user.fitness_level

        # Only filter by difficulty on general listing
        if user_level and not category_id:
            programs = programs.filter(
                difficulty=user_level.lower()
            ) 

        serializer = ProgramSerializer(
            programs,
            many=True,
            context={'request': request}
        )
        return Response(serializer.data, status=status.HTTP_200_OK)

# ProgramDetail
class ProgramDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, pk):
        try:
            program = Program.objects.prefetch_related(
                'days__day_exercises__exercise'
            ).get(id=pk, is_active=True)
        except Program.DoesNotExist:
            return Response(
                {"error": "Program not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = ProgramDetailSerializer(
            program,
            context={'request': request}
        )
        return Response(serializer.data, status=status.HTTP_200_OK)

# ProgramDayDetail
class ProgramDayDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, pk):
        try:
            program_day = ProgramDay.objects.prefetch_related(
                'day_exercises__exercise'
            ).get(id=pk)
        except ProgramDay.DoesNotExist:
            return Response(
                {"error": "Program day not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = ProgramDaySerializer(
            program_day,
            context={'request': request}
        )
        return Response(serializer.data, status=status.HTTP_200_OK)

# Complete Workout
class CompleteWorkoutView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        program_id = request.data.get('program_id')
        program_title = request.data.get('program_title')
        total_exercises = int(request.data.get('total_exercises', 0))
        total_minutes = int(request.data.get('total_minutes', 0))

        progress = WorkoutProgress.objects.create(
            user=request.user,
            program_id=program_id,
            program_title=program_title,
            total_exercises=total_exercises,
            total_minutes=total_minutes,
        )

        serializer = WorkoutProgressSerializer(progress)

        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
# Streak Logic    
def calculate_streaks(workouts):
    dates = sorted(
        set(
            timezone.localtime(w.completed_at).date()
            for w in workouts
        ),
        reverse=True
    )

    if not dates:
        return 0, 0

    today = timezone.localdate()
    print("Workout dates:", dates)
    print("Today:", today)
    current_streak = 0

    # Agar aaj workout nahi kiya, kal se streak count karo
    expected_date = today
    if dates[0] != today:
        expected_date = today - timezone.timedelta(days=1)

    for date in dates:
        if date == expected_date:
            current_streak += 1
            expected_date -= timezone.timedelta(days=1)
        elif date < expected_date:
            break

    best_streak = 1
    temp_streak = 1

    for i in range(1, len(dates)):
        if dates[i] == dates[i - 1] - timezone.timedelta(days=1):
            temp_streak += 1
            best_streak = max(best_streak, temp_streak)
        else:
            temp_streak = 1

    return current_streak, best_streak

# ProgressOverview
class ProgressOverviewView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        workouts = WorkoutProgress.objects.filter(user=request.user)
        current_streak, best_streak = calculate_streaks(workouts)

        total_workouts = workouts.count()
        total_minutes = workouts.aggregate(
            total=Sum('total_minutes')
        )['total'] or 0

        today_minutes = WorkoutProgress.objects.filter(
            user=request.user,
            completed_at__date=timezone.localdate()
        ).aggregate(
            total=Sum('total_minutes')
        )['total'] or 0

        total_exercises = workouts.aggregate(
            total=Sum('total_exercises')
        )['total'] or 0

        recent_workouts = WorkoutProgressSerializer(
            workouts.order_by('-completed_at')[:10],
            many=True,
            context={'request': request}
        )

        return Response({
            "total_workouts": total_workouts,
            "total_minutes": total_minutes,
            "today_minutes": today_minutes,
            "total_exercises": total_exercises,
            "current_streak": current_streak,
            "best_streak": best_streak,
            "recent_workouts": recent_workouts.data,

        }, status=status.HTTP_200_OK)
    
# ChalengeList
class ChallengeListView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        challenges = Challenge.objects.filter(is_active=True).order_by('id')
        serializer = ChallengeSerializer(challenges, many=True, context={'request': request})
        return Response(serializer.data, status=status.HTTP_200_OK)

# JoinChallenge
class JoinChallengeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        try:
            challenge = Challenge.objects.get(id=pk, is_active=True)
        except Challenge.DoesNotExist:
            return Response(
                {"error": "Challenge not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        active_challenge = UserChallenge.objects.filter(
            user=request.user,
            status='active'
        ).first()

        if active_challenge:
            if active_challenge.challenge_id == challenge.id:
                serializer = UserChallengeSerializer(
                    active_challenge,
                    context={'request': request}
                )
                return Response({
                    "message": "You already joined this challenge.",
                    "active_challenge": serializer.data,
                }, status=status.HTTP_200_OK)

            return Response({
                "error": "You already have an active challenge. Complete it before joining another challenge."
            }, status=status.HTTP_400_BAD_REQUEST)

        user_challenge = UserChallenge.objects.create(
            user=request.user,
            challenge=challenge,
            completed_days=0,
            status="active",
        )

        serializer = UserChallengeSerializer(
            user_challenge,
            context={'request': request}
        )

        return Response({
            "message": "Challenge joined successfully.",
            "active_challenge": serializer.data,
        }, status=status.HTTP_201_CREATED)

# ActiveChallenge
class ActiveChallengeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        user_challenge = UserChallenge.objects.filter(
            user=request.user,
            status='active'
        ).order_by('-start_date').first()

        if not user_challenge:
            return Response({"active_challenge": None}, status=status.HTTP_200_OK)

        serializer = UserChallengeSerializer(user_challenge, context={'request': request})
        return Response({"active_challenge": serializer.data}, status=status.HTTP_200_OK)

# CompleteChallenge
class CompleteChallengeDayView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        try:
            user_challenge = UserChallenge.objects.get(
                id=pk,
                user=request.user,
                status='active'
            )
        except UserChallenge.DoesNotExist:
            return Response({"error": "Active challenge not found"}, status=status.HTTP_404_NOT_FOUND)

        today = timezone.localdate()

        # ✅ Agar aaj already complete kiya hai
        if user_challenge.last_completed_date == today:
            serializer = UserChallengeSerializer(
                user_challenge,
                context={'request': request}
            )

            return Response({
                "message": "Today already completed",
                "data": serializer.data
            }, status=status.HTTP_200_OK)

        # ✅ Day complete karo
        if user_challenge.completed_days < user_challenge.challenge.duration_days:
            user_challenge.completed_days += 1
            user_challenge.last_completed_date = today

        # ✅ Challenge complete
        if user_challenge.completed_days >= user_challenge.challenge.duration_days:
            user_challenge.status = 'completed'

        user_challenge.save()

        serializer = UserChallengeSerializer(user_challenge, context={'request': request})
        return Response(serializer.data, status=status.HTTP_200_OK)
    
# workout calender
class WorkoutCalendarView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        workouts = WorkoutProgress.objects.filter(
            user=request.user
        ).order_by('-completed_at')

        completed_dates = list(
            set(
                timezone.localtime(w.completed_at).date().isoformat()
                for w in workouts
            )
        )

        return Response({
            "completed_dates": completed_dates
        }, status=status.HTTP_200_OK)