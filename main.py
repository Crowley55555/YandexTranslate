from translate import yandex_translate

result = yandex_translate({
    "message": "Hello! How are you today? I hope everything is going well.",
    "target_language": "ru",
    "yandex_api_key": "",
    "yandex_folder_id": ""
})
print(result["translation"])  # → Привет, как дела?