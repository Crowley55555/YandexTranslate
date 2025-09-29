# YandexTranslate
# Функция яндекс переводчика

## `yandex_translate`

Переводит текст на указанный язык с использованием Yandex Translate API.

### Параметры

`arguments` — словарь с обязательными ключами:

- `message` (`str`): текст для перевода.  
- `target_language` (`str`): код целевого языка (например, `"en"`, `"uk"`, `"de"`).  
- `yandex_api_key` (`str`): API-ключ сервисного аккаунта Yandex Cloud.  
- `yandex_folder_id` (`str`): идентификатор каталога в Yandex Cloud.

### Возвращаемое значение

Словарь вида:

```python
{"provider": "yandex", "translation": "переведённый текст"}
