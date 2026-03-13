# Инструкция по запуску проекта

Для запуска проекта на другом компьютере выполните следующие шаги:

### 1. Подготовка окружения
Убедитесь, что у вас установлен **Python 3.10+**.

### 2. Создание виртуального окружения
В корневой папке проекта (`univer`) выполните:
```bash
python3 -m venv myenv
```

### 3. Активация окружения
- **macOS / Linux:**
  ```bash
  source myenv/bin/activate
  ```
- **Windows:**
  ```bash
  myenv\Scripts\activate
  ```

### 4. Установка зависимостей
Установите необходимые библиотеки (находясь в папке с файлом `requirements.txt`):
```bash
pip install -r requirements.txt
```

### 5. Запуск миграций
Перейдите в папку с файлом `manage.py` (`univer_book`) и примените миграции:
```bash
cd univer_book
python3 manage.py migrate
```

### 6. Создание администратора (необязательно)
Если нужно войти в админку:
```bash
python3 manage.py createsuperuser
```

### 7. Запуск сервера
```bash
python3 manage.py runserver
```

Теперь сайт доступен по адресу: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
Админка: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)
