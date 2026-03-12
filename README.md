# Password Generator

Простой генератор паролей без зависимостей.

## Требования

- Python 3.9+ (должно работать и на более ранних 3.x, но не тестировалось)

## Запуск

```bash
python password_generator.py <длина> [опции]
```

Опции:

- `-l`, `--letters` — буквы `a-zA-Z`
- `-d`, `--digits` — цифры `0-9`
- `-s`, `--symbols` — символы (`string.punctuation`)

Если опции не указаны, используются **все** наборы (буквы+цифры+символы).

## Примеры

Сгенерировать пароль длиной 16 (по умолчанию буквы+цифры+символы):

```bash
python password_generator.py 16
```

Только буквы и цифры:

```bash
python password_generator.py 20 --letters --digits
```

Только цифры:

```bash
python password_generator.py 8 --digits
```

Только символы:

```bash
python password_generator.py 12 --symbols
```

Показать справку:

```bash
python password_generator.py -h
```
