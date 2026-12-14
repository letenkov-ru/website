# v0.1.0 · кандидат на проверку владельцем

14 декабря 2026 года. База main 566d1aa14a87f3d14d9e25541e672881b3e7f45d. Ветка feature/fde-landing. Точный SHA доступен в [истории ветки](https://github.com/letenkov-ru/website/commits/feature/fde-landing) и в PR. Merge, публикация, изменения DNS и Pages не выполнялись.

## Результат

Главная RU/EN предлагает шесть вариантов работы и четыре этапа сотрудничества. Старые адреса главной и About сохранены, инженерный материал перенесён на /expertise/ и /en/expertise/. Выбраны четыре концепции и две услуги без заявлений о внедрении. Отдельная страница опыта и общая YAML-запись для двух переводов позволяют расширить каталог. ADR остаются Proposed.

[Снимки обеих тем и языков при 390 и 1440 px](screenshots/). Публичный preview не создавался. Для локального просмотра выполните `hugo server --disableFastRender` и откройте http://localhost:1313/. Чистая сборка описана в [README](../README.md).

## Проверки

Соответствие ID приведено в [матрице TESTING](../TESTING.md). Локально использовались Go 1.27.5, Hextra 0.12.3, Hugo Extended 0.164.0 для кандидата. Версия Go в Actions — 1.26.

| ID | Статус | Результат |
|---|---|---|
| T-01 | PASS | [Baseline](BASELINE.md) на 0.172.1, кандидат на 0.164.0, hugo --gc --minify в чистый каталог |
| T-02 | PASS | Обе главные, 6 описаний проблемы и пользы, статус, адрес и тема письма, этапы, контакт |
| T-03 | PASS | /, /en/, обе About, ссылки на опыт и профессиональные интересы |
| T-04 | PASS | Сверены переводы и переходы между всеми тремя парами страниц |
| T-05 | PASS | Сопоставлены исходные контакты и опыт, нет вымышленных кейсов, предложение FDE описано как подход |
| T-06 | PASS | В Chrome проверены первые восемь остановок Tab с видимым фокусом, Enter для темы и CTA на контакты. Проверены адреса, без отправки сообщений |
| T-07 | PASS | Chrome 158.0.8127.109, Playwright, 6 страниц × 360/390/768/1440 × 2 темы. Сравнение scrollWidth и clientWidth документа и элементов, без переполнения |
| T-08 | PASS | Переключение тем, reduced motion, расчёт контраста текста навигации, заголовков, абзацев, ссылок и статусов по вычисленным цветам ≥4.5. Исправлены номера этапов, оформление примечания и ошибка JS боковой панели |
| T-09 | PASS | В копии сайта добавлена запись temporary-test, обе главные показали её без изменения шаблона. Тестовая запись удалена |
| T-10 | PASS | Сверены конфигурация, модуль, инструкции и версии, отмечено расхождение Dev Container |
| T-11 | PASS | Фактический HTML, canonical, hreflang, OG, Person без фото, один h1, локальный знак с размерами, sitemap и robots |
| T-12 | PASS | scripts/check.py проверил 9 HTML и 3 sitemap. curl с переходами получил HTTP 200 для Telegram, GitHub и LinkedIn |
| T-13 | PASS | Проверены определения workflow. pull_request только читает и проверяет, pages.yaml не изменён. Результат удалённого запуска см. в Checks PR |
| T-14 | PASS | Проверены исходники и экспорт, поиск типовых секретов в индексе, зависимости без изменений, нет форм и внешних скриптов |
| T-15 | PASS | Сверены отчёт, backlog, снимки, команды и процедура отката |

## Ограничения и передача

Lighthouse, полный аудит WCAG, Safari и реальные телефоны — NOT RUN. Проверки Chrome выполнены на локальном HTTP-сервере с эмуляцией ширины. HTTP 200 не удостоверяет владельца профиля. Открытие mailto зависит от настроенного почтового клиента. Владелец перед выпуском подтверждает тексты, контакты, права на материалы, формат FDE и результаты CI. Внутренние проекты каталога и портфолио в публичный репозиторий не включены.

Перед merge зафиксировать последний успешный SHA Pages по Actions. Текущий production SHA не установлен. При регрессии подготовить отдельный PR с revert объединённого изменения, повторить сборку, согласовать merge, проверить обе локали и HTTPS по [плану отката](../DEPLOYMENT.md).

## Изменённые файлы

```text
.github/workflows/check.yaml
AGENTS.md
ARCHITECTURE.md
BACKLOG.md
CHANGELOG.md
CONTENT.md
DEPLOYMENT.md
DESIGN.md
README.md
REQUIREMENTS.md
ROADMAP.md
SECURITY.md
TASK.md
TESTING.md
USER_GUIDE.md
assets/css/custom.css
content/_index.en.md
content/_index.md
content/about.en.md
content/about.md
content/expertise.en.md
content/expertise.md
data/solutions.yaml
docs/BASELINE.md
docs/adr/0001-retain-hugo-hextra.md
docs/adr/0002-content-model.md
docs/adr/0003-contact-without-backend.md
docs/adr/0004-bilingual-content.md
docs/adr/0005-release-controls.md
docs/adr/0006-scope-and-evidence.md
docs/adr/README.md
docs/screenshots/en1440dark.png
docs/screenshots/en1440light.png
docs/screenshots/en390dark.png
docs/screenshots/en390light.png
docs/screenshots/ru1440dark.png
docs/screenshots/ru1440light.png
docs/screenshots/ru390dark.png
docs/screenshots/ru390light.png
hugo.yaml
i18n/en.yaml
i18n/ru.yaml
layouts/home.html
layouts/partials/custom/head-end.html
layouts/partials/favicons.html
layouts/partials/footer.html
layouts/partials/layers.html
layouts/partials/navbar.html
layouts/partials/profile-links.html
layouts/partials/scripts/core.html
layouts/single.html
scripts/check.py
static/mark.svg
docs/RELEASE-REPORT.md
```
