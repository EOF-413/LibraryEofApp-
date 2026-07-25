import time
import json
import urllib.request
import urllib.error

from ..LogSystem.logger import log

USER_AGENT = 'AMT-BotManager/1.0'

DEFAULT_TIMEOUT = 15
DEFAULT_ATTEMPTS = 3
DEFAULT_BACKOFF = 1.5


class Http:
    @staticmethod
    def get(url, timeout=DEFAULT_TIMEOUT, attempts=DEFAULT_ATTEMPTS, backoff=DEFAULT_BACKOFF):
        request = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
        last_error = None

        for attempt in range(1, attempts + 1):
            try:
                with urllib.request.urlopen(request, timeout=timeout) as response:
                    return response.read()
            except urllib.error.HTTPError:
                raise
            except (urllib.error.URLError, ConnectionError, OSError) as e:
                last_error = e
                if attempt < attempts:
                    log.debug(f"Попытка {attempt}/{attempts} не удалась для {url}: {e}. Повтор через {backoff * attempt:.1f} с.")
                    time.sleep(backoff * attempt)
                    continue

        raise urllib.error.URLError(last_error)

    @staticmethod
    def get_json(url, timeout=DEFAULT_TIMEOUT):
        raw = Http.get(url, timeout=timeout)
        return json.loads(raw.decode('utf-8'))

    @staticmethod
    def download(url, dest_path, progress_callback=None, timeout=DEFAULT_TIMEOUT, attempts=DEFAULT_ATTEMPTS, backoff=DEFAULT_BACKOFF):
        request = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
        last_error = None

        for attempt in range(1, attempts + 1):
            try:
                with urllib.request.urlopen(request, timeout=timeout) as response:
                    total_size = int(response.headers.get('Content-Length', 0) or 0)
                    downloaded = 0
                    with open(dest_path, 'wb') as f:
                        while True:
                            chunk = response.read(65536)
                            if not chunk:
                                break
                            f.write(chunk)
                            downloaded += len(chunk)
                            if progress_callback is not None:
                                if total_size > 0:
                                    progress_callback(min(100, int(downloaded * 100 / total_size)))
                                else:
                                    progress_callback(-1)
                return
            except urllib.error.HTTPError:
                raise
            except (urllib.error.URLError, ConnectionError, OSError) as e:
                last_error = e
                if attempt < attempts:
                    log.debug(f"Попытка {attempt}/{attempts} скачивания не удалась для {url}: {e}. Повтор через {backoff * attempt:.1f} с.")
                    time.sleep(backoff * attempt)
                    continue

        raise urllib.error.URLError(last_error)
