from django.db import models
from django.conf import settings


class UserPreference(models.Model):
    FITNESS_LEVEL_CHOICES = (
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    )

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='preference'
    )
    primary_goal = models.CharField(max_length=100, blank=True, null=True)
    focus_areas = models.JSONField(default=list, blank=True)
    fitness_level = models.CharField(max_length=50, choices=FITNESS_LEVEL_CHOICES, default='beginner')
    daily_minutes = models.IntegerField(default=10)
    reminder_enabled = models.BooleanField(default=True)
    reminder_time = models.TimeField(blank=True, null=True)
    onboarding_completed = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} Preference"


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    icon = models.ImageField(upload_to='category_icons/', blank=True, null=True)
    cover_image = models.ImageField(upload_to='category_covers/', blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    sort_order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    name_hi = models.CharField(max_length=100, blank=True, null=True)
    name_gu = models.CharField(max_length=100, blank=True, null=True)

    description_hi = models.TextField(blank=True, null=True)
    description_gu = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name
    
class Program(models.Model):
    DIFFICULTY_CHOICES = (
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='programs'
    )
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True, null=True)
    difficulty = models.CharField(
        max_length=50,
        choices=DIFFICULTY_CHOICES,
        default='beginner'
    )
    total_minutes = models.IntegerField(default=5)
    cover_image = models.ImageField(upload_to='program_covers/', blank=True, null=True)
    banner_image = models.ImageField(upload_to='program_banners/', blank=True, null=True)
    is_premium = models.BooleanField(default=False)
    program_type = models.CharField(max_length=100, default='stretch')
    sort_order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    title_hi = models.CharField(max_length=200, blank=True, null=True)
    title_gu = models.CharField(max_length=200, blank=True, null=True)

    description_hi = models.TextField(blank=True, null=True)
    description_gu = models.TextField(blank=True, null=True)    

    def __str__(self):
        return self.title
    
class Exercise(models.Model):
    DIFFICULTY_CHOICES = (
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    )

    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    short_description = models.TextField(blank=True, null=True)
    instructions = models.TextField(blank=True, null=True)
    difficulty = models.CharField(max_length=50, choices=DIFFICULTY_CHOICES, default='beginner')
    duration_seconds_default = models.IntegerField(default=30)
    rest_seconds_default = models.IntegerField(default=10)
    calories_estimate = models.IntegerField(default=5)
    thumbnail = models.ImageField(upload_to='exercise_thumbnails/', blank=True, null=True)
    animation_file = models.FileField(
    upload_to='exercise_animations/',
    blank=True,
    null=True
    )

    video_file = models.FileField(
        upload_to='exercise_videos/',
        blank=True,
        null=True
    )
    body_area = models.CharField(max_length=100, blank=True, null=True)
    is_premium = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    name_hi = models.CharField(max_length=200, blank=True, null=True)
    name_gu = models.CharField(max_length=200, blank=True, null=True)

    instructions_hi = models.TextField(blank=True, null=True)
    instructions_gu = models.TextField(blank=True, null=True)

    short_description_hi = models.TextField(blank=True, null=True)
    short_description_gu = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class ProgramDay(models.Model):
    program = models.ForeignKey(Program, on_delete=models.CASCADE, related_name='days')
    day_number = models.IntegerField(default=1)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    estimated_minutes = models.IntegerField(default=5)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    title_hi = models.CharField(max_length=200, blank=True, null=True)
    title_gu = models.CharField(max_length=200, blank=True, null=True)

    description_hi = models.TextField(blank=True, null=True)
    description_gu = models.TextField(blank=True, null=True)

    class Meta:
        unique_together = ('program', 'day_number')
        ordering = ['day_number']

    def __str__(self):
        return f"{self.program.title} - Day {self.day_number}"


class ProgramDayExercise(models.Model):
    program_day = models.ForeignKey(ProgramDay, on_delete=models.CASCADE, related_name='day_exercises')
    exercise = models.ForeignKey(Exercise, on_delete=models.CASCADE, related_name='program_entries')
    sequence = models.IntegerField(default=1)
    duration_seconds = models.IntegerField(default=30)
    rest_seconds = models.IntegerField(default=10)

    class Meta:
        ordering = ['sequence']

    def __str__(self):
        return f"{self.program_day} - {self.sequence}. {self.exercise.name}"

class WorkoutProgress(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='workout_progress'
    )
    program = models.ForeignKey(
        Program,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    program_title = models.CharField(max_length=200)
    total_exercises = models.IntegerField(default=0)
    total_minutes = models.IntegerField(default=0)
    completed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.program_title}"

# Challenge
class Challenge(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True, null=True)
    duration_days = models.IntegerField(default=7)
    cover_image = models.ImageField(upload_to='challenge_covers/', blank=True, null=True)
    is_active = models.BooleanField(default=True)

    title_hi = models.CharField(max_length=200, blank=True, null=True)
    title_gu = models.CharField(max_length=200, blank=True, null=True)

    description_hi = models.TextField(blank=True, null=True)
    description_gu = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title

# UserChallenge    
class UserChallenge(models.Model):
    STATUS_CHOICES = (
        ('active', 'Active'),
        ('completed', 'Completed'),
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    challenge = models.ForeignKey(Challenge, on_delete=models.CASCADE)
    start_date = models.DateField(auto_now_add=True)
    completed_days = models.IntegerField(default=0)
    last_completed_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')

    def __str__(self):
        return f"{self.user.username} - {self.challenge.title}"
    
class TranslationCache(models.Model):
    original_text = models.TextField()
    language = models.CharField(max_length=10)
    translated_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('original_text', 'language')
        indexes = [
            models.Index(fields=['language']),
        ]

    def __str__(self):
        return f"{self.language} - {self.original_text[:40]}"