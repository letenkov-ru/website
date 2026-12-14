# v0.1.0 · опубликовано 14 декабря 2026 года

[PR #19](https://github.com/letenkov-ru/website/pull/19) из feature/fde-landing (59e76df) прошёл [проверку CI](https://github.com/letenkov-ru/website/actions/runs/49252045777) и объединён в main по согласованию владельца. [GitHub Pages](https://github.com/letenkov-ru/website/actions/runs/49253418185) успешно опубликовал e7db60593fad229ebfc6f1435b662bf479db44e0. Этому коммиту соответствуют аннотированный тег и [GitHub Release v0.1.0](https://github.com/letenkov-ru/website/releases/tag/v0.1.0).

После публикации проверены по HTTPS обе главные, About и Expertise на обоих языках, sitemap.xml и robots.txt. Все восемь адресов вернули HTTP 200, заголовки шести страниц соответствовали релизу.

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

Полный аудит WCAG, Safari и реальные телефоны — NOT RUN. Проверки Chrome выполнены на локальном HTTP-сервере с эмуляцией ширины. HTTP 200 не удостоверяет владельца профиля. Открытие mailto зависит от настроенного почтового клиента. Внутренние проекты каталога и портфолио в публичный репозиторий не включены.

Предыдущая успешная [сборка Pages](https://github.com/letenkov-ru/website/actions/runs/30888021218) соответствует 566d1aa14a87f3d14d9e25541e672881b3e7f45d. При регрессии подготовить отдельный PR с revert объединённого изменения, повторить сборку, согласовать merge, проверить обе локали и HTTPS по [плану отката](../DEPLOYMENT.md).

## Контроль после выпуска · 14.12.2026

Lighthouse 13.8.0, Chrome 158 headless, стандартная мобильная эмуляция, один запуск для каждого URL. Пример повторения с установленным Lighthouse той же версии — `lighthouse https://letenkov.ru/ --chrome-flags="--headless" --only-categories=performance,accessibility,seo`.

| URL | Performance | Accessibility | SEO | FCP / LCP | CLS | TBT |
|---|---:|---:|---:|---|---:|---:|
| https://letenkov.ru/ | 100 | 100 | 100 | 1,1 / 1,1 с | 0 | 0 мс |
| https://letenkov.ru/en/ | 100 | 100 | 100 | 0,9 / 0,9 с | 0 | 0 мс |

Оба замера выше ориентиров TESTING.md. Это лабораторные показатели. Возможная экономия по оценке Lighthouse — 16 КиБ при улучшении кеширования и 60–70 мс при сокращении блокировки отрисовки. Перед изменением стилей стоит повторить замеры на каталоге.

### Renovate

- [#16](https://github.com/letenkov-ru/website/pull/16) обновляет Go в обоих workflow до 1.27. [CI прошёл](https://github.com/letenkov-ru/website/actions/runs/49253580298). Директива go.mod остаётся 1.21.
- [#17](https://github.com/letenkov-ru/website/pull/17) обновляет Hugo в обоих workflow до 0.172.2. [CI прошёл](https://github.com/letenkov-ru/website/actions/runs/49253595958). При принятии сверить версии в README и DEPLOYMENT.
- [#18](https://github.com/letenkov-ru/website/pull/18) на 8198c63 меняет Hextra на 0.13.0. На момент проверки у PR отсутствовал результат CI. В копии v0.1.0 с go.mod и go.sum из PR чистая сборка Hugo 0.164.0 без GitInfo и scripts/check.py прошли. Hugo дописал хеш архива модуля в go.sum. До merge включить хеш в PR, проверить CI, обе темы и переключатель с локальными partials.

Изменения зависимостей рассматриваются отдельно. Ни один из этих PR в v0.1.0 не входит.

## Изменённые файлы в PR #19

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
