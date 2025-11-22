import argparse
import sys
from typing import Optional
class Config:
    def __init__(self):
        self.package_name: Optional[str] = None
        self.repo_url: Optional[str] = None
        self.test_mode: bool = False
        self.tree_output: bool = False
        self.max_depth: int = 10
        self.filter_substring: Optional[str] = None

    def __str__(self) -> str:
        config_items = [
            f"package_name: {self.package_name}",
            f"repo_url: {self.repo_url}",
            f"test_mode: {self.test_mode}",
            f"tree_output: {self.tree_output}",
            f"max_depth: {self.max_depth}",
            f"filter_substring: {self.filter_substring}"
        ]
        return "\n".join(config_items)


class ConfigurationError(Exception):
    pass


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Анализатор зависимостей пакетов",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        'package_name',
        type=str,
        help='Имя анализируемого пакета'
    )

    # Опциональные параметры
    parser.add_argument(
        '--repo-url',
        type=str,
        required=True,
        help='URL-адрес репозитория или путь к файлу тестового репозитория'
    )

    parser.add_argument(
        '--test-mode',
        action='store_true',
        default=False,
        help='Режим работы с тестовым репозиторием'
    )

    parser.add_argument(
        '--tree-output',
        action='store_true',
        default=False,
        help='Режим вывода зависимостей в формате ASCII-дерева'
    )

    parser.add_argument(
        '--max-depth',
        type=int,
        default=10,
        help='Максимальная глубина анализа зависимостей (по умолчанию: 10)'
    )

    parser.add_argument(
        '--filter',
        type=str,
        dest='filter_substring',
        help='Подстрока для фильтрации пакетов'
    )

    return parser.parse_args()


def validate_config(config: Config) -> None:
    """Валидация параметров конфигурации"""

    # Проверка обязательных параметров
    if not config.package_name:
        raise ConfigurationError("Имя пакета обязательно для указания")

    if not config.repo_url:
        raise ConfigurationError("URL репозитория обязателен для указания")

    if config.max_depth <= 0:
        raise ConfigurationError("Максимальная глубина должна быть положительным числом")

    if config.max_depth > 100:
        raise ConfigurationError("Максимальная глубина не может превышать 100")

    if config.repo_url.startswith(('http://', 'https://')):
        pass
    else:
        if config.test_mode:
            import os
            if not os.path.exists(config.repo_url):
                raise ConfigurationError(f"Файл репозитория не найден: {config.repo_url}")


def create_config_from_args(args: argparse.Namespace) -> Config:
    config = Config()

    config.package_name = args.package_name
    config.repo_url = args.repo_url
    config.test_mode = args.test_mode
    config.tree_output = args.tree_output
    config.max_depth = args.max_depth
    config.filter_substring = args.filter_substring

    return config


def main():
    try:
        # Парсинг аргументов
        args = parse_arguments()

        # Создание конфигурации
        config = create_config_from_args(args)

        # Валидация конфигурации
        validate_config(config)

        print("=== Конфигурация приложения ===")
        print(config)
        print("===============================")

        print(f"\nАнализ пакета: {config.package_name}")
        print(f"Источник: {config.repo_url}")
        if config.test_mode:
            print("Режим: ТЕСТОВЫЙ")
        if config.tree_output:
            print("Формат вывода: ДЕРЕВО")
        print(f"Макс. глубина: {config.max_depth}")
        if config.filter_substring:
            print(f"Фильтр: {config.filter_substring}")

        print("\n Конфигурация успешно загружена и валидирована!")

    except ConfigurationError as e:
        print(f" Ошибка конфигурации: {e}", file=sys.stderr)
        sys.exit(1)
    except argparse.ArgumentError as e:
        print(f" Ошибка аргументов: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f" Неожиданная ошибка: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
"python Part1.py requests --repo-url https://github.com/psf/requests --max-depth 5"
