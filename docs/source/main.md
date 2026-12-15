# Сервер Волокжанина Вадима
[Репозитории](https://github.com/VolokzhaninVadim/server/tree/main/repos)
```{uml}
!include ./articles/plantuml/server.plantuml
```

# Работа с репозиторием
```bash
# For clone with submodules
git clone --recurse-submodules git@github.com:VolokzhaninVadim/server

# Add submodule
git submodule add git@<repo>

# Remove submodule
git rm -rf --cached  <submodule path>

# Update submodules
git pull --recurse-submodules

# Move submodule
git mv old/submodule new/submodule
```

# Статьи
## Сервер
1. [Зачем нужен собственный сервер в 2025?](../source/articles/server.md)
1. [Как создать загрузочную флешку?](../source/articles/loading_flash.md)
1. [Как установить Proxmox?](../source/articles/proxmox.md)
1. [Как установить Docker?](../source/articles/docker.md)
1. [Как установить драйвера Nvidia в Linux?](../source/articles/nvidia_drivers.md)
1. [Как запустить собственный git-сервер?](../source/articles/gitea.md)
1. [Как запустить свой менеджер паролей?](../source/articles/password_manager.md)
1. [Как настроить центральный менеджмент сервер для ИБП?](../source/articles/ups.md)
1. [Как запустить сервер резервных копий?](../source/articles/pbs.md)
1. [LXC вместо VM: домашний сервер на Proxmox](../source/articles/lxc.md)

## Прокси
1. [Как бесплатно получить собственный домен?](../source/articles/duckdns.md)
1. [Как запустить прокси-сервер для сервисов?](../source/articles/npm.md)
1. [Как запустить сервис для управления docker контейнерам?](../source/articles/portainer.md)
1. [Как запустить фильтр для рекламы?](../source/articles/pihole.md)

## Медиа
1. [Как запустить медиасервер?](../source/articles/mediaserver.md)
1. [Как запустить игровой сервер?](../source/articles/staem.md)
1. [Как создать систему для просмотра торрентов?](../source/articles/lampa.md)
1. [Как просматривать медиа с торрентов?](../source/articles/torrserver.md)
1. [Как запустить сервис по поиску торрентов?](../source/articles/jackett.md)
1. [Как запустить собственную электронную библиотеку?](../source/articles/calibre.md)
1. [Как запустить сервис для работы с частным медиа?](../source/articles/immich.md)
1. [Как запустить Minecraft на игровом сервере?](../source/articles/minecraft.md)

## Облако
1. [Как запустить сервис с собственным облаком?](../source/articles/nextcloud.md)
1. [Как запустить свою базу знаний?](../source/articles/syncthing.md)
1. [Как запустить вопросно-ответную систему по базе знаний?](../source/articles/rag_obsidian.md)
1. [Как запустить локально LLM?](../source/articles/llm.md)
1. [Домашнее облако: запускаем полнотекстовый поиск и онлайн-редактор документов](../source/articles/fulltextsearch_document_editor.md)

## Умный дом
1. [Как запустить сервис по управлению умным домом?](../source/articles/homeassistant.md)
1. [Как подключить координатор для управления IoT устройствами](../source/articles/zigbee.md)
1. [Как запустить device tracking для умного дома?](../source/articles/device_tracking.md)
1. [Как запустить сервис для создания автоматизаций в умном доме?](../source/articles/nodered.md)
1. [Как запустить приборную панель для сервисов?](./articles/dashboard.md)
1. [Как настроить голосовое управление умным домом?](./articles/yandex_alisa.md)
1. [Как управлять музыкой в умном доме?](../source/articles/musicassistant.md)
1. [Как настроить умную розетку: превращаем обычную технику в умную](../source/articles/smart_power_socket.md)

Создано [Sphinx](https://github.com/sphinx-doc/sphinx)