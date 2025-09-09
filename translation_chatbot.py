from deep_translator import GoogleTranslator
from langdetect import detect

def translate_text(text, target_lang):
    try:
        # Detect the source language
        src_lang = detect(text)

        # Perform translation
        translated = GoogleTranslator(source=src_lang, target=target_lang).translate(text)
        return src_lang, translated
    except Exception as e:
        return None, f"Error: {str(e)}"

def main():
    print("🌍 Language Translation Chatbot")
    print("Type 'exit' to quit.\n")

    # Available target languages
    languages = {
        "en": "English",
        "es": "Spanish",
        "fr": "French",
        "de": "German",
        "hi": "Hindi",
        "te": "Telugu",
        "ta": "Tamil"
    }

    print("Available target languages:")
    for code, name in languages.items():
        print(f"{code} → {name}")

    target_lang = input("\nEnter target language code (e.g., en, es, hi): ").strip().lower()

    if target_lang not in languages:
        print("❌ Invalid language code. Defaulting to English (en).")
        target_lang = "en"

    while True:
        text = input("\nYou: ")
        if text.lower() == "exit":
            print("👋 Goodbye!")
            break

        src_lang, translated = translate_text(text, target_lang)
        if src_lang:
            print(f"[Detected: {src_lang}] → {languages.get(target_lang, target_lang)}")
        print("Bot:", translated)

if __name__ == "__main__":
    main()
