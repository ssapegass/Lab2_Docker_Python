import googletrans
from googletrans import Translator
from googletrans.constants import LANGUAGES

translator = Translator()

LANG_NAME_TO_CODE = {name.lower(): code for code, name in LANGUAGES.items()}

def TransLate(text_str, lang_code_or_name):
    """
    Функція для перекладу тексту.
    text_str: текстовий рядок, який необхідно перекласти.
    lang_code_or_name: код ISO-639 або назва мови, на яку необхідно перекласти.
    Повертає перекладений текстовий рядок або повідомлення про помилку.
    """
    try:
        target_lang = lang_code_or_name.lower()
        
        if len(target_lang) > 2:
            target_lang_code = LANG_NAME_TO_CODE.get(target_lang)
            if not target_lang_code:
                return f"Помилка: Невідома мова або код '{lang_code_or_name}'"
        else:
            if target_lang not in LANGUAGES:
                 return f"Помилка: Невідомий код мови '{lang_code_or_name}'"
            target_lang_code = target_lang

        translation = translator.translate(text_str, dest=target_lang_code)
        return translation.text
    except Exception as e:
        return f"Помилка перекладу: {e}"

def LangDetect(txt):
    """
    Функція, яка повертає мову тексту і його confidence.
    """
    try:
        detection = translator.detect(txt)
        return f"Detected(lang={detection.lang}, confidence={detection.confidence})"
    except Exception as e:
        return f"Помилка визначення мови: {e}"

def CodeLang(lang):
    """
    Функція, яка повертає код мови, якщо в параметрі lang міститься назва мови,
    або повертає назву мови, якщо в параметрі lang міститься її код.
    """
    lang_input_lower = lang.lower()

    if len(lang_input_lower) == 2:
        return LANGUAGES.get(lang_input_lower, f"Невідомий код мови '{lang}'")
    else:
        return LANG_NAME_TO_CODE.get(lang_input_lower, f"Невідома назва мови '{lang}'")

if __name__ == "__main__":
    
    txt = "Доброго дня. Як справи?"
    lang = "en"
    

    print(txt)
    print(LangDetect(txt))
    print(TransLate(txt, lang))
    print(CodeLang("En"))
    print(CodeLang("English"))
    
    # Додаткові тести
    print("\n--- Додаткові тести ---")
    print(f'Переклад на французьку ("fr"): {TransLate("Привіт", "fr")}')
    print(f'Переклад на Іспанську ("Spanish"): {TransLate("До побачення", "Spanish")}')
    print(f'Визначення мови тексту "Hello world": {LangDetect("Hello world")}')
    print(f'Код для "German": {CodeLang("German")}')
    print(f'Назва для "de": {CodeLang("de")}')