# UI автотесты (ТЗ)
![img.png](img.png)
## Стек
- Python 3
- Selenium
- PyTest

## Реализовано
- Page Object Model
- Page Factory (локаторы)
- Fluent Interface
- Позитивный и негативный тесты

## Тест-кейсы

### Позитивный тест
1. Открыть страницу
2. Заполнить все поля корректными данными
3. Нажать Submit
4. Проверить появление алерта "Message received!"

### Негативный тест
1. Открыть страницу
2. Не заполнять поле Name
3. Заполнить остальные поля
4. Нажать Submit
5. Проверить, что форма невалидна (поле Name пустое)

## Запуск

1. Создать виртуальное окружение:
```bash
py -m venv venv
```
2. Активировать виртуальное окружение:
```bash
.\venv\Scripts\activate
```
3. Установить зависимости:
```bash
pip install selenium pytest

или

pip install -r requirements.txt
```
4. Запустить тесты
```bash
pytest
```



