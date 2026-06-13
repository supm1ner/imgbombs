# ImgBombs

Генератор «бомб»-изображений для стресс-тестирования. Создаёт PNG/SVG файлы огромных размеров из маленьких входных данных (decompression bomb).

## Возможности

- Генерация PNG/SVG от 300MB до 10GB+
- Дефляционная бомба (PNG)
- Гигабайтные SVG через вложенные entity-расширения
- Бенчмаркинг генерации

## Использование

```bash
python generate_bomb_png.py    # PNG бомба
python generate_10gb_svg.py    # SVG на 10GB
python generate_svg.py         # Обычная SVG бомба
python benchmark_svg.py        # Бенчмарк
```

## Файлы

- `generate_bomb_png.py` — PNG decompression bomb
- `generate_10gb_svg.py` — 10GB SVG bomb
- `generate_svg.py` — SVG bomb generator
- `benchmark_svg.py` — тест производительности
- `resize_svg.py` — утилита изменения размера
