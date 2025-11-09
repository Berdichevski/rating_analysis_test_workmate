Скрипт для формирования отчётов по CSV с товарами.

## Установка

```bash
pip install -r requirements.txt
```

## Запуск

```bash
 python main.py --files inputs/products1.csv inputs/products2.csv --report average-rating
```

Выводится таблица с брендами и их средним рейтингом по всем переданным файлам (сортировка по убыванию рейтинга).

## Архитектура и расширение

Отчёты сделаны в виде классов (`ratings/reports/*`) и регистрируются в `ratings/reports/registry.py`.
Чтобы добавить новый отчёт, нужно создать класс-наследник `Report` с определенным методом `build` и добавить его в `_REGISTRY`.


## Тесты

```bash
pytest -q --cov=ratings
```

## Зависимости

- `tabulate` — только для красивого вывода в консоль
- Тесты: `pytest`, `pytest-cov`
