from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import viewsets, status
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from django.contrib.auth import get_user_model
from django.db.models import Sum
from django.utils import timezone
from django.contrib import messages
from django.shortcuts import redirect
from content.models import (
    Category,
    Program,
    ProgramDay,
    ProgramDayExercise,
    Exercise,
    Challenge,
    WorkoutProgress,
)
from .permissions import IsDashboardAdmin
from .serializers import (
    DashboardUserSerializer,
    DashboardCategorySerializer,
    DashboardExerciseSerializer,
    DashboardProgramSerializer,
    DashboardChallengeSerializer,
    DashboardWorkoutProgressSerializer,
)

from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render
from django.db.models import Count
from django.utils import timezone
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404
from django.utils.text import slugify
from django.core.paginator import Paginator


User = get_user_model()

# ✅ Dashboard pagination helper
def paginate_queryset(request, queryset, per_page=10):
    paginator = Paginator(queryset, per_page)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    return page_obj

@staff_member_required
def dashboard_home(request):
    today = timezone.localdate()

    total_users = User.objects.count()
    active_users = User.objects.filter(is_active=True).count()
    total_categories = Category.objects.count()
    total_programs = Program.objects.count()
    total_exercises = Exercise.objects.count()
    total_challenges = Challenge.objects.count()

    today_workouts = WorkoutProgress.objects.filter(
        completed_at__date=today
    ).count()

    total_minutes = WorkoutProgress.objects.aggregate(
        total=Sum('total_minutes')
    )['total'] or 0

    recent_workouts = WorkoutProgress.objects.select_related(
        'user'
    ).order_by('-completed_at')[:8]

    top_programs = (
        WorkoutProgress.objects
        .values('program_title')
        .annotate(total_minutes=Sum('total_minutes'))
        .order_by('-total_minutes')[:5]
    )

    context = {
        "total_users": total_users,
        "active_users": active_users,
        "total_categories": total_categories,
        "total_programs": total_programs,
        "total_exercises": total_exercises,
        "total_challenges": total_challenges,
        "today_workouts": today_workouts,
        "total_minutes": total_minutes,
        "recent_workouts": recent_workouts,
        "top_programs": top_programs,
    }

    return render(request, "dashboard/index.html", context)


@staff_member_required
def dashboard_users(request):
    users_qs = User.objects.all().order_by('-date_joined')
    users = paginate_queryset(request, users_qs, 10)

    return render(request, "dashboard/users.html", {
        "users": users
    })


@staff_member_required
def dashboard_categories(request):
    categories_qs = Category.objects.all().order_by('sort_order', 'id')
    categories = paginate_queryset(request, categories_qs, 10)

    return render(request, "dashboard/categories.html", {
        "categories": categories
    })


@staff_member_required
def dashboard_category_create(request):
    # ✅ Add new category
    if request.method == "POST":
        name = request.POST.get("name")
        slug = request.POST.get("slug")
        description = request.POST.get("description")
        sort_order = request.POST.get("sort_order") or 0
        is_active = request.POST.get("is_active") == "on"

        icon = request.FILES.get("icon")
        cover_image = request.FILES.get("cover_image")

        if not slug:
            slug = slugify(name)

        Category.objects.create(
            name=name,
            slug=slug,
            description=description,
            sort_order=sort_order,
            is_active=is_active,
            icon=icon,
            cover_image=cover_image,
        )

        messages.success(request, "Category added successfully.")
        return redirect("dashboard_categories")

    return render(request, "dashboard/category_form.html", {
        "title": "Add Category",
        "category": None
    })


@staff_member_required
def dashboard_category_edit(request, category_id):
    # ✅ Edit category
    category = get_object_or_404(Category, id=category_id)

    if request.method == "POST":
        category.name = request.POST.get("name")
        category.slug = request.POST.get("slug") or slugify(category.name)
        category.description = request.POST.get("description")
        category.sort_order = request.POST.get("sort_order") or 0
        category.is_active = request.POST.get("is_active") == "on"

        if request.FILES.get("icon"):
            category.icon = request.FILES.get("icon")

        if request.FILES.get("cover_image"):
            category.cover_image = request.FILES.get("cover_image")

        category.save()

        messages.success(request, "Category updated successfully.")
        return redirect("dashboard_categories")

    return render(request, "dashboard/category_form.html", {
        "title": "Edit Category",
        "category": category
    })


@staff_member_required
def dashboard_category_delete(request, category_id):
    # ✅ Delete category
    category = get_object_or_404(Category, id=category_id)

    if request.method == "POST":
        category.delete()
        messages.success(request, "Category deleted successfully.")

    return redirect("dashboard_categories")


@staff_member_required
def dashboard_programs(request):
    programs_qs = Program.objects.select_related('category').all().order_by('sort_order', 'id')
    programs = paginate_queryset(request, programs_qs, 10)

    return render(request, "dashboard/programs.html", {
        "programs": programs
    })

@staff_member_required
def dashboard_program_create(request):
    categories = Category.objects.all().order_by('sort_order', 'id')

    if request.method == "POST":
        title = request.POST.get("title")
        slug = request.POST.get("slug") or slugify(title)
        category_id = request.POST.get("category")
        description = request.POST.get("description")
        difficulty = request.POST.get("difficulty")
        total_minutes = request.POST.get("total_minutes") or 5
        program_type = request.POST.get("program_type") or "stretch"
        sort_order = request.POST.get("sort_order") or 0
        is_active = request.POST.get("is_active") == "on"
        is_premium = request.POST.get("is_premium") == "on"

        Program.objects.create(
            title=title,
            slug=slug,
            category_id=category_id,
            description=description,
            difficulty=difficulty,
            total_minutes=total_minutes,
            program_type=program_type,
            sort_order=sort_order,
            is_active=is_active,
            is_premium=is_premium,
            cover_image=request.FILES.get("cover_image"),
            banner_image=request.FILES.get("banner_image"),
        )

        messages.success(request, "Program added successfully.")
        return redirect("dashboard_programs")

    return render(request, "dashboard/program_form.html", {
        "title": "Add Program",
        "program": None,
        "categories": categories,
    })


@staff_member_required
def dashboard_program_edit(request, program_id):
    program = get_object_or_404(Program, id=program_id)
    categories = Category.objects.all().order_by('sort_order', 'id')

    if request.method == "POST":
        program.title = request.POST.get("title")
        program.slug = request.POST.get("slug") or slugify(program.title)
        program.category_id = request.POST.get("category")
        program.description = request.POST.get("description")
        program.difficulty = request.POST.get("difficulty")
        program.total_minutes = request.POST.get("total_minutes") or 5
        program.program_type = request.POST.get("program_type") or "stretch"
        program.sort_order = request.POST.get("sort_order") or 0
        program.is_active = request.POST.get("is_active") == "on"
        program.is_premium = request.POST.get("is_premium") == "on"

        if request.FILES.get("cover_image"):
            program.cover_image = request.FILES.get("cover_image")

        if request.FILES.get("banner_image"):
            program.banner_image = request.FILES.get("banner_image")

        program.save()

        messages.success(request, "Program updated successfully.")
        return redirect("dashboard_programs")

    return render(request, "dashboard/program_form.html", {
        "title": "Edit Program",
        "program": program,
        "categories": categories,
    })


@staff_member_required
def dashboard_program_delete(request, program_id):
    program = get_object_or_404(Program, id=program_id)

    if request.method == "POST":
        program.delete()
        messages.success(request, "Program deleted successfully.")

    return redirect("dashboard_programs")

@staff_member_required
def dashboard_exercises(request):
    exercises_qs = Exercise.objects.all().order_by('-id')
    exercises = paginate_queryset(request, exercises_qs, 10)

    return render(request, "dashboard/exercises.html", {
        "exercises": exercises
    })


@staff_member_required
def dashboard_exercise_create(request):
    if request.method == "POST":
        name = request.POST.get("name")
        slug = request.POST.get("slug") or slugify(name)

        Exercise.objects.create(
            name=name,
            slug=slug,
            short_description=request.POST.get("short_description"),
            instructions=request.POST.get("instructions"),
            difficulty=request.POST.get("difficulty"),
            duration_seconds_default=request.POST.get("duration_seconds_default") or 30,
            rest_seconds_default=request.POST.get("rest_seconds_default") or 10,
            calories_estimate=request.POST.get("calories_estimate") or 5,
            body_area=request.POST.get("body_area"),
            is_premium=request.POST.get("is_premium") == "on",
            is_active=request.POST.get("is_active") == "on",
            thumbnail=request.FILES.get("thumbnail"),
            animation_file=request.FILES.get("animation_file"),
            video_file=request.FILES.get("video_file"),
        )

        messages.success(request, "Exercise added successfully.")
        return redirect("dashboard_exercises")

    return render(request, "dashboard/exercise_form.html", {
        "title": "Add Exercise",
        "exercise": None
    })


@staff_member_required
def dashboard_exercise_edit(request, exercise_id):
    exercise = get_object_or_404(Exercise, id=exercise_id)

    if request.method == "POST":
        exercise.name = request.POST.get("name")
        exercise.slug = request.POST.get("slug") or slugify(exercise.name)
        exercise.short_description = request.POST.get("short_description")
        exercise.instructions = request.POST.get("instructions")
        exercise.difficulty = request.POST.get("difficulty")
        exercise.duration_seconds_default = request.POST.get("duration_seconds_default") or 30
        exercise.rest_seconds_default = request.POST.get("rest_seconds_default") or 10
        exercise.calories_estimate = request.POST.get("calories_estimate") or 5
        exercise.body_area = request.POST.get("body_area")
        exercise.is_premium = request.POST.get("is_premium") == "on"
        exercise.is_active = request.POST.get("is_active") == "on"

        if request.FILES.get("thumbnail"):
            exercise.thumbnail = request.FILES.get("thumbnail")

        if request.FILES.get("animation_file"):
            exercise.animation_file = request.FILES.get("animation_file")

        if request.FILES.get("video_file"):
            exercise.video_file = request.FILES.get("video_file")

        exercise.save()

        messages.success(request, "Exercise updated successfully.")
        return redirect("dashboard_exercises")

    return render(request, "dashboard/exercise_form.html", {
        "title": "Edit Exercise",
        "exercise": exercise
    })


@staff_member_required
def dashboard_exercise_delete(request, exercise_id):
    exercise = get_object_or_404(Exercise, id=exercise_id)

    if request.method == "POST":
        exercise.delete()
        messages.success(request, "Exercise deleted successfully.")

    return redirect("dashboard_exercises")


@staff_member_required
def dashboard_challenges(request):
    challenges_qs = Challenge.objects.all().order_by('-id')
    challenges = paginate_queryset(request, challenges_qs, 10)

    return render(request, "dashboard/challenges.html", {
        "challenges": challenges
    })


@staff_member_required
def dashboard_challenge_create(request):
    if request.method == "POST":
        title = request.POST.get("title")
        slug = request.POST.get("slug") or slugify(title)

        Challenge.objects.create(
            title=title,
            slug=slug,
            description=request.POST.get("description"),
            duration_days=request.POST.get("duration_days") or 7,
            cover_image=request.FILES.get("cover_image"),
            is_active=request.POST.get("is_active") == "on",
        )

        messages.success(request, "Challenge added successfully.")
        return redirect("dashboard_challenges")

    return render(request, "dashboard/challenge_form.html", {
        "title": "Add Challenge",
        "challenge": None
    })


@staff_member_required
def dashboard_challenge_edit(request, challenge_id):
    challenge = get_object_or_404(Challenge, id=challenge_id)

    if request.method == "POST":
        challenge.title = request.POST.get("title")
        challenge.slug = request.POST.get("slug") or slugify(challenge.title)
        challenge.description = request.POST.get("description")
        challenge.duration_days = request.POST.get("duration_days") or 7
        challenge.is_active = request.POST.get("is_active") == "on"

        if request.FILES.get("cover_image"):
            challenge.cover_image = request.FILES.get("cover_image")

        challenge.save()

        messages.success(request, "Challenge updated successfully.")
        return redirect("dashboard_challenges")

    return render(request, "dashboard/challenge_form.html", {
        "title": "Edit Challenge",
        "challenge": challenge
    })


@staff_member_required
def dashboard_challenge_delete(request, challenge_id):
    challenge = get_object_or_404(Challenge, id=challenge_id)

    if request.method == "POST":
        challenge.delete()
        messages.success(request, "Challenge deleted successfully.")

    return redirect("dashboard_challenges")

def dashboard_logout(request):
    logout(request)
    return redirect('/login/')


class DashboardOverviewView(APIView):
    permission_classes = [IsDashboardAdmin]

    def get(self, request):
        today = timezone.localdate()

        total_users = User.objects.count()
        active_users = User.objects.filter(is_active=True).count()
        total_categories = Category.objects.count()
        total_programs = Program.objects.count()
        total_exercises = Exercise.objects.count()
        total_challenges = Challenge.objects.count()

        today_workouts = WorkoutProgress.objects.filter(
            completed_at__date=today
        ).count()

        total_minutes = WorkoutProgress.objects.aggregate(
            total=Sum('total_minutes')
        )['total'] or 0

        return Response({
            "total_users": total_users,
            "active_users": active_users,
            "total_categories": total_categories,
            "total_programs": total_programs,
            "total_exercises": total_exercises,
            "total_challenges": total_challenges,
            "today_workouts": today_workouts,
            "total_minutes_trained": total_minutes,
        })


class DashboardUserViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [IsDashboardAdmin]
    serializer_class = DashboardUserSerializer

    def get_queryset(self):
        return User.objects.all().order_by('-date_joined')


class ToggleUserStatusView(APIView):
    permission_classes = [IsDashboardAdmin]

    def post(self, request, user_id):
        try:
            user = User.objects.get(id=user_id)
            user.is_active = not user.is_active
            user.save()

            return Response({
                "message": "User status updated",
                "is_active": user.is_active,
            })

        except User.DoesNotExist:
            return Response(
                {"error": "User not found"},
                status=status.HTTP_404_NOT_FOUND
            )


class DashboardCategoryViewSet(viewsets.ModelViewSet):
    permission_classes = [IsDashboardAdmin]
    serializer_class = DashboardCategorySerializer
    queryset = Category.objects.all().order_by('sort_order', 'id')
    parser_classes = [MultiPartParser, FormParser, JSONParser]


class DashboardExerciseViewSet(viewsets.ModelViewSet):
    permission_classes = [IsDashboardAdmin]
    serializer_class = DashboardExerciseSerializer
    queryset = Exercise.objects.all().order_by('-id')
    parser_classes = [MultiPartParser, FormParser, JSONParser]


class DashboardProgramViewSet(viewsets.ModelViewSet):
    permission_classes = [IsDashboardAdmin]
    serializer_class = DashboardProgramSerializer
    queryset = Program.objects.all().order_by('sort_order', 'id')
    parser_classes = [MultiPartParser, FormParser, JSONParser]


class DashboardChallengeViewSet(viewsets.ModelViewSet):
    permission_classes = [IsDashboardAdmin]
    serializer_class = DashboardChallengeSerializer
    queryset = Challenge.objects.all().order_by('-id')
    parser_classes = [MultiPartParser, FormParser, JSONParser]


class DashboardAnalyticsView(APIView):
    permission_classes = [IsDashboardAdmin]

    def get(self, request):
        recent_workouts = WorkoutProgress.objects.select_related(
            'user'
        ).order_by('-completed_at')[:20]

        serializer = DashboardWorkoutProgressSerializer(
            recent_workouts,
            many=True
        )

        top_programs = (
            WorkoutProgress.objects
            .values('program_title')
            .annotate(
                total_played=Sum('total_exercises'),
                total_minutes=Sum('total_minutes')
            )
            .order_by('-total_minutes')[:10]
        )

        return Response({
            "recent_workouts": serializer.data,
            "top_programs": list(top_programs),
        })
    
@staff_member_required
def dashboard_user_toggle(request, user_id):
    if request.method != "POST":
        return redirect('dashboard_users')

    try:
        user = User.objects.get(id=user_id)

        if user.is_superuser:
            messages.error(request, "Super admin cannot be blocked.")
            return redirect('dashboard_users')

        user.is_active = not user.is_active
        user.save()

    except User.DoesNotExist:
        pass

    return redirect('dashboard_users')

# =====================================================
# ✅ PROGRAM DAYS DASHBOARD
# =====================================================

@staff_member_required
def dashboard_program_days(request):
    program_days_qs = ProgramDay.objects.select_related(
        'program'
    ).all().order_by('program__title', 'day_number')

    program_days = paginate_queryset(request, program_days_qs, 10)

    return render(request, "dashboard/program_days.html", {
        "program_days": program_days
    })


@staff_member_required
def dashboard_program_day_create(request):
    programs = Program.objects.all().order_by('title')

    if request.method == "POST":
        ProgramDay.objects.create(
            program_id=request.POST.get("program"),
            day_number=request.POST.get("day_number") or 1,
            title=request.POST.get("title"),
            description=request.POST.get("description"),
            estimated_minutes=request.POST.get("estimated_minutes") or 5,
        )

        messages.success(request, "Program day added successfully.")
        return redirect("dashboard_program_days")

    return render(request, "dashboard/program_day_form.html", {
        "title": "Add Program Day",
        "program_day": None,
        "programs": programs,
    })


@staff_member_required
def dashboard_program_day_edit(request, program_day_id):
    program_day = get_object_or_404(ProgramDay, id=program_day_id)
    programs = Program.objects.all().order_by('title')

    if request.method == "POST":
        program_day.program_id = request.POST.get("program")
        program_day.day_number = request.POST.get("day_number") or 1
        program_day.title = request.POST.get("title")
        program_day.description = request.POST.get("description")
        program_day.estimated_minutes = request.POST.get("estimated_minutes") or 5
        program_day.save()

        messages.success(request, "Program day updated successfully.")
        return redirect("dashboard_program_days")

    return render(request, "dashboard/program_day_form.html", {
        "title": "Edit Program Day",
        "program_day": program_day,
        "programs": programs,
    })


@staff_member_required
def dashboard_program_day_delete(request, program_day_id):
    program_day = get_object_or_404(ProgramDay, id=program_day_id)

    if request.method == "POST":
        program_day.delete()
        messages.success(request, "Program day deleted successfully.")

    return redirect("dashboard_program_days")


# =====================================================
# ✅ PROGRAM DAY EXERCISES DASHBOARD
# =====================================================

@staff_member_required
def dashboard_program_day_exercises(request):
    day_exercises_qs = ProgramDayExercise.objects.select_related(
        'program_day',
        'program_day__program',
        'exercise'
    ).all().order_by(
        'program_day__program__title',
        'program_day__day_number',
        'sequence'
    )

    day_exercises = paginate_queryset(request, day_exercises_qs, 10)

    return render(request, "dashboard/program_day_exercises.html", {
        "day_exercises": day_exercises
    })


@staff_member_required
def dashboard_program_day_exercise_create(request):
    program_days = ProgramDay.objects.select_related(
        'program'
    ).all().order_by('program__title', 'day_number')

    exercises = Exercise.objects.all().order_by('name')

    if request.method == "POST":
        ProgramDayExercise.objects.create(
            program_day_id=request.POST.get("program_day"),
            exercise_id=request.POST.get("exercise"),
            sequence=request.POST.get("sequence") or 1,
            duration_seconds=request.POST.get("duration_seconds") or 30,
            rest_seconds=request.POST.get("rest_seconds") or 10,
        )

        messages.success(request, "Day exercise added successfully.")
        return redirect("dashboard_program_day_exercises")

    return render(request, "dashboard/program_day_exercise_form.html", {
        "title": "Add Day Exercise",
        "day_exercise": None,
        "program_days": program_days,
        "exercises": exercises,
    })


@staff_member_required
def dashboard_program_day_exercise_edit(request, day_exercise_id):
    day_exercise = get_object_or_404(ProgramDayExercise, id=day_exercise_id)

    program_days = ProgramDay.objects.select_related(
        'program'
    ).all().order_by('program__title', 'day_number')

    exercises = Exercise.objects.all().order_by('name')

    if request.method == "POST":
        day_exercise.program_day_id = request.POST.get("program_day")
        day_exercise.exercise_id = request.POST.get("exercise")
        day_exercise.sequence = request.POST.get("sequence") or 1
        day_exercise.duration_seconds = request.POST.get("duration_seconds") or 30
        day_exercise.rest_seconds = request.POST.get("rest_seconds") or 10
        day_exercise.save()

        messages.success(request, "Day exercise updated successfully.")
        return redirect("dashboard_program_day_exercises")

    return render(request, "dashboard/program_day_exercise_form.html", {
        "title": "Edit Day Exercise",
        "day_exercise": day_exercise,
        "program_days": program_days,
        "exercises": exercises,
    })


@staff_member_required
def dashboard_program_day_exercise_delete(request, day_exercise_id):
    day_exercise = get_object_or_404(ProgramDayExercise, id=day_exercise_id)

    if request.method == "POST":
        day_exercise.delete()
        messages.success(request, "Day exercise deleted successfully.")

    return redirect("dashboard_program_day_exercises")