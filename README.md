### Django course 28112026

Инструкция для запуска проекта

1. Создать виртуальное окружение
```bash
python -m venv django_venv
```
2. Активировать виртуальное окружение
```bash
source django_venv/bin/activate
```
3. Установить библиотеки из файла `requirements.txt`
```bash
python -m pip install -r requirements.txt
```
4. Применить миграции
```bash
python manage.py migrate
```
5. Запуск сервера
```bash
python manage.py runserver
```

### Запуск `ipython` в контексте `django` приложений
```
python manage.py shell_plus --ipython
```

### Дополнительно
1. Полезное расширение для шаблонов: `django` 
```
ext install batisteo.vscode-django
```
2. Добавить в `settings.json` для VSCode:
```
{
    "emmet.includeLanguages": {
            "django-html": "html"
        },
    "files.associations": {
        "*.html": "django-html"
    }
}
```
