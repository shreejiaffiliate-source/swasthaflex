from deep_translator import GoogleTranslator
from content.models import TranslationCache

def translate_text(text, lang="en"):
    if not text or lang == "en":
        return text

    text = str(text).strip()
    if not text:
        return text

    cached = TranslationCache.objects.filter(
        original_text=text,
        language=lang
    ).first()

    if cached:
        return cached.translated_text

    try:
        translated = GoogleTranslator(
            source="auto",
            target=lang
        ).translate(text)

        TranslationCache.objects.get_or_create(
            original_text=text,
            language=lang,
            defaults={"translated_text": translated}
        )

        return translated

    except Exception as e:
        print("Translation Error:", e)
        return text