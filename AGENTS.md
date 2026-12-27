# AGENTS.md

## О репозитории

Это репозиторий документации для домашнего сервера (Homelab) Волокжанина Вадима.

**Назначение:**
- Хранение исходников документации (Sphinx + Markdown)
- Автоматическая сборка и деплой через GitHub Actions
- Хранение submodule'ов с конфигурациями сервисов

**Структура:**
```
server/
├── docs/
│   └── source/          # Исходники документации
│       ├── articles/    # Markdown-статьи по сервисам
│       ├── conf.py      # Конфигурация Sphinx
│       ├── index.rst    # Главная страница
│       └── main.md      # Основной контент
├── repos/               # Submodule'ы с конфигурациями сервисов
│   ├── cloud/           # Облачные сервисы (gitlab, docker_manager)
│   ├── game/            # Игровые серверы
│   ├── library/         # Библиотеки (private_library)
│   ├── llm/             # LLM сервисы
│   ├── media/           # Медиа-серверы (mediaserver, minecraft)
│   ├── proxy/           # Прокси (dns, npm)
│   ├── smart_home/      # Умный дом
│   └── transfer/        # Transfer сервисы (gitea, davmail)
├── .github/workflows/   # GitHub Actions
├── requirements.txt     # Python зависимости
└── README.md            # Краткое описание
```

## Документация

**Исходники:** `docs/source/`
- Формат: Markdown (`.md`) + reStructuredText (`.rst`)
- Конфигурация: `docs/source/conf.py`
- Статьи по сервисам: `docs/source/articles/*.md`

**Сборка:**
```bash
cd docs
sphinx-build -b html source _build/html
```

**Деплой:** Автоматический через GitHub Actions при push в `main`

**URL:** https://volokzhaninvadim.github.io/server/main.html

## Submodule'ы

Каждый сервис — отдельный репозиторий с docker-compose конфигурацией.

**Добавление submodule:**
```bash
git submodule add git@github.com:VolokzhaninVadim/<repo>.git repos/<category>/<name>
```

**Обновление всех submodule:**
```bash
git submodule update --remote --merge
```

**Клонирование с submodule:**
```bash
git clone --recurse-submodules git@github.com:VolokzhaninVadim/server.git
```

## GitHub Actions

**Workflow:** `.github/workflows/docs.yml`

**Триггеры:**
- Push в `main` → сборка + деплой на GitHub Pages
- Pull Request → только сборка (проверка)

**Зависимости:**
- Python 3.12
- Sphinx + extensions (myst-parser, plantuml, mermaid)
- PlantUML (системный, через apt)

**Проверка в PR:**
- Сборка документации проходит без ошибок
- Все зависимости устанавливаются
- PlantUML генерирует SVG

## Локальная разработка

**Установка зависимостей:**
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**PlantUML:**
- Локально: используется `~/.java/plantuml.jar`
- В CI: системный plantuml через apt

**Сборка документации:**
```bash
cd docs
sphinx-build -b html source _build/html -d _build/doctrees
```

**Просмотр результата:**
```bash
cd docs/_build/html
python -m http.server 8000
# Открыть http://localhost:8000
```

## Стиль документации

**Формат статей:**
- Заголовок `# Название сервиса`
- Секции: `## Цель и необходимость`, `## Установка`, `## Настройка`, `## Итог`
- Код в блоках ```bash, ```yaml, ```json
- Изображения: PlantUML схемы + скриншоты

**Ссылки:**
- Между статьями: относительные пути `./articles/<service>.md`
- Внешние: полные URL

**Язык:** Русский

## Коммиты

**Формат сообщений:**
```
<type>(<scope>): <description>

<optional body>
```

**Types:**
- `feat` — новая статья или сервис
- `fix` — исправление ошибки
- `docs` — обновление документации
- `ci` — изменения в workflow
- `chore` — рутинные задачи

**Примеры:**
```
feat(docs): add article about Home Assistant
fix(docs): correct docker-compose example in Nextcloud article
ci(docs): update workflow to use system plantuml
docs(readme): add deployment instructions
```

## Полезные команды

**Проверка сборки перед коммитом:**
```bash
cd docs && sphinx-build -b html source _build/html -d _build/doctrees 2>&1 | grep -E "ERROR|WARNING"
```

**Поиск broken links:**
```bash
cd docs/_build/html && grep -r "href=\"#\"" *.html
```

**Обновление submodule:**
```bash
git submodule update --remote --merge
git add repos/
git commit -m "chore: update submodules"
```

## Контакты

- GitHub: https://github.com/VolokzhaninVadim
- Telegram: https://t.me/VolokzhaninVadim
- VK: https://vk.com/volokzhanin_vadim