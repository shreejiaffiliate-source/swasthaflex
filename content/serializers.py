from rest_framework import serializers
from .models import (
    Category,
    Program,
    Exercise,
    ProgramDay,
    ProgramDayExercise,
    UserPreference,
    WorkoutProgress,
    Challenge,
    UserChallenge,
)


def get_lang(context):
    request = context.get("request")
    if request:
        return request.GET.get("lang", "en")
    return "en"


def pick_lang(obj, field_name, lang):
    if lang == "gu":
        return getattr(obj, f"{field_name}_gu", None) or getattr(obj, field_name, "")
    if lang == "hi":
        return getattr(obj, f"{field_name}_hi", None) or getattr(obj, field_name, "")
    return getattr(obj, field_name, "")


class UserPreferenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserPreference
        fields = [
            'id',
            'primary_goal',
            'focus_areas',
            'fitness_level',
            'daily_minutes',
            'reminder_enabled',
            'reminder_time',
            'onboarding_completed',
        ]


class CategorySerializer(serializers.ModelSerializer):
    icon_url = serializers.SerializerMethodField()
    cover_image_url = serializers.SerializerMethodField()
    name = serializers.SerializerMethodField()
    description = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = [
            'id',
            'name',
            'slug',
            'icon',
            'icon_url',
            'cover_image',
            'cover_image_url',
            'description',
            'sort_order',
            'is_active',
        ]

    def get_name(self, obj):
        return pick_lang(obj, "name", get_lang(self.context))

    def get_description(self, obj):
        return pick_lang(obj, "description", get_lang(self.context))

    def get_icon_url(self, obj):
        request = self.context.get('request')
        if obj.icon and request:
            return request.build_absolute_uri(obj.icon.url)
        return None

    def get_cover_image_url(self, obj):
        request = self.context.get('request')
        if obj.cover_image and request:
            return request.build_absolute_uri(obj.cover_image.url)
        return None


class ExerciseSerializer(serializers.ModelSerializer):
    thumbnail_url = serializers.SerializerMethodField()
    animation_file_url = serializers.SerializerMethodField()
    video_file_url = serializers.SerializerMethodField()
    name = serializers.SerializerMethodField()
    short_description = serializers.SerializerMethodField()
    instructions = serializers.SerializerMethodField()
    body_area = serializers.SerializerMethodField()

    class Meta:
        model = Exercise
        fields = [
            'id',
            'name',
            'slug',
            'short_description',
            'instructions',
            'difficulty',
            'duration_seconds_default',
            'rest_seconds_default',
            'calories_estimate',
            'thumbnail_url',
            'body_area',
            'animation_file_url',
            'video_file_url',
        ]

    def get_name(self, obj):
        return pick_lang(obj, "name", get_lang(self.context))

    def get_short_description(self, obj):
        return pick_lang(obj, "short_description", get_lang(self.context))

    def get_instructions(self, obj):
        return pick_lang(obj, "instructions", get_lang(self.context))

    def get_body_area(self, obj):
        return obj.body_area

    def get_thumbnail_url(self, obj):
        request = self.context.get('request')
        if obj.thumbnail and request:
            return request.build_absolute_uri(obj.thumbnail.url)
        return None

    def get_animation_file_url(self, obj):
        request = self.context.get('request')
        if obj.animation_file and request:
            return request.build_absolute_uri(obj.animation_file.url)
        return None

    def get_video_file_url(self, obj):
        request = self.context.get('request')
        if obj.video_file and request:
            return request.build_absolute_uri(obj.video_file.url)
        return None


class ProgramDayExerciseSerializer(serializers.ModelSerializer):
    exercise = ExerciseSerializer()

    class Meta:
        model = ProgramDayExercise
        fields = [
            'id',
            'sequence',
            'duration_seconds',
            'rest_seconds',
            'exercise',
        ]


class ProgramDaySerializer(serializers.ModelSerializer):
    day_exercises = ProgramDayExerciseSerializer(many=True)
    title = serializers.SerializerMethodField()
    description = serializers.SerializerMethodField()

    class Meta:
        model = ProgramDay
        fields = [
            'id',
            'day_number',
            'title',
            'description',
            'estimated_minutes',
            'day_exercises',
        ]

    def get_title(self, obj):
        return pick_lang(obj, "title", get_lang(self.context))

    def get_description(self, obj):
        return pick_lang(obj, "description", get_lang(self.context))


class ProgramSerializer(serializers.ModelSerializer):
    title = serializers.SerializerMethodField()
    description = serializers.SerializerMethodField()

    class Meta:
        model = Program
        fields = [
            'id',
            'title',
            'slug',
            'description',
            'difficulty',
            'total_minutes',
            'program_type',
            'is_active',
        ]

    def get_title(self, obj):
        return pick_lang(obj, "title", get_lang(self.context))

    def get_description(self, obj):
        return pick_lang(obj, "description", get_lang(self.context))


class ProgramDetailSerializer(serializers.ModelSerializer):
    days = ProgramDaySerializer(many=True)
    title = serializers.SerializerMethodField()
    description = serializers.SerializerMethodField()

    class Meta:
        model = Program
        fields = [
            'id',
            'title',
            'slug',
            'description',
            'difficulty',
            'total_minutes',
            'program_type',
            'days',
        ]

    def get_title(self, obj):
        return pick_lang(obj, "title", get_lang(self.context))

    def get_description(self, obj):
        return pick_lang(obj, "description", get_lang(self.context))


class WorkoutProgressSerializer(serializers.ModelSerializer):
    program_title = serializers.SerializerMethodField()

    class Meta:
        model = WorkoutProgress
        fields = [
            'id',
            'program_title',
            'total_exercises',
            'total_minutes',
            'completed_at',
        ]

    def get_program_title(self, obj):
        if obj.program:
            return pick_lang(
                obj.program,
                "title",
                get_lang(self.context)
            )

        return obj.program_title


class ChallengeSerializer(serializers.ModelSerializer):
    title = serializers.SerializerMethodField()
    description = serializers.SerializerMethodField()

    class Meta:
        model = Challenge
        fields = [
            'id',
            'title',
            'slug',
            'description',
            'duration_days',
            'cover_image',
            'is_active',
        ]

    def get_title(self, obj):
        return pick_lang(obj, "title", get_lang(self.context))

    def get_description(self, obj):
        return pick_lang(obj, "description", get_lang(self.context))


class UserChallengeSerializer(serializers.ModelSerializer):
    challenge = ChallengeSerializer()

    class Meta:
        model = UserChallenge
        fields = [
            'id',
            'challenge',
            'start_date',
            'completed_days',
            'status',
            'last_completed_date',
        ]