# Средний рейтинг товаров по брендам

Консольная программа читает один или несколько CSV с товарами, считает средний рейтинг каждого бренда и выводит таблицу в порядке убывания рейтинга.

## Пример

```bash
python -m pip install -r requirements.txt
python main.py --files inputs/products1.csv inputs/products2.csv --report average-rating
```

Входные файлы содержат столбцы `name`, `brand`, `price` и `rating`. Для двух файлов из папки [inputs](inputs) получаются такие средние рейтинги:

| Бренд | Рейтинг |
| --- | ---: |
| apple | 4.55 |
| samsung | 4.53 |
| xiaomi | 4.37 |

## Тесты

```bash
python -m pytest -q
```

[Тесты](tests/test_average_rating.py) проверяют расчёт по двум CSV, сортировку и запуск отчёта через командную строку. Второй тест также проверяет, что `Apple` и `apple` попадают в одну группу.

Реализация отчётов находится в [src/ratings/reports](src/ratings/reports). Чтобы добавить отчёт, реализуй метод `build` в классе-наследнике `Report` и зарегистрируй класс в `registry.py`.

