"""Illustrative portfolio example: static stage labels, no private implementation."""

import json


def main() -> None:
    """Print synthetic project metadata without processing documents or services."""
    overview = {
        "project": "Автодор · движок проверки документации",
        "example_kind": "illustrative_static_description",
        "implements_document_validation": False,
        "stages": [
            "Извлечение документа",
            "Поиск нормативных оснований",
            "Модельный анализ",
            "Сопоставление доказательств",
            "Правила и семантическая оценка",
            "Описание сохранённого результата",
        ],
    }
    print(json.dumps(overview, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
