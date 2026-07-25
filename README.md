# LibraryEofApp (LEA)

**LEA** - это библиотека утилит для работы с приложением EofApp. Содержит классы для работы с путями.

## Особенности

- Определение типа запуска (.exe или source)
- Работа с путями приложения
- Интеграция с LibraryLogSystem (LLS)

## Установка

```
from modules import AppType, AppPaths
```

## Использование

### AppType

Определение типа запуска приложения.

```py
from modules import AppType

if AppType.is_exe():
    print("Запущено как .exe")
else:
    print("Запущено из исходного кода")

if AppType.is_source():
    print("Запущено из исходного кода")
```

### AppPaths

Работа с путями приложения.

```py
from modules import AppPaths

# Корневая директория приложения

root = AppPaths.root()

# Директория для логов

logs = AppPaths.logs()

# Временная директория

temp = AppPaths.temp()

# Путь к ресурсу (поддерживает .exe и source)

ourceres = AppPaths.resource('styles/main.css')
resource = AppPaths.resource('data/config.json')
```

## API

### AppType

```py
class AppType:
```

Статический класс для определения типа запуска.

Методы:

```py
- is_exe() -> bool: Проверяет, запущено ли приложение как .exe
- is_source() -> bool: Проверяет, запущено ли приложение из исходного кода
```

### AppPaths

```py
class AppPaths:
```

Статический класс для работы с путями.

Методы:

```py
- root() -> str: Корневая директория приложения
- resource(relative_path: str) -> str: Путь к ресурсу
- logs() -> str: Директория для логов
- temp() -> str: Временная директория
````

## Структура

````py
modules/
└── EofApp/
    ├── __init__.py
    └── paths.py          # AppType, AppPaths
```

## Зависимости
- LibraryLogSystem (LLS)
