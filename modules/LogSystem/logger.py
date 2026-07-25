from os import (
    path,
    getcwd,
    remove,
    listdir,
    makedirs,
)

from datetime import (
    datetime
)

from logging import (
    getLogger,
    DEBUG,
    INFO,
    WARNING,
    ERROR,
    CRITICAL,
    Filter,
    Formatter,
    NullHandler
)

from logging.handlers import (
    RotatingFileHandler
)


class Debug:
    _logger = None
    _initialized = False
    _start_time = datetime.now()

    @classmethod
    def _clear(cls, log_dir, keep=5):
        if not path.exists(log_dir):
            return

        log_files = [f for f in listdir(log_dir) if f.endswith('.log')]

        if len(log_files) <= keep:
            return

        log_files.sort()

        for old_file in log_files[:-keep]:
            try:
                remove(path.join(log_dir, old_file))
            except Exception:
                pass

    @classmethod
    def _path(cls, category):
        logs_dir = path.join(getcwd(), "logs")
        category_dir = path.join(logs_dir, category)
        makedirs(category_dir, exist_ok=True)

        cls._time = cls._start_time.strftime("%H.%M.%S_%d.%m.%Y")

        log_file = path.join(category_dir, f"{cls._time}.log")

        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(
                f"[{datetime.now().strftime('%d.%m.%Y %H:%M:%S')}] "
                f"[logger.py] -> "
                f"Логирование инициализировано: "
                f"{cls._start_time.strftime('%H:%M:%S %d.%m.%Y')}.\n"
            )

        cls._clear(category_dir, 5)
        return log_file

    @classmethod
    def setup(cls):
        if cls._initialized:
            return cls._logger

        cls._logger = getLogger(__name__)
        cls._logger.setLevel(DEBUG)
        cls._logger.propagate = False

        class LevelFilter(Filter):
            def __init__(self, levels):
                self.levels = levels

            def filter(self, record):
                return record.levelno in self.levels

        class CriticalFilter(Filter):
            def filter(self, record):
                return record.levelno >= CRITICAL

        categories = {
            "critical": CriticalFilter(),
            "errors": LevelFilter([ERROR]),
            "warnings": LevelFilter([WARNING]),
            "info": LevelFilter([INFO]),
            "debug": LevelFilter([DEBUG])
        }

        for category_name, level_filter in categories.items():
            log_path = cls._path(category_name)

            handler = RotatingFileHandler(
                log_path,
                maxBytes=10 * 1024 * 1024,
                backupCount=0,
                encoding='utf-8'
            )
            handler.setLevel(DEBUG)
            handler.addFilter(level_filter)

            formatter = Formatter(
                '[%(asctime)s] [%(levelname)s] [%(filename)s] [%(funcName)s] [%(lineno)d] -> %(message)s',
                datefmt='%d.%m.%Y %H:%M:%S'
            )

            handler.setFormatter(formatter)
            cls._logger.addHandler(handler)

        cls._logger.addHandler(NullHandler())

        cls._initialized = True

        cls._logger.info("Логирование инициализировано.")
        cls._logger.info(f"Дата инициализации: {cls._start_time.strftime('%H:%M:%S %d.%m.%Y')}.\n")

        return cls._logger


def get_logger():
    return Debug.setup()


log = get_logger()

__all__ = ['log', 'get_logger', 'Debug']
