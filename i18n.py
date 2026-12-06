"""Интернационализация (RU/EN) для LLM Server Controller.

Поддерживается два языка: "ru" и "en". Выбор текущего языка хранится в
объекте :class:`I18n`. Все строки интерфейса и сообщений берутся из словаря
``TRANSLATIONS``. PARAM_GROUPS (названия категорий и подсказки параметров)
локализуются отдельно через словари ``GROUP_TITLES`` и ``PARAM_HINTS``.
"""

from __future__ import annotations

DEFAULT_LANGUAGE = "ru"
SUPPORTED_LANGUAGES = ("ru", "en")


def _map(key: str, ru: str, en: str) -> dict:
    return {"ru": ru, "en": en}


TRANSLATIONS = {
    # --- Заголовок окна ---
    "app_title": _map("app_title", "LLM Server Controller v.0.2.2", "LLM Server Controller v.0.2.2"),

    # --- Меню ---
    "menu_file": _map("menu_file", "Файл", "File"),
    "menu_params": _map("menu_params", "Параметры", "Parameters"),
    "menu_sounds": _map("menu_sounds", "Звуки", "Sounds"),
    "menu_view": _map("menu_view", "Вид", "View"),
    "menu_terminal": _map("menu_terminal", "Терминал", "Terminal"),
    "theme_light": _map("theme_light", "Светлая тема", "Light theme"),
    "theme_dark": _map("theme_dark", "Тёмная тема", "Dark theme"),
    "terminal_title": _map("terminal_title", " Терминал ", " Terminal "),
    "terminal_clear": _map("terminal_clear", "Очистить", "Clear"),
    "terminal_close": _map("terminal_close", "Закрыть", "Close"),
    "terminal_new": _map("terminal_new", "Новая консоль", "New console"),
    "terminal_focus": _map("terminal_focus", "Фокус", "Focus"),
    "terminal_starting": _map("terminal_starting", "Запуск...", "Starting..."),
    "terminal_not_running": _map("terminal_not_running", "Не запущена", "Not running"),
    "terminal_embed_error": _map(
        "terminal_embed_error",
        "Не удалось встроить консоль: {error}",
        "Failed to embed console: {error}",
    ),
    "terminal_hint": _map("terminal_hint", "Введите команду и нажмите Enter", "Type a command and press Enter"),
    "terminal_send": _map("terminal_send", "Выполнить", "Run"),
    "terminal_stop": _map("terminal_stop", "Стоп", "Stop"),
    "terminal_stopped": _map("terminal_stopped", "--- Остановлено ---", "--- Stopped ---"),
    "terminal_external": _map("terminal_external", "Консоль", "Console"),
    "terminal_external_hint": _map(
        "terminal_external_hint",
        "Интерактивные программы (например pi) запускайте кнопкой «Консоль»",
        "Run interactive programs (e.g. pi) via the 'Console' button",
    ),
    "terminal_external_error": _map(
        "terminal_external_error",
        "Не удалось открыть системную консоль: {error}",
        "Failed to open system console: {error}",
    ),

    # --- llama-cli (запуск в терминале) ---
    "menu_cli": _map("menu_cli", "llama-cli…", "llama-cli…"),
    "btn_cli": _map("btn_cli", "CLI", "CLI"),
    "menu_bench": _map("menu_bench", "llama-bench…", "llama-bench…"),
    "btn_bench": _map("btn_bench", "Bench", "Bench"),
    "bench_title": _map("bench_title", "Замер llama-bench", "llama-bench benchmark"),
    "bench_exe_label": _map("bench_exe_label", "llama-bench:", "llama-bench:"),
    "bench_model_label": _map("bench_model_label", "Модель:", "Model:"),
    "bench_params_label": _map("bench_params_label", "Параметры:", "Parameters:"),
    "bench_custom_label": _map("bench_custom_label", "Доп. аргументы:", "Extra args:"),
    "bench_preview_label": _map("bench_preview_label", "Команда:", "Command:"),
    "bench_run": _map("bench_run", "Запустить в терминале", "Run in terminal"),
    "bench_stop": _map("bench_stop", "Стоп", "Stop"),
    "bench_not_found": _map(
        "bench_not_found",
        "Не найден llama-bench. Укажите путь вручную или установите llama.cpp (файл {exe} рядом с llama-server).",
        "llama-bench not found. Specify the path manually or install llama.cpp ({exe} next to llama-server).",
    ),
    "bench_no_model": _map(
        "bench_no_model",
        "Укажите корректный путь к файлу модели (.gguf)",
        "Specify a valid path to the model file (.gguf)",
    ),
    "bench_already_running": _map(
        "bench_already_running",
        "llama-bench уже запущен в терминале. Остановить его и запустить заново?",
        "llama-bench is already running in the terminal. Stop it and restart?",
    ),
    "bench_cli_running_warn": _map(
        "bench_cli_running_warn",
        "llama-cli уже запущен в терминале. Всё равно запустить llama-bench (предыдущая сессия будет завершена)?",
        "llama-cli is already running in the terminal. Start llama-bench anyway (previous session will be terminated)?",
    ),
    "bench_started_log": _map("bench_started_log", "--- Запуск llama-bench в терминале ---", "--- Starting llama-bench in terminal ---"),
    "bench_stopped_log": _map("bench_stopped_log", "--- llama-bench остановлен ---", "--- llama-bench stopped ---"),
    "title_select_bench_win": _map("title_select_bench_win", "Выберите llama-bench.exe", "Select llama-bench.exe"),
    "title_select_bench_unix": _map("title_select_bench_unix", "Выберите llama-bench", "Select llama-bench"),
    "bench_save_title": _map("bench_save_title", "Сохранение результата", "Save result"),
    "bench_save_enable": _map("bench_save_enable", "Сохранить результат в .txt файл", "Save result to .txt file"),
    "bench_save_dir_label": _map("bench_save_dir_label", "Папка:", "Folder:"),
    "bench_save_open": _map("bench_save_open", "Открыть", "Open"),
    "bench_save_choose_dir": _map("bench_save_choose_dir", "Выберите папку для сохранения результата bench", "Select folder to save bench result"),
    "bench_save_name_label": _map("bench_save_name_label", "Имя файла:", "File name:"),
    "bench_save_exists": _map(
        "bench_save_exists",
        "Файл уже существует. Перезаписать?\n{path}",
        "File already exists. Overwrite?\n{path}",
    ),
    "bench_finished_log": _map("bench_finished_log", "--- llama-bench завершён ---", "--- llama-bench finished ---"),
    "bench_save_to": _map("bench_save_to", "→ сохранение в: {path}", "→ saving to: {path}"),
    "bench_no_save_dir": _map(
        "bench_no_save_dir",
        "Выберите существующую папку для сохранения результата.",
        "Select an existing folder to save the result.",
    ),
    "bench_ext_window": _map(
        "bench_ext_window",
        "Запустить в отдельном окне (если встроенный терминал пуст)",
        "Run in a separate window (if the embedded terminal is blank)",
    ),
    "bench_ext_note": _map(
        "bench_ext_note",
        "→ отдельное окно консоли",
        "→ separate console window",
    ),
    "bench_replay": _map(
        "bench_replay",
        "→ повторный вывод предыдущих замеров: {count} файл(ов)",
        "→ replaying previous runs: {count} file(s)",
    ),
    "cli_title": _map("cli_title", "Запуск llama-cli", "Run llama-cli"),
    "cli_exe_label": _map("cli_exe_label", "llama-cli:", "llama-cli:"),
    "cli_model_label": _map("cli_model_label", "Модель:", "Model:"),
    "cli_params_label": _map("cli_params_label", "Параметры:", "Parameters:"),
    "cli_custom_label": _map("cli_custom_label", "Доп. аргументы:", "Extra args:"),
    "cli_preview_label": _map("cli_preview_label", "Команда:", "Command:"),
    "cli_run": _map("cli_run", "Запустить в терминале", "Run in terminal"),
    "cli_stop": _map("cli_stop", "Стоп", "Stop"),
    "cli_status_running": _map("cli_status_running", "llama-cli: работает", "llama-cli: running"),
    "cli_not_found": _map(
        "cli_not_found",
        "Не найден llama-cli. Укажите путь вручную или установите llama.cpp (файл {exe} рядом с llama-server).",
        "llama-cli not found. Specify the path manually or install llama.cpp ({exe} next to llama-server).",
    ),
    "cli_no_model": _map(
        "cli_no_model",
        "Укажите корректный путь к файлу модели (.gguf)",
        "Specify a valid path to the model file (.gguf)",
    ),
    "cli_already_running": _map(
        "cli_already_running",
        "llama-cli уже запущен в терминале. Остановить его и запустить заново?",
        "llama-cli is already running in the terminal. Stop it and restart?",
    ),
    "cli_server_running_warn": _map(
        "cli_server_running_warn",
        "Сервер уже запущен и занимает видеопамять. Продолжить запуск llama-cli?",
        "The server is already running and occupies VRAM. Start llama-cli anyway?",
    ),
    "cli_started_log": _map("cli_started_log", "--- Запуск llama-cli в терминале ---", "--- Starting llama-cli in terminal ---"),
    "cli_stopped_log": _map("cli_stopped_log", "--- llama-cli остановлен ---", "--- llama-cli stopped ---"),
    "cli_finished_log": _map("cli_finished_log", "--- llama-cli завершён ---", "--- llama-cli finished ---"),
    "title_select_cli_win": _map("title_select_cli_win", "Выберите llama-cli.exe", "Select llama-cli.exe"),
    "title_select_cli_unix": _map("title_select_cli_unix", "Выберите llama-cli", "Select llama-cli"),

    # --- Менеджер моделей (локальные + HuggingFace) ---
    "menu_models": _map("menu_models", "Модели…", "Models…"),
    "btn_models": _map("btn_models", "Модели", "Models"),
    "title_models": _map("title_models", "Модели", "Models"),
    "tab_local": _map("tab_local", "Локальные", "Local"),
    "tab_hf": _map("tab_hf", "HuggingFace", "HuggingFace"),
    "models_dir_label": _map("models_dir_label", "Папка моделей:", "Models folder:"),
    "btn_refresh": _map("btn_refresh", "Обновить", "Refresh"),
    "btn_use_model": _map("btn_use_model", "Использовать", "Use"),
    "btn_reveal": _map("btn_reveal", "Открыть папку", "Open folder"),
    "col_name": _map("col_name", "Файл", "File"),
    "col_size": _map("col_size", "Размер", "Size"),
    "col_model": _map("col_model", "Модель", "Model"),
    "col_likes": _map("col_likes", "Лайки", "Likes"),
    "col_downloads": _map("col_downloads", "Скачивания", "Downloads"),
    "col_updated": _map("col_updated", "Обновлено", "Updated"),
    "col_file": _map("col_file", "Файл", "File"),
    "hf_search_label": _map("hf_search_label", "Поиск:", "Search:"),
    "btn_search": _map("btn_search", "Найти", "Search"),
    "hf_sort_label": _map("hf_sort_label", "Сортировка:", "Sort:"),
    "hf_sort_likes": _map("hf_sort_likes", "По лайкам", "By likes"),
    "hf_sort_downloads": _map("hf_sort_downloads", "По скачиваниям", "By downloads"),
    "hf_sort_updated": _map("hf_sort_updated", "По обновлению", "By updated"),
    "hf_limit_label": _map("hf_limit_label", "Лимит:", "Limit:"),
    "hf_models_label": _map("hf_models_label", "Модели:", "Models:"),
    "hf_files_label": _map("hf_files_label", "GGUF-файлы:", "GGUF files:"),
    "btn_download": _map("btn_download", "Скачать", "Download"),
    "models_no_dir": _map("models_no_dir", "Выберите папку моделей.", "Select a models folder."),
    "models_empty": _map("models_empty", "В папке нет .gguf файлов.", "No .gguf files in the folder."),
    "models_found": _map("models_found", "Найдено: {n}", "Found: {n}"),
    "msg_model_set": _map("msg_model_set", "Модель установлена:\n{path}", "Model set:\n{path}"),
    "msg_no_file_selected": _map("msg_no_file_selected", "Выберите файл.", "Select a file."),
    "hf_enter_query": _map("hf_enter_query", "Введите запрос для поиска.", "Enter a search query."),
    "hf_searching": _map("hf_searching", "Поиск...", "Searching..."),
    "hf_no_results": _map("hf_no_results", "Ничего не найдено.", "No results."),
    "hf_found": _map("hf_found", "Найдено моделей: {n}", "Models found: {n}"),
    "hf_error": _map("hf_error", "Ошибка HuggingFace: {error}", "HuggingFace error: {error}"),
    "hf_loading_files": _map("hf_loading_files", "Загрузка файлов...", "Loading files..."),
    "hf_no_gguf": _map("hf_no_gguf", "GGUF-файлы не найдены.", "No GGUF files found."),
    "hf_files_ready": _map("hf_files_ready", "Файлов: {n}", "Files: {n}"),
    "dl_exists": _map(
        "dl_exists",
        "Файл уже существует. Перезаписать?\n{path}",
        "File already exists. Overwrite?\n{path}",
    ),
    "dl_done": _map("dl_done", "Скачано:\n{path}", "Downloaded:\n{path}"),
    "dl_cancelled": _map("dl_cancelled", "Скачивание отменено.", "Download cancelled."),
    "dl_error": _map("dl_error", "Ошибка скачивания: {error}", "Download error: {error}"),
    "dl_use_after": _map(
        "dl_use_after",
        "Использовать скачанную модель как текущую?",
        "Use the downloaded model as current?",
    ),
    "dl_choose_dir": _map("dl_choose_dir", "Выберите папку для скачивания.", "Select a download folder."),
    "menu_help": _map("menu_help", "Справка", "Help"),

    "menu_import": _map("menu_import", "Импорт", "Import"),
    "menu_export": _map("menu_export", "Экспорт", "Export"),
    "menu_install_llama": _map("menu_install_llama", "Установить llama.cpp", "Install llama.cpp"),
    "menu_install_pi": _map("menu_install_pi", "Установить pi-агента", "Install pi agent"),
    "msg_pi_install_confirm": _map(
        "msg_pi_install_confirm",
        "Загрузить и запустить установщик pi-агента?\n\nБудет выполнена команда:\n{command}\n\nУстановщик откроется в отдельном окне PowerShell.",
        "Download and run the pi agent installer?\n\nThe following command will be executed:\n{command}\n\nThe installer will open in a separate PowerShell window.",
    ),
    "msg_pi_install_already_running": _map(
        "msg_pi_install_already_running",
        "Установщик pi-агента уже запущен.",
        "The pi agent installer is already running.",
    ),
    "msg_pi_unsupported": _map(
        "msg_pi_unsupported",
        "Установка pi-агента этой командой поддерживается только на Windows. Установите pi вручную: {command}",
        "Installing the pi agent with this command is only supported on Windows. Install pi manually: {command}",
    ),
    "log_pi_install": _map(
        "log_pi_install",
        "Запуск установщика pi-агента в отдельном окне PowerShell: {command}",
        "Starting pi agent installer in a separate PowerShell window: {command}",
    ),
    "menu_exit": _map("menu_exit", "Выход", "Exit"),
    "menu_help_help": _map("menu_help_help", "Справка", "Help"),
    "menu_about": _map("menu_about", "О программе", "About"),
    "menu_check_updates": _map("menu_check_updates", "Проверить обновления", "Check for updates"),
    "title_updates": _map("title_updates", "Проверка обновлений", "Update check"),
    "update_checking": _map("update_checking", "Проверка обновлений...", "Checking for updates..."),
    "updates_up_to_date": _map(
        "updates_up_to_date",
        "У вас последние версии: приложение {app}, llama.cpp {llama}.",
        "You have the latest versions: app {app}, llama.cpp {llama}.",
    ),
    "update_check_failed": _map(
        "update_check_failed",
        "Не удалось проверить обновления: {error}",
        "Failed to check for updates: {error}",
    ),
    "update_app_available": _map(
        "update_app_available",
        "Доступна новая версия приложения: {latest} (у вас {current})",
        "New app version available: {latest} (you have {current})",
    ),
    "update_llama_available": _map(
        "update_llama_available",
        "Доступна новая сборка llama.cpp: {latest} (установлена {current})",
        "New llama.cpp build available: {latest} (installed {current})",
    ),
    "update_llama_not_installed": _map(
        "update_llama_not_installed",
        "llama.cpp ещё не установлен. Последняя сборка: {latest}.",
        "llama.cpp is not installed yet. Latest build: {latest}.",
    ),
    "update_llama_unknown": _map(
        "update_llama_unknown",
        "Не удалось определить версию llama.cpp ({exe}). Последняя сборка: {latest}.",
        "Could not determine llama.cpp version ({exe}). Latest build: {latest}.",
    ),
    "update_app_uptodate": _map(
        "update_app_uptodate",
        "Приложение актуально: {current}",
        "App is up to date: {current}",
    ),
    "update_llama_uptodate": _map(
        "update_llama_uptodate",
        "Сборка llama.cpp актуальна: {current}",
        "llama.cpp build is up to date: {current}",
    ),
    "label_server_version": _map(
        "label_server_version",
        "Установленная версия: {version}",
        "Installed version: {version}",
    ),
    "server_version_checking": _map(
        "server_version_checking",
        "Установленная версия: определение...",
        "Installed version: detecting...",
    ),
    "server_version_unknown": _map(
        "server_version_unknown",
        "Установленная версия: неизвестна",
        "Installed version: unknown",
    ),
    "server_version_not_found": _map(
        "server_version_not_found",
        "Установленная версия: файл не найден",
        "Installed version: file not found",
    ),
    "badge_prefix": _map("badge_prefix", "Актуальная версия: ", "Latest version: "),
    "badge_app": _map("badge_app", "app {tag} ↓", "app {tag} ↓"),
    "badge_llama": _map("badge_llama", "llama.cpp {tag} ↓", "llama.cpp {tag} ↓"),
    "btn_open_releases": _map("btn_open_releases", "Открыть релизы", "Open releases"),
    "menu_sound_loaded": _map("menu_sound_loaded", "Звук загрузки", "Loaded sound"),
    "menu_sound_stopped": _map("menu_sound_stopped", "Звук отключения", "Stopped sound"),

    # --- Настройки путей ---
    "frame_paths": _map("frame_paths", " Настройки путей ", " Path settings "),
    "label_server": _map("label_server", "Сервер:", "Server:"),
    "label_model": _map("label_model", "Модель:", "Model:"),
    "btn_browse": _map("btn_browse", "Обзор...", "Browse..."),
    "btn_download_llama": _map("btn_download_llama", "Скачать llama.cpp", "Download llama.cpp"),
    "btn_download_llama_progress": _map("btn_download_llama_progress", "Список...", "Listing..."),
    "btn_download_llama_installing": _map("btn_download_llama_installing", "Установка...", "Installing..."),
    "btn_devices": _map("btn_devices", "Устройства", "Devices"),
    "btn_devices_loading": _map("btn_devices_loading", "Загрузка...", "Loading..."),
    "label_window_size": _map("label_window_size", "Окно (Ш×В):", "Window (W×H):"),
    "label_commands": _map("label_commands", "Команды:", "Commands:"),

    # --- Оценка памяти модели ---
    "memory_choose_model": _map("memory_choose_model", "Оценка памяти: выберите файл GGUF", "Memory estimate: select a GGUF file"),
    "memory_invalid_model": _map("memory_invalid_model", "Оценка памяти: выберите существующий файл GGUF", "Memory estimate: select an existing GGUF file"),
    "memory_analyzing": _map("memory_analyzing", "Оценка памяти: анализ модели…", "Memory estimate: analyzing model…"),
    "memory_estimate_error": _map("memory_estimate_error", "Не удалось оценить память: {error}", "Could not estimate memory: {error}"),
    "memory_gpu_line": _map("memory_gpu_line", "{name}: VRAM нужно около {required}, доступно {available} / {total}", "{name}: VRAM needs about {required}, {available} / {total} available"),
    "memory_vram_short": _map("memory_vram_short", "VRAM: нужно около {required}, доступно {available}", "VRAM: about {required} required, {available} available"),
    "memory_gpu_unknown": _map("memory_gpu_unknown", "GPU: требуется около {required} VRAM; доступную память определить не удалось", "GPU: about {required} VRAM required; available memory could not be detected"),
    "memory_ram_line": _map("memory_ram_line", "RAM: нужно около {required}, доступно {available}", "RAM: about {required} required, {available} available"),
    "memory_warning_vram": _map("memory_warning_vram", "видеопамяти может не хватить", "available VRAM may be insufficient"),
    "memory_warning_ram": _map("memory_warning_ram", "оперативной памяти может не хватить", "available RAM may be insufficient"),
    "memory_approximate": _map("memory_approximate", "Оценка приблизительная; веса и KV-кэш учтены", "Estimate is approximate; model weights and KV cache are included"),
    "memory_overrun_title": _map("memory_overrun_title", "Расчёт показывает возможную нехватку памяти:", "The estimate indicates a possible memory shortage:"),
    "memory_confirm_start": _map("memory_confirm_start", "Оценка приблизительная. Запустить сервер всё равно?", "This estimate is approximate. Start the server anyway?"),
    "memory_estimate_failed": _map("memory_estimate_failed", "Не удалось оценить память модели:\n{error}\n\nЗапустить сервер всё равно?", "Could not estimate model memory:\n{error}\n\nStart the server anyway?"),
    "memory_unit_gib": _map("memory_unit_gib", "ГиБ", "GiB"),
    "memory_unknown_value": _map("memory_unknown_value", "н/д", "N/A"),

    # --- Тулбар ---
    "btn_save": _map("btn_save", "Сохранить", "Save"),
    "btn_import": _map("btn_import", "Импорт", "Import"),
    "btn_export": _map("btn_export", "Экспорт", "Export"),
    "btn_reset": _map("btn_reset", "Сброс", "Reset"),
    "btn_start": _map("btn_start", "Запустить", "Start"),
    "btn_stop": _map("btn_stop", "Остановить", "Stop"),
    "btn_restart": _map("btn_restart", "Перезапустить", "Restart"),

    # --- Star Rating (звёздная оценка) ---
    "rating_title": _map("rating_title", "Оценить ответ", "Rate Response"),
    "rating_star1": _map("rating_star1", "☆ 1 звезда — плохой", "☆ 1 star - poor"),
    "rating_star2": _map("rating_star2", "☆☆ 2 звезды — удовлетворительно", "☆☆ 2 stars - fair"),
    "rating_star3": _map("rating_star3", "★★★ 3 звезды — хорошо", "★★★ 3 stars - good"),
    "rating_star4": _map("rating_star4", "★★★★ 4 звезды — очень хорошо", "★★★★ 4 stars - very good"),
    "rating_star5": _map("rating_star5", "★★★★★ 5 звезд — отлично", "★★★★★ 5 stars - excellent"),
    "rating_save": _map("rating_save", "Сохранить оценку", "Save Rating"),

    # --- Star rating labels (popup) ---
    "star_label_1": _map("star_label_1", "☆ 1 звезда — плохой", "☆ 1 star - poor"),
    "star_label_2": _map("star_label_2", "☆☆ 2 звезды — удовлетворительно", "☆☆ 2 stars - fair"),
    "star_label_3": _map("star_label_3", "★★★ 3 звезды — хорошо", "★★★ 3 stars - good"),
    "star_label_4": _map("star_label_4", "★★★★ 4 звезды — очень хорошо", "★★★★ 4 stars - very good"),
    "star_label_5": _map("star_label_5", "★★★★★ 5 звезд — отлично", "★★★★★ 5 stars - excellent"),
    "chk_open_browser": _map("chk_open_browser", "Открыть браузер при загрузке", "Open browser on load"),
    "btn_lang_ru": _map("btn_lang_ru", "RU", "RU"),
    "btn_lang_en": _map("btn_lang_en", "EN", "EN"),

    # --- Статусы ---
    "status_stopped": _map("status_stopped", "Статус: Остановлен", "Status: Stopped"),
    "status_loading": _map("status_loading", "Статус: Загружается", "Status: Loading"),
    "status_running": _map("status_running", "Статус: Работает", "Status: Running"),
    "status_load_error": _map("status_load_error", "Статус: Ошибка загрузки", "Status: Load error"),
    "label_status_prefix": _map("label_status_prefix", "Статус:", "Status:"),

    # --- Параметры запуска ---
    "frame_params": _map("frame_params", " Параметры запуска ", " Launch parameters "),
    "label_categories": _map("label_categories", "Категории", "Categories"),
    "chk_enable": _map("chk_enable", "Включить", "Enable"),
    "param_box_agent_tools": _map("param_box_agent_tools", "Агент и инструменты", "Agent & tools"),

    # --- Логи ---
    "label_server_logs": _map("label_server_logs", "Логи сервера", "Server logs"),
    "btn_copy": _map("btn_copy", "Копировать", "Copy"),
    "ctx_cut": _map("ctx_cut", "Вырезать", "Cut"),
    "ctx_paste": _map("ctx_paste", "Вставить", "Paste"),
    "ctx_select_all": _map("ctx_select_all", "Выделить всё", "Select all"),
    "btn_clear": _map("btn_clear", "Очистить", "Clear"),
    "btn_save_log": _map("btn_save_log", "Сохранить", "Save"),

    # --- Диалоги: общие ---
    "msg_success": _map("msg_success", "Успех", "Success"),
    "msg_attention": _map("msg_attention", "Внимание", "Attention"),
    "msg_error": _map("msg_error", "Ошибка", "Error"),
    "msg_confirm": _map("msg_confirm", "Подтверждение", "Confirmation"),
    "msg_choice_required": _map("msg_choice_required", "Выбор обязателен", "Selection required"),
    "msg_recommended_suffix": _map("msg_recommended_suffix", " — Рекомендуется", " — Recommended"),
    "msg_exit": _map("msg_exit", "Выход", "Exit"),
    "btn_ok": _map("btn_ok", "OK", "OK"),
    "btn_minimize": _map("btn_minimize", "Свернуть", "Minimize"),
    "btn_close": _map("btn_close", "Закрыть", "Close"),
    "btn_cancel": _map("btn_cancel", "Отмена", "Cancel"),
    "btn_install_confirm": _map("btn_install_confirm", "Установить", "Install"),

    # --- Установка llama.cpp ---
    "msg_install_already_running": _map(
        "msg_install_already_running",
        "Установка llama.cpp уже выполняется.",
        "llama.cpp installation is already running.",
    ),
    "msg_install_while_running": _map(
        "msg_install_while_running",
        "Нельзя устанавливать llama.cpp во время работы сервера.",
        "Cannot install llama.cpp while the server is running.",
    ),
    "log_fetch_assets": _map(
        "log_fetch_assets",
        "--- Загрузка списка сборок llama.cpp с GitHub ---\n",
        "--- Fetching llama.cpp build list from GitHub ---\n",
    ),
    "msg_release_info": _map("msg_release_info", "Релиз", "Release"),
    "msg_builds_count": _map("msg_builds_count", "сборок", "builds"),
    "title_select_build": _map("title_select_build", "Выбор сборки llama.cpp", "Select llama.cpp build"),
    "msg_select_build": _map(
        "msg_select_build",
        "Выберите {platform}-сборку llama.cpp — релиз {tag}",
        "Select {platform} llama.cpp build — release {tag}",
    ),
    "msg_select_build_hint": _map(
        "msg_select_build_hint",
        "Список загружен с GitHub Releases. Vulkan x64 отмечен как рекомендуемый, если доступен.",
        "List loaded from GitHub Releases. Vulkan x64 is marked as recommended when available.",
    ),
    "msg_select_one_build": _map(
        "msg_select_one_build",
        "Выберите один вариант сборки.",
        "Select one build variant.",
    ),
    "title_select_install_dir": _map(
        "title_select_install_dir",
        "Выберите папку для установки llama.cpp",
        "Select folder for llama.cpp installation",
    ),
    "msg_install_path_is_file": _map(
        "msg_install_path_is_file",
        "Указан путь к файлу. Выберите папку для установки.",
        "A file path was specified. Select a folder for installation.",
    ),
    "msg_install_dir_not_empty": _map(
        "msg_install_dir_not_empty",
        "Папка установки не пуста. Существующие файлы могут быть перезаписаны. Продолжить?",
        "The installation folder is not empty. Existing files may be overwritten. Continue?",
    ),
    "log_install_header": _map("log_install_header", "--- Установка llama.cpp ---", "--- Installing llama.cpp ---"),
    "log_source": _map("log_source", "Источник:", "Source:"),
    "log_release": _map("log_release", "Релиз:", "Release:"),
    "log_variant": _map("log_variant", "Вариант:", "Variant:"),
    "log_folder": _map("log_folder", "Папка:", "Folder:"),
    "msg_install_complete": _map("msg_install_complete", "Установка завершена", "Installation complete"),
    "msg_install_complete_body": _map(
        "msg_install_complete_body",
        "llama.cpp установлен в:\n{dir}\n\nСборка: {label}\n{exe_name}:\n{exe_path}",
        "llama.cpp installed to:\n{dir}\n\nBuild: {label}\n{exe_name}:\n{exe_path}",
    ),
    "msg_install_error": _map("msg_install_error", "Ошибка установки llama.cpp", "llama.cpp installation error"),
    "msg_install_error_log": _map(
        "msg_install_error_log",
        "Ошибка установки llama.cpp: {error}\n\n",
        "llama.cpp installation error: {error}\n\n",
    ),
    "err_server_not_found": _map(
        "err_server_not_found",
        "Не найден {exe} после распаковки архива.",
        "{exe} not found after extracting the archive.",
    ),

    # --- Первый запуск ---
    "title_first_run": _map("title_first_run", "Первый запуск", "First launch"),
    "msg_llama_not_installed": _map(
        "msg_llama_not_installed",
        "llama.cpp не обнаружен на этом компьютере.\n\n"
        "Установите его штатными средствами программы: меню «Файл → Установить llama.cpp» "
        "или кнопка «Скачать llama.cpp» в блоке «Настройки путей».",
        "llama.cpp was not found on this computer.\n\n"
        "Install it using the program's built-in tools: File → Install llama.cpp "
        "or the \"Download llama.cpp\" button in the \"Path settings\" section.",
    ),
    "title_no_model": _map("title_no_model", "Модель не выбрана", "No model selected"),
    "msg_no_model_selected": _map(
        "msg_no_model_selected",
        "Модель для работы ещё не определена.\n\n"
        "Укажите путь к файлу модели (.gguf) в поле «Модель» или скачайте её через меню «Файл → Модели…».",
        "The model for work has not been selected yet.\n\n"
        "Set the path to a model file (.gguf) in the \"Model\" field or download one via File → Models….",
    ),

    # --- Скачивание/распаковка ---
    "log_downloading": _map("log_downloading", "Скачивание:", "Downloading:"),
    "log_download_complete": _map("log_download_complete", "Скачивание завершено:", "Download complete:"),
    "log_extracting": _map("log_extracting", "Распаковка:", "Extracting:"),
    "err_unsafe_archive_path": _map(
        "err_unsafe_archive_path",
        "Небезопасный путь в архиве: {name}",
        "Unsafe path in archive: {name}",
    ),
    "log_dll_copied": _map(
        "log_dll_copied",
        "DLL-файлы скопированы рядом с llama-server.exe: {count}\n",
        "DLL files copied next to llama-server.exe: {count}\n",
    ),
    "log_exe_found": _map(
        "log_exe_found",
        "Установка завершена. Найден исполняемый файл: {path}\n\n",
        "Installation complete. Executable found: {path}\n\n",
    ),

    # --- Устройства ---
    "err_invalid_exe": _map(
        "err_invalid_exe",
        "Укажите корректный путь к {exe}",
        "Specify a valid path to {exe}",
    ),
    "title_devices_ok": _map("title_devices_ok", "Устройства системы (--list-devices)", "System devices (--list-devices)"),
    "title_devices_error": _map(
        "title_devices_error",
        "Устройства (--list-devices, код {code})",
        "Devices (--list-devices, code {code})",
    ),
    "msg_empty_output": _map(
        "msg_empty_output",
        "Команда завершилась с кодом {code}.\nВывод пуст.",
        "Command finished with code {code}.\nOutput is empty.",
    ),
    "err_list_devices_timeout": _map(
        "err_list_devices_timeout",
        "Превышено время ожидания команды --list-devices",
        "Timed out waiting for --list-devices",
    ),

    # --- Модель/пути ---
    "title_select_exe_win": _map("title_select_exe_win", "Выберите llama-server.exe", "Select llama-server.exe"),
    "title_select_exe_unix": _map("title_select_exe_unix", "Выберите llama-server", "Select llama-server"),
    "ft_executables_win": _map("ft_executables_win", "Исполняемые файлы", "Executable files"),
    "ft_executables_unix": _map("ft_executables_unix", "Исполняемые файлы", "Executable files"),
    "ft_all_files": _map("ft_all_files", "Все файлы", "All files"),
    "title_select_model": _map("title_select_model", "Выберите файл модели GGUF", "Select GGUF model file"),
    "ft_gguf": _map("ft_gguf", "Модели GGUF", "GGUF models"),

    # --- Сохранение/импорт/экспорт/сброс ---
    "msg_settings_saved": _map(
        "msg_settings_saved",
        "Настройки сохранены в {file}",
        "Settings saved to {file}",
    ),
    "msg_save_error": _map("msg_save_error", "Ошибка сохранения", "Save error"),
    "title_import": _map("title_import", "Импорт настроек", "Import settings"),
    "ft_json": _map("ft_json", "JSON файлы", "JSON files"),
    "msg_import_done": _map(
        "msg_import_done",
        "Настройки импортированы и сохранены в локальный конфиг.",
        "Settings imported and saved to local config.",
    ),
    "title_export": _map("title_export", "Экспорт настроек", "Export settings"),
    "msg_export_done": _map(
        "msg_export_done",
        "Настройки экспортированы в:\n{path}",
        "Settings exported to:\n{path}",
    ),
    "msg_export_error": _map("msg_export_error", "Ошибка экспорта", "Export error"),
    "msg_reset_while_running": _map(
        "msg_reset_while_running",
        "Нельзя сбрасывать настройки во время работы сервера.",
        "Cannot reset settings while the server is running.",
    ),
    "msg_reset_done": _map(
        "msg_reset_done",
        "Настройки возвращены к значениям по умолчанию.",
        "Settings restored to default values.",
    ),

    # --- Логи: операции ---
    "msg_logs_copied": _map(
        "msg_logs_copied",
        "Данные из логов скопированы в буфер обмена.",
        "Log data copied to clipboard.",
    ),
    "msg_nothing_to_copy": _map("msg_nothing_to_copy", "Нет данных для копирования.", "Nothing to copy."),
    "msg_no_logs_to_save": _map("msg_no_logs_to_save", "Нет логов для сохранения.", "No logs to save."),
    "title_save_logs": _map("title_save_logs", "Сохранить логи", "Save logs"),
    "ft_log": _map("ft_log", "Log файлы", "Log files"),
    "ft_text": _map("ft_text", "Текстовые файлы", "Text files"),
    "msg_logs_saved": _map("msg_logs_saved", "Логи сохранены в:\n{path}", "Logs saved to:\n{path}"),

    # --- Запуск/остановка ---
    "log_start_server": _map("log_start_server", "--- Запуск сервера ---", "--- Starting server ---"),
    "log_command": _map("log_command", "Команда:", "Command:"),
    "err_invalid_model": _map(
        "err_invalid_model",
        "Укажите корректный путь к файлу модели (.gguf)",
        "Specify a valid path to the model file (.gguf)",
    ),
    "err_invalid_window_size": _map(
        "err_invalid_window_size",
        "Ширина и высота окна должны быть целыми числами.",
        "Window width and height must be integers.",
    ),
    "err_start": _map("err_start", "Ошибка запуска", "Start error"),
    "log_force_stopped": _map("log_force_stopped", "--- Сервер принудительно остановлен ---", "--- Server forcefully stopped ---"),
    "log_restarting": _map("log_restarting", "--- Перезапуск сервера ---", "--- Restarting server ---"),
    "log_opening_browser": _map("log_opening_browser", "Открытие браузера:", "Opening browser:"),
    "log_browser_open_failed": _map(
        "log_browser_open_failed",
        "Не удалось открыть браузер автоматически: {error}\n",
        "Failed to open browser automatically: {error}\n",
    ),

    # --- Выход ---
    "msg_exit_confirm": _map(
        "msg_exit_confirm",
        "Сервер еще работает. Завершить процесс и выйти?",
        "The server is still running. Terminate the process and exit?",
    ),

    # --- Справка / О программе ---
    "title_help": _map("title_help", "Справка", "Help"),
    "title_about": _map("title_about", "О программе", "About"),

    # --- releases.py сообщения ---
    "err_latest_no_tag": _map(
        "err_latest_no_tag",
        "GitHub API не вернул tag_name для latest release",
        "GitHub API did not return tag_name for latest release",
    ),
    "err_empty_tag": _map("err_empty_tag", "Пустой release tag", "Empty release tag"),
    "rels_no_win_builds": _map(
        "rels_no_win_builds",
        "В релизе {tag} не найдены Windows-сборки; показан запасной список.",
        "No Windows builds found in release {tag}; a fallback list is shown.",
    ),
    "rels_no_linux_builds": _map(
        "rels_no_linux_builds",
        "В релизе {tag} не найдены Linux-сборки; показан запасной список.",
        "No Linux builds found in release {tag}; a fallback list is shown.",
    ),
    "rels_fetch_win_failed": _map(
        "rels_fetch_win_failed",
        "Не удалось загрузить список с GitHub ({error}). Используется запасной список.",
        "Failed to load the list from GitHub ({error}). A fallback list is used.",
    ),
    "rels_fetch_linux_failed": _map(
        "rels_fetch_linux_failed",
        "Не удалось загрузить список Linux-сборок с GitHub ({error}). Используется запасной список.",
        "Failed to load the Linux build list from GitHub ({error}). A fallback list is used.",
    ),

    # --- Чат (правая панель) ---
    "chat_title": _map("chat_title", " Чат ", " Chat "),
    "chat_new_session": _map("chat_new_session", "Новый чат", "New chat"),
    "chat_session": _map("chat_session", "Сессия:", "Session:"),
    "chat_new": _map("chat_new", "Новый", "New"),
    "chat_delete": _map("chat_delete", "Удалить", "Delete"),
    "chat_send": _map("chat_send", "Отправить", "Send"),
    "chat_stop": _map("chat_stop", "Стоп", "Stop"),
    "chat_attach": _map("chat_attach", "📎", "📎"),
    "chat_agent_mode": _map("chat_agent_mode", "Агент", "Agent"),
    "chat_mcp": _map("chat_mcp", "Инструменты MCP", "MCP tools"),
    "chat_clear": _map("chat_clear", "Очистить", "Clear"),
    "chat_input_hint": _map("chat_input_hint", "Сообщение... (Enter — отправить, Shift+Enter — новая строка)", "Message... (Enter — send, Shift+Enter — newline)"),
    "chat_needs_server": _map("chat_needs_server", "Запустите сервер, чтобы пользоваться чатом.", "Start the server to use chat."),
    "chat_thinking": _map("chat_thinking", "Печатает…", "Typing…"),
    "chat_tool_call": _map("chat_tool_call", "🔧 Вызов: {name}", "🔧 Call: {name}"),
    "chat_tool_result": _map("chat_tool_result", "↩ Результат ({name}): {preview}", "↩ Result ({name}): {preview}"),
    "chat_error": _map("chat_error", "Ошибка чата: {error}", "Chat error: {error}"),
    "chat_attach_too_big": _map("chat_attach_too_big", "Файл слишком большой (>200 КБ текста пропущен): {name}", "File too large (>200KB text skipped): {name}"),
    "chat_mcp_title": _map("chat_mcp_title", "MCP-серверы", "MCP servers"),
    "chat_mcp_hint": _map("chat_mcp_hint", "Добавьте тот же сервер, что в WebUI: локальный stdio или удалённый MCP Streamable HTTP с URL и заголовками авторизации. Настройки WebUI и чата хранятся отдельно.", "Add the same server configured in WebUI: local stdio or remote MCP Streamable HTTP with its URL and authorization headers. WebUI and app chat settings are stored separately."),
    "chat_mcp_name": _map("chat_mcp_name", "Имя", "Name"),
    "chat_mcp_transport": _map("chat_mcp_transport", "Транспорт", "Transport"),
    "chat_mcp_address": _map("chat_mcp_address", "Команда / URL", "Command / URL"),
    "chat_mcp_command": _map("chat_mcp_command", "Команда", "Command"),
    "chat_mcp_args": _map("chat_mcp_args", "Аргументы", "Args"),
    "chat_mcp_headers": _map("chat_mcp_headers", "HTTP-заголовки (JSON)", "HTTP headers (JSON)"),
    "chat_mcp_stdio": _map("chat_mcp_stdio", "Локальный stdio", "Local stdio"),
    "chat_mcp_http": _map("chat_mcp_http", "Streamable HTTP", "Streamable HTTP"),
    "chat_mcp_add": _map("chat_mcp_add", "Добавить", "Add"),
    "chat_mcp_remove": _map("chat_mcp_remove", "Удалить", "Remove"),
    "chat_mcp_connect": _map("chat_mcp_connect", "Подключить", "Connect"),
    "chat_mcp_connect_all": _map("chat_mcp_connect_all", "Подключить все", "Connect all"),
    "chat_mcp_disconnect": _map("chat_mcp_disconnect", "Отключить", "Disconnect"),
    "chat_mcp_status_on": _map("chat_mcp_status_on", "● подключён", "● connected"),
    "chat_mcp_status_off": _map("chat_mcp_status_off", "○ отключён", "○ disconnected"),
    "chat_mcp_tools": _map("chat_mcp_tools", "Инструменты: {count}", "Tools: {count}"),
    "chat_mcp_no_tools": _map("chat_mcp_no_tools", "Нет подключённых инструментов. Откройте «Инструменты MCP».", "No tools connected. Open 'MCP tools' to add a server."),
    "chat_mcp_error": _map("chat_mcp_error", "MCP ошибка: {error}", "MCP error: {error}"),
    "chat_session_deleted": _map("chat_session_deleted", "Сессия удалена.", "Session deleted."),
    "chat_agent_hint": _map("chat_agent_hint", "Включите «Агент», чтобы модель вызывала подключённые MCP-инструменты. Перед каждым вызовом чат попросит подтверждение.", "Enable Agent to let the model call connected MCP tools. The chat asks for approval before each call."),
    "chat_you": _map("chat_you", "Вы", "You"),
    "chat_assistant": _map("chat_assistant", "Ассистент", "Assistant"),
    "chat_speed": _map("chat_speed", "Скорость: {tps:.1f} ток/с", "Speed: {tps:.1f} tokens/s"),
    "chat_agent_off": _map("chat_agent_off", "Режим агента выключен", "Agent mode is off"),
    "chat_stopping": _map("chat_stopping", "Останавливаю…", "Stopping…"),
    "chat_cancelled": _map("chat_cancelled", "Ответ остановлен", "Response stopped"),
    "chat_tool_approval": _map("chat_tool_approval", "Подтверждение вызова инструмента", "Confirm tool call"),
    "chat_tool_approval_body": _map("chat_tool_approval_body", "Сервер: {server}\nИнструмент: {name}\nОписание: {description}\n\nАргументы:\n{arguments}\n\nРазрешить этот вызов?", "Server: {server}\nTool: {name}\nDescription: {description}\n\nArguments:\n{arguments}\n\nAllow this call?"),
    "chat_tool_denied": _map("chat_tool_denied", "Пользователь не разрешил вызов инструмента.", "The user denied this tool call."),
    "chat_tool_unknown": _map("chat_tool_unknown", "Модель запросила неизвестный инструмент.", "The model requested an unknown tool."),
    "chat_tool_failed": _map("chat_tool_failed", "Ошибка инструмента: {error}", "Tool error: {error}"),
    "chat_invalid_arguments": _map("chat_invalid_arguments", "Аргументы инструмента должны быть JSON-объектом.", "Tool arguments must be a JSON object."),
    "chat_delete_confirm": _map("chat_delete_confirm", "Удалить выбранный чат и его историю?", "Delete this chat and its history?"),
    "chat_text_files": _map("chat_text_files", "Текстовые файлы", "Text files"),
    "chat_file_attached": _map("chat_file_attached", "Прикреплён файл: {name}", "Attached file: {name}"),
    "chat_mcp_status": _map("chat_mcp_status", "Состояние", "Status"),
    "chat_mcp_required": _map("chat_mcp_required", "Укажите имя и команду stdio-сервера либо URL HTTP-сервера MCP.", "Enter a name and stdio command or MCP HTTP server URL."),
    "chat_mcp_duplicate": _map("chat_mcp_duplicate", "Сервер с таким именем уже существует.", "A server with this name already exists."),
    "chat_mcp_connecting": _map("chat_mcp_connecting", "Подключение…", "Connecting…"),
}


# Названия категорий параметров (id группы -> {lang: title})
GROUP_TITLES = {
    "cli_main":        {"ru": "CLI: Основные",                  "en": "CLI: Main"},
    "cli_gen":         {"ru": "CLI: Генерация",                 "en": "CLI: Generation"},
    "bench_main":      {"ru": "Bench: Тест",                    "en": "Bench: Test"},
    "bench_compute":   {"ru": "Bench: Вычисления",              "en": "Bench: Compute"},
    "main":            {"ru": "Основные",                       "en": "Main"},
    "context":         {"ru": "Контекст",                       "en": "Context"},
    "gpu":             {"ru": "GPU и вычисления",                 "en": "GPU & compute"},
    "memory":          {"ru": "Память",                          "en": "Memory"},
    "cpu":             {"ru": "Производительность CPU",          "en": "CPU performance"},
    "batch":           {"ru": "Batch",                           "en": "Batch"},
    "generation":      {"ru": "Генерация текста",                 "en": "Text generation"},
    "draft":           {"ru": "Draft Model (Speculative Decoding)", "en": "Draft Model (Speculative Decoding)"},
    "moe":             {"ru": "MoE (Mixture of Experts)",         "en": "MoE (Mixture of Experts)"},
    "embeddings":      {"ru": "Embeddings и Reranking",           "en": "Embeddings & Reranking"},
    "server":          {"ru": "Сервер",                          "en": "Server"},
    "security":        {"ru": "Безопасность",                     "en": "Security"},
    "diagnostics":     {"ru": "Логирование и диагностика",        "en": "Logging & diagnostics"},
    "backend_cuda":    {"ru": "Backend: CUDA (NVIDIA)",           "en": "Backend: CUDA (NVIDIA)"},
    "backend_vulkan":  {"ru": "Backend: Vulkan (NVIDIA/AMD/Intel)", "en": "Backend: Vulkan (NVIDIA/AMD/Intel)"},
    "backend_hip":     {"ru": "Backend: HIP (AMD ROCm)",         "en": "Backend: HIP (AMD ROCm)"},
    "backend_metal":   {"ru": "Backend: Metal (Apple)",           "en": "Backend: Metal (Apple)"},
    "backend_sycl":    {"ru": "Backend: SYCL (Intel GPU)",        "en": "Backend: SYCL (Intel GPU)"},
}


# Подсказки параметров: ключ параметра -> {lang: hint}
PARAM_HINTS = {
    "--ctx-size":        {"ru": "Размер контекста",                "en": "Context size"},
    "--alias":           {"ru": "Алиас модели (для идентификации в API)", "en": "Model alias (for API identification)"},
    "--n-gpu-layers":    {"ru": "Слои на GPU (-ngl)",              "en": "GPU layers (-ngl)"},
    "-fa":               {"ru": "Flash Attention (--flash-attn)",  "en": "Flash Attention (--flash-attn)"},
    "--threads":         {"ru": "Потоки CPU (-t)",                 "en": "CPU threads (-t)"},
    "--cache-type-k":    {"ru": "Формат Key Cache",                "en": "Key Cache format"},
    "--cache-type-v":    {"ru": "Формат Value Cache",              "en": "Value Cache format"},
    "--load-mode":       {"ru": "Режим загрузки модели в память",  "en": "Model load mode"},
    "--allow-unauthenticated-tools": {"ru": "Разрешить вызов инструментов без аутентификации (только для доверенной сети)", "en": "Allow tool calls without authentication (trusted networks only)"},
    "--agent":           {"ru": "Режим агента WebUI (встроенные инструменты; не включать в недоверенных сетях)", "en": "WebUI agent mode (built-in tools; unsafe on untrusted networks)"},
    "--host":            {"ru": "IP-адрес сервера",                "en": "Server IP address"},
    "--port":            {"ru": "TCP-порт",                        "en": "TCP port"},
    "--keep":            {"ru": "Сохраняемые токены при переполнении", "en": "Tokens kept on overflow"},
    "--parallel":        {"ru": "Одновременные контексты",         "en": "Concurrent contexts"},
    "--slots":           {"ru": "Режим слотов",                    "en": "Slot mode"},
    "--slot-save-path":  {"ru": "Каталог сохранения слотов",        "en": "Slot save directory"},
    "--split-mode":      {"ru": "Распределение между GPU (-sm)",   "en": "Distribution between GPUs (-sm)"},
    "--main-gpu":        {"ru": "Главная видеокарта",              "en": "Main GPU"},
    "--tensor-split":    {"ru": "Доля тензоров на каждый GPU",      "en": "Tensor share per GPU"},
    "--device":          {"ru": "Устройство (CUDA0, Vulkan0…)",     "en": "Device (CUDA0, Vulkan0...)"},
    "--defrag-thold":    {"ru": "Порог дефрагментации KV Cache",   "en": "KV Cache defrag threshold"},
    "--no-kv-offload":   {"ru": "Не переносить KV Cache на GPU",   "en": "Do not offload KV Cache to GPU"},
    "--threads-batch":   {"ru": "Потоки обработки prompt (-tb)",  "en": "Prompt processing threads (-tb)"},
    "--cpu-mask":        {"ru": "Маска процессорных ядер",         "en": "CPU core mask"},
    "--cpu-range":       {"ru": "Диапазон ядер CPU",              "en": "CPU core range"},
    "--poll":            {"ru": "Активное ожидание CPU",          "en": "CPU busy polling"},
    "--prio":            {"ru": "Приоритет процесса",              "en": "Process priority"},
    "--batch-size":      {"ru": "Размер batch (-b)",               "en": "Batch size (-b)"},
    "--ubatch-size":     {"ru": "Размер micro batch (-ub)",        "en": "Micro batch size (-ub)"},
    "--temp":            {"ru": "Температура",                     "en": "Temperature"},
    "--top-k":           {"ru": "Top-K sampling",                 "en": "Top-K sampling"},
    "--top-p":           {"ru": "Top-P sampling",                 "en": "Top-P sampling"},
    "--min-p":           {"ru": "Min-P sampling",                 "en": "Min-P sampling"},
    "--typical-p":       {"ru": "Typical sampling",               "en": "Typical sampling"},
    "--repeat-last-n":   {"ru": "Окно повторов",                   "en": "Repeat window"},
    "--repeat-penalty":  {"ru": "Штраф за повторение",            "en": "Repetition penalty"},
    "--presence-penalty": {"ru": "Штраф за присутствие",          "en": "Presence penalty"},
    "--frequency-penalty": {"ru": "Штраф за частоту",             "en": "Frequency penalty"},
    "--mirostat":        {"ru": "Алгоритм Mirostat",               "en": "Mirostat algorithm"},
    "--mirostat-lr":     {"ru": "Скорость обучения Mirostat",     "en": "Mirostat learning rate"},
    "--mirostat-ent":    {"ru": "Целевая энтропия Mirostat",       "en": "Mirostat target entropy"},
    "--seed":            {"ru": "Seed генератора",                 "en": "Generator seed"},
    "--spec-type":       {"ru": "Метод speculative decoding",      "en": "Speculative decoding method"},
    "--spec-draft-model": {"ru": "Путь к отдельной draft-модели",  "en": "Path to separate draft model"},
    "--spec-draft-n-max": {"ru": "Максимум draft-токенов за шаг", "en": "Maximum draft tokens per step"},
    "--spec-draft-n-min": {"ru": "Минимум draft-токенов за шаг",  "en": "Minimum draft tokens per step"},
    "--spec-draft-n-ubatch": {"ru": "Batch draft-контекста",       "en": "Draft context batch size"},
    "--spec-draft-ngl":  {"ru": "GPU-слои для draft-модели",       "en": "GPU layers for draft model"},
    "--n-cpu-moe":       {"ru": "Эксперты на CPU",                "en": "Experts on CPU"},
    "--cpu-moe":         {"ru": "Включить CPU-эксперты",          "en": "Enable CPU experts"},
    "--embedding":       {"ru": "Режим эмбеддингов",               "en": "Embeddings mode"},
    "--reranking":       {"ru": "Режим reranker",                 "en": "Reranker mode"},
    "--timeout":         {"ru": "Тайм-аут соединения",            "en": "Connection timeout"},
    "--path":            {"ru": "Базовый URL-путь",                 "en": "Base URL path"},
    "--no-webui":        {"ru": "Отключить встроенный WebUI",      "en": "Disable built-in WebUI"},
    "--ssl-cert-file":   {"ru": "Файл SSL-сертификата",           "en": "SSL certificate file"},
    "--ssl-key-file":    {"ru": "Файл SSL-ключа",                 "en": "SSL key file"},
    "--api-key":         {"ru": "API-ключ авторизации",            "en": "Authorization API key"},
    "--verbose":         {"ru": "Подробные логи (-v)",             "en": "Verbose logs (-v)"},
    "--log-file":        {"ru": "Запись журнала в файл",           "en": "Write log to file"},
    "--log-format":      {"ru": "Формат журналов (text, json…)",  "en": "Log format (text, json...)"},
    "--metrics":         {"ru": "Публикация метрик",               "en": "Publish metrics"},
    "--no-perf":         {"ru": "Отключить статистику производительности", "en": "Disable performance stats"},
    "--device-cuda":     {"ru": "Устройство CUDA (напр. CUDA0)",   "en": "CUDA device (e.g. CUDA0)"},
    "--device-vulkan":   {"ru": "Устройство Vulkan (напр. Vulkan0)", "en": "Vulkan device (e.g. Vulkan0)"},
    "--device-hip":      {"ru": "Устройство HIP (напр. HIP0)",     "en": "HIP device (e.g. HIP0)"},
    "--device-metal":   {"ru": "Устройство Metal",                 "en": "Metal device"},
    "--device-sycl":     {"ru": "Устройство SYCL",                 "en": "SYCL device"},
    "--prompt":          {"ru": "Стартовый промпт (-p)",           "en": "Initial prompt (-p)"},
    "--system-prompt":   {"ru": "Системный промпт",                "en": "System prompt"},
    "--prompt-file":     {"ru": "Файл с промптом (-f)",            "en": "Prompt file (-f)"},
    "--file":            {"ru": "Файл с промптом (-f)",            "en": "Prompt file (-f)"},
    "--predict":         {"ru": "Макс. новых токенов (-n)",        "en": "Max new tokens (-n)"},
    "--interactive":     {"ru": "Интерактивный режим (-i)",        "en": "Interactive mode (-i)"},
    "--conversation":    {"ru": "Режим диалога (-cnv)",            "en": "Conversation mode (-cnv)"},
    "--reverse-prompt":  {"ru": "Строка возврата управления",      "en": "Reverse prompt"},
    "--color":           {"ru": "Цветной вывод",                   "en": "Color output"},
    "--flash-attn":      {"ru": "Flash Attention (-fa)",           "en": "Flash Attention (-fa)"},
    "--n-prompt":        {"ru": "Промпт-токены pp (-p)",           "en": "Prompt tokens pp (-p)"},
    "--n-gen":           {"ru": "Генерация токенов tg (-n)",       "en": "Generated tokens tg (-n)"},
    "-pg":               {"ru": "Комбо-тест pp,tg (напр. 512,128)", "en": "Combined pp,tg test (e.g. 512,128)"},
    "--n-depth":         {"ru": "Глубина контекста KV (-d)",       "en": "KV context depth (-d)"},
    "--repetitions":     {"ru": "Повторы каждого теста (-r)",      "en": "Repetitions per test (-r)"},
    "--output":          {"ru": "Формат вывода (-o)",              "en": "Output format (-o)"},
    "--progress":        {"ru": "Индикатор прогресса",             "en": "Progress indicator"},
    "--no-warmup":       {"ru": "Пропустить warmup-прогоны",       "en": "Skip warmup runs"},
    "-lv":               {"ru": "Детализация логов (-lv 4)",        "en": "Log verbosity (-lv 4)"},
    "--reasoning":       {"ru": "Reasoning/thinking в чате (on/off/auto, default auto)", "en": "Reasoning/thinking in chat (on/off/auto, default auto)"},
}


# Подсказки для групп (id группы -> {lang: hint}). Рекомендуемые backend-описания.
GROUP_HINTS = {
    "bench_main":     {"ru": "Что замеряем: pp — обработка промпта, tg — генерация", "en": "What to measure: pp — prompt processing, tg — generation"},
    "bench_compute":  {"ru": "Потоки, GPU-слои, батчи — как у сервера",  "en": "Threads, GPU layers, batches — like the server"},
    "main":           {"ru": "Наиболее часто используемые параметры",      "en": "Most commonly used parameters"},
    "backend_cuda":   {"ru": "Максимальная поддержка GPU. --device CUDA0, CUDA1…", "en": "Maximum GPU support. --device CUDA0, CUDA1..."},
    "backend_vulkan": {"ru": "Универсальный backend. --device Vulkan0…",   "en": "Universal backend. --device Vulkan0..."},
    "backend_hip":    {"ru": "AMD ROCm. --device HIP0…",                   "en": "AMD ROCm. --device HIP0..."},
    "backend_metal":  {"ru": "Только Apple Silicon",                      "en": "Apple Silicon only"},
    "backend_sycl":   {"ru": "Преимущественно Intel GPU",                 "en": "Primarily Intel GPU"},
}


# --- Тексты справки, отдельные большие блоки ---------------------------------

HELP_TEXT_RU = """LLM Server Controller — справка

Назначение программы:
Приложение позволяет выбрать llama-server, указать GGUF-модель, настроить параметры запуска,
запустить сервер, остановить его, перезапустить и просматривать логи.

Описание полей:
Сервер — путь к файлу llama-server.
Устройства — запускает llama-server --list-devices и показывает доступные GPU/CPU
устройства перед настройкой --device.
Модель — путь к файлу модели в формате .gguf.
Ширина окна — ширина окна приложения в пикселях.
Высота окна — высота окна приложения в пикселях.
Команды — дополнительные аргументы llama-server, которых нет в категориях.
Вписываются через пробел, как в командной строке. Аргументы со
пробелами берутся в двойные кавычки. Пример:
--jinja --special-flag "D:\\Path With Spaces\\file.txt"
Эти аргументы добавляются в конец команды запуска сервера.

Описание параметров запуска:
Слева — список категорий, справа — поля выбранной группы (3 колонки).
Переключение: клик в списке или меню «Параметры». Разделитель между параметрами
и логами можно перетаскивать для изменения высоты панелей.

Основные:
--ctx-size — размер контекста; --n-gpu-layers — слои на GPU; -fa — Flash Attention;
--threads — потоки CPU; --cache-type-k/v — формат KV Cache; --load-mode — режим загрузки модели;
--allow-unauthenticated-tools — инструменты без API-ключа (только доверенная сеть);
--agent — режим агента WebUI; --host, --port — сетевые настройки сервера.

Доступные значения параметра --load-mode:
auto (режим по умолчанию) — система автоматически выбирает наилучший способ загрузки.
Как правило, активируется режим mmap, если операционная система его поддерживает.
none — стандартное последовательное чтение файла модели в память без использования
оптимизаций ОС.
mmap — включает механизм проецирования файла в память (Memory Mapping). Модель
не загружается в RAM целиком при старте, а считывается с диска «по требованию»
в процессе генерации. Это обеспечивает мгновенный запуск программы и экономит
оперативную память.
mlock — принудительно блокирует выделенную память в физической RAM. Операционная
система гарантированно не отправит веса модели в swap (файл подкачки), что исключает
внезапные задержки и падение скорости во время ответов. Требует, чтобы объем свободной
RAM превышал размер модели.
mmap+mlock — комбинированный режим. Файл проецируется через mmap, но операционная
система сразу же полностью считывает его и жестко фиксирует в физической оперативной
памяти.
dio — активирует Direct I/O (прямой ввод-вывод в обход системного кэша), если эта
функция поддерживается операционной системой.

Другие группы: Контекст, GPU, Память, CPU, Batch, Генерация, Draft Model, MoE,
Embeddings, Сервер, Безопасность, Диагностика, а также Backend (CUDA, Vulkan, HIP, Metal, SYCL).
Поля backend-устройств (--device-cuda и т.д.) передаются как --device при запуске.

Кнопки и функции:
Сохранить настройки — сохраняет текущие пути, размеры окна и параметры в llama_config.json.
Импорт настроек — загружает настройки из внешнего JSON-файла.
Экспорт настроек — сохраняет текущие настройки в выбранный JSON-файл.
Сбросить параметры — возвращает параметры и размеры окна к значениям по умолчанию.
Запустить сервер — запускает llama-server с текущими параметрами.
Остановить — завершает работающий сервер.
Перезапустить — останавливает и снова запускает сервер с текущими настройками.
Сохранить лог — сохраняет видимые логи в файл .log или .txt.
Очистить лог — очищает окно логов.
Копировать лог — копирует выделенный фрагмент лога или весь лог, если выделения нет.

Меню Файл:
Импорт — загрузка настроек из JSON-файла.
Экспорт — сохранение текущих настроек в JSON-файл.
Выход — закрытие приложения с сохранением текущих настроек.

Замечания:
Некоторые параметры зависят от версии llama-server и вашей сборки.
Если сервер не запускается, проверьте путь к серверу, путь к модели и совместимость параметров."""

HELP_TEXT_EN = """LLM Server Controller — Help

Purpose:
The application lets you pick llama-server, specify a GGUF model, configure launch parameters,
start the server, stop it, restart it, and view logs.

Field descriptions:
Server — path to the llama-server file.
Devices — runs llama-server --list-devices and shows available GPU/CPU
devices before configuring --device.
Model — path to the model file in .gguf format.
Window width — application window width in pixels.
Window height — application window height in pixels.
Commands — extra llama-server arguments not covered by the categories.
They are entered separated by spaces, like in a command line. Arguments
with spaces are wrapped in double quotes. Example:
--jinja --special-flag "D:\\Path With Spaces\\file.txt"
These arguments are appended to the end of the server launch command.

Launch parameters:
On the left — list of categories, on the right — fields of the selected group (3 columns).
Switching: click in the list or via the "Parameters" menu. The divider between parameters
and logs can be dragged to change the panel heights.

Main:
--ctx-size — context size; --n-gpu-layers — GPU layers; -fa — Flash Attention;
--threads — CPU threads; --cache-type-k/v — KV Cache format; --load-mode — model load mode;
--allow-unauthenticated-tools — tools without an API key (trusted network only);
--agent — WebUI agent mode; --host, --port — server network settings.

Available --load-mode values:
auto (default) — the system automatically selects the best loading method.
Usually mmap mode is activated if the operating system supports it.
none — standard sequential reading of the model file into memory without
OS optimizations.
mmap — enables file memory mapping (Memory Mapping). The model is not loaded
into RAM entirely at startup; instead it is read from disk on demand during
generation. This provides instant startup and saves RAM.
mlock — forcibly locks the allocated memory in physical RAM. The OS is guaranteed
not to send the model weights to swap (page file), which eliminates sudden delays
and speed drops during responses. Requires free RAM larger than the model size.
mmap+mlock — combined mode. The file is mapped via mmap, but the OS immediately
reads it in full and locks it in physical RAM.
dio — enables Direct I/O (direct input/output bypassing the system cache)
if supported by the operating system.

Other groups: Context, GPU, Memory, CPU, Batch, Generation, Draft Model, MoE,
Embeddings, Server, Security, Diagnostics, as well as Backend (CUDA, Vulkan, HIP, Metal, SYCL).
Backend-device fields (--device-cuda, etc.) are passed as --device on launch.

Buttons and functions:
Save settings — saves current paths, window size and parameters to llama_config.json.
Import settings — loads settings from an external JSON file.
Export settings — saves current settings to a chosen JSON file.
Reset parameters — restores parameters and window size to default values.
Start server — launches llama-server with current parameters.
Stop — terminates the running server.
Restart — stops and starts the server again with current settings.
Save log — saves visible logs to a .log or .txt file.
Clear log — clears the log window.
Copy log — copies the selected log fragment or the whole log if nothing is selected.

File menu:
Import — load settings from a JSON file.
Export — save current settings to a JSON file.
Exit — close the application, saving current settings.

Notes:
Some parameters depend on the llama-server version and your build.
If the server does not start, check the server path, model path, and parameter compatibility."""

HELP_TEXT = {"ru": HELP_TEXT_RU, "en": HELP_TEXT_EN}


class I18n:
    """Хранит текущий язык и возвращает переведённые строки."""

    def __init__(self, language: str = DEFAULT_LANGUAGE):
        self.language = language if language in SUPPORTED_LANGUAGES else DEFAULT_LANGUAGE

    def set_language(self, language: str) -> None:
        if language in SUPPORTED_LANGUAGES:
            self.language = language

    def toggle(self) -> str:
        self.language = "en" if self.language == "ru" else "ru"
        return self.language

    def tr(self, key: str, **kwargs) -> str:
        entry = TRANSLATIONS.get(key)
        if entry is None:
            return key
        text = entry.get(self.language, entry.get(DEFAULT_LANGUAGE, key))
        if kwargs:
            try:
                text = text.format(**kwargs)
            except (KeyError, IndexError, ValueError):
                pass
        return text

    def group_title(self, group_id: str) -> str:
        entry = GROUP_TITLES.get(group_id)
        if not entry:
            return group_id
        return entry.get(self.language, entry.get(DEFAULT_LANGUAGE, group_id))

    def group_hint(self, group_id: str) -> str:
        entry = GROUP_HINTS.get(group_id)
        if not entry:
            return ""
        return entry.get(self.language, entry.get(DEFAULT_LANGUAGE, ""))

    def param_hint(self, param_key: str, fallback: str = "") -> str:
        entry = PARAM_HINTS.get(param_key)
        if not entry:
            return fallback
        return entry.get(self.language, entry.get(DEFAULT_LANGUAGE, fallback))

    def help_text(self) -> str:
        return HELP_TEXT.get(self.language, HELP_TEXT[DEFAULT_LANGUAGE])
