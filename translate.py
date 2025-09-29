def yandex_translate(arguments):
    """
    Переводит текст на целевой язык через Yandex Translate API.

    arguments: dict с ключами:
        - "message": str — текст для перевода
        - "target_language": str — код языка (например, "uk", "en", "de")
        - "yandex_api_key": str — API-ключ из сервисного аккаунта Yandex Cloud
        - "yandex_folder_id": str — ID каталога в Yandex Cloud

    Возвращает: {"provider": "yandex", "translation": str}
    """
    import requests

    # Поддерживаемые языки (основные, согласно документации Yandex)
    SUPPORTED_LANGS = {
        "af", "am", "ar", "az", "ba", "be", "bg", "bn", "bs", "ca", "ceb", "cs", "cy", "da",
        "de", "el", "en", "eo", "es", "et", "eu", "fa", "fi", "fr", "ga", "gd", "gl", "gu",
        "he", "hi", "hr", "ht", "hu", "hy", "id", "is", "it", "ja", "jv", "ka", "kk", "km",
        "kn", "ko", "ky", "la", "lb", "lo", "lt", "lv", "mg", "mi", "mk", "ml", "mn", "mr",
        "ms", "mt", "my", "ne", "nl", "no", "ny", "pa", "pl", "ps", "pt", "ro", "ru", "si",
        "sk", "sl", "sm", "sn", "so", "sq", "sr", "st", "su", "sv", "sw", "ta", "te", "tg",
        "th", "tl", "tr", "uk", "ur", "uz", "vi", "xh", "yi", "yo", "zh", "zu"
    }

    # Проверка обязательных параметров
    required = ["message", "target_language", "yandex_api_key", "yandex_folder_id"]
    for key in required:
        if key not in arguments:
            raise ValueError(f"Обязательный параметр '{key}' отсутствует")

    message = arguments["message"]
    target_language = arguments["target_language"].strip()
    api_key = arguments["yandex_api_key"]
    folder_id = arguments["yandex_folder_id"]

    # Нормализация китайского
    if target_language == "zh":
        target_language = "zh-CN"

    # Предупреждение при нестандартном языке
    if target_language not in SUPPORTED_LANGS:
        print(f"Предупреждение: язык '{target_language}' может не поддерживаться Yandex Translate. Продолжаем...")

    try:
        response = requests.post(
            "https://translate.api.cloud.yandex.net/translate/v2/translate",
            headers={
                "Authorization": f"Api-Key {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "folderId": folder_id,
                "texts": [message],
                "targetLanguageCode": target_language
            },
            timeout=30
        )
        response.raise_for_status()
        translation = response.json()["translations"][0]["text"]
        return {"provider": "yandex", "translation": translation}


    except Exception as e:

        # Получаем детали ошибки от Yandex

        if hasattr(e, 'response') and e.response is not None:

            error_detail = e.response.text

            raise RuntimeError(f"Ошибка Yandex Translate API: {error_detail}")

        else:

            raise RuntimeError(f"Ошибка Yandex Translate API: {e}")