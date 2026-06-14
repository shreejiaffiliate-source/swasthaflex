from django.core.management.base import BaseCommand
from deep_translator import GoogleTranslator
from content.models import Category, Program, Exercise, ProgramDay, Challenge


def translate(text, lang):
    if not text:
        return ""

    try:
        return GoogleTranslator(source="auto", target=lang).translate(str(text))
    except Exception as e:
        print(f"Translate error: {text} -> {lang} | {e}")
        return ""


class Command(BaseCommand):
    help = "Fill Hindi and Gujarati translations"

    def handle(self, *args, **kwargs):
        self.stdout.write("Starting translation...")

        for obj in Category.objects.all():
            obj.name_hi = obj.name_hi or translate(obj.name, "hi")
            obj.name_gu = obj.name_gu or translate(obj.name, "gu")
            obj.description_hi = obj.description_hi or translate(obj.description, "hi")
            obj.description_gu = obj.description_gu or translate(obj.description, "gu")
            obj.save()
            print("Category:", obj.name)

        for obj in Program.objects.all():
            obj.title_hi = obj.title_hi or translate(obj.title, "hi")
            obj.title_gu = obj.title_gu or translate(obj.title, "gu")
            obj.description_hi = obj.description_hi or translate(obj.description, "hi")
            obj.description_gu = obj.description_gu or translate(obj.description, "gu")
            obj.save()
            print("Program:", obj.title)

        for obj in Exercise.objects.all():
            obj.name_hi = obj.name_hi or translate(obj.name, "hi")
            obj.name_gu = obj.name_gu or translate(obj.name, "gu")
            obj.short_description_hi = obj.short_description_hi or translate(obj.short_description, "hi")
            obj.short_description_gu = obj.short_description_gu or translate(obj.short_description, "gu")
            obj.instructions_hi = obj.instructions_hi or translate(obj.instructions, "hi")
            obj.instructions_gu = obj.instructions_gu or translate(obj.instructions, "gu")
            obj.save()
            print("Exercise:", obj.name)

        for obj in ProgramDay.objects.all():
            obj.title_hi = obj.title_hi or translate(obj.title, "hi")
            obj.title_gu = obj.title_gu or translate(obj.title, "gu")
            obj.description_hi = obj.description_hi or translate(obj.description, "hi")
            obj.description_gu = obj.description_gu or translate(obj.description, "gu")
            obj.save()
            print("ProgramDay:", obj.title)

        for obj in Challenge.objects.all():
            obj.title_hi = obj.title_hi or translate(obj.title, "hi")
            obj.title_gu = obj.title_gu or translate(obj.title, "gu")
            obj.description_hi = obj.description_hi or translate(obj.description, "hi")
            obj.description_gu = obj.description_gu or translate(obj.description, "gu")
            obj.save()
            print("Challenge:", obj.title)

        self.stdout.write(self.style.SUCCESS("All translations completed!"))