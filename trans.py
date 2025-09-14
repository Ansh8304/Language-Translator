
from googletrans import Translator
def translate_text(text, dest_language):
    translator = Translator()
    translation = translator.translate(text, dest=dest_language)
    return translation.text



langselect = { 
    "hindi": "hi",
    "marathi": "mr",
    "english": "en",
    "gujrati": "gu",
    "marwari": "mwr",
    "punjabi": "pa",
    "bengali": "bn",
    "tamil": "ta",
    "telugu": "te",
    "kannada": "kn",
    "malayalam": "ml",
    "odia": "or",
    "assamese": "as",
    "urdu": "ur",
    "sanskrit": "sa",
    "nepali": "ne",
    "sindhi": "sd",

}


text = input("Enter text to translate: ")
Enterlang = input("Enter Language You Want to Translate: ").lower()
translated_text = translate_text(text, Enterlang if Enterlang in langselect.values() else langselect.get(Enterlang, "en"))
print(f"Original: {text}")
print(f"Translated: {translated_text}")


