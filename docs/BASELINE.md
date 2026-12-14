# Снимок репозитория и исходные ограничения

Дата подготовки: 14.12.2026. Источник: чтение GitHub-репозитория `letenkov-ru/website`. Это не отчёт о запуске сайта.

## Проверенные файлы

- [README.md](https://github.com/letenkov-ru/website/blob/main/README.md): Hugo, локальные команды, управление модулями и Renovate; ссылка на fork темы не соответствует импорту.
- [hugo.yaml](https://github.com/letenkov-ru/website/blob/main/hugo.yaml): baseURL, RU/EN, Hextra, старые метаданные, тема, ссылка на фото.
- [go.mod](https://github.com/letenkov-ru/website/blob/main/go.mod): upstream Hextra v0.12.3.
- [content/_index.md](https://github.com/letenkov-ru/website/blob/main/content/_index.md): Platform/Data Platform позиционирование, экспертиза, контакты.
- [content/about.md](https://github.com/letenkov-ru/website/blob/main/content/about.md): инженерный подход, ссылка `/posts/`.
- [head-end.html](https://github.com/letenkov-ru/website/blob/main/layouts/partials/custom/head-end.html): структурированные данные Person.
- [pages.yaml](https://github.com/letenkov-ru/website/blob/main/.github/workflows/pages.yaml): Hugo 0.164.0, Go 1.26, публикация main.

В полученном дереве main присутствовали английские версии и i18n, Dev Container, Renovate, CNAME, каталоги изображений с `.gitkeep`. Отдельных разделов решений, услуг, портфолио и публикаций не обнаружено. Английские тексты целиком при этом аудите не были прочитаны; проверку их содержания выполнить при реализации.

Открытые на момент чтения PR обновлений: [#16 Go](https://github.com/letenkov-ru/website/pull/16), [#17 Hugo](https://github.com/letenkov-ru/website/pull/17), [#18 Hextra](https://github.com/letenkov-ru/website/pull/18). Не считать их слитыми.

Последний полученный main SHA: [566d1aa](https://github.com/letenkov-ru/website/commit/566d1aa14a87f3d14d9e25541e672881b3e7f45d). Последний полученный успешный запуск Pages: [30888021218](https://github.com/letenkov-ru/website/actions/runs/30888021218), 04.08.2026. Состояние может измениться. Агент проверяет actual HEAD и текущую сборку перед работой.

## Что не проверено

Локальная сборка, отрисовка, мобильный вид, сетевые ответы, реальная доступность ссылок, производительность, полная безопасность, содержимое английских страниц, состояние DNS/Pages после последнего полученного запуска. Пакет не меняет исходный код сайта и не подтверждает работоспособность релиза.

## Контрольная сборка 14.12.2026

Локальные main и origin/main указывали на 566d1aa. Изменений отслеживаемых файлов не было, пакет задания и docs/ находились вне индекса. Ветка feature/fde-landing создана до правок. После разрешения записи в кэш Hugo команда hugo mod graph подтвердила imfing/hextra v0.12.3. Сборка hugo --gc --minify в пустую папку прошла на Hugo 0.172.1, Go 1.27.5 (10 RU, 8 EN по счётчику Hugo). Обнаружены отсутствующее фото, ссылки на posts в обеих локалях и устаревшие метаданные. Проверка кандидата описана в RELEASE-REPORT.md.
