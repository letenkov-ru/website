# v0.5.0 · Отраслевые предложения

[Релиз v0.5.0](https://github.com/letenkov-ru/website/releases/tag/v0.5.0) опубликован 14.12.2026. Коммит fe249ab9f2759b99bdd10ea54075e55f87b0c4ab объединяет [ТЗ](https://github.com/letenkov-ru/website/pull/27) и [реализацию](https://github.com/letenkov-ru/website/pull/28). [CI](https://github.com/letenkov-ru/website/actions/runs/49345621638) и [Pages](https://github.com/letenkov-ru/website/actions/runs/49346498053) прошли успешно. После публикации проверены HTTP 200 и ссылки на 14 адресах, включая все шесть новых страниц.

14.12.2026 · feature/industries от c2b9ac9 · [ТЗ](INDUSTRIES-0.5.0.md) · [порядок просмотра](../USER_GUIDE.md)

**IND-01 PASS.** Владелец проверил раздел и согласовал оба направления для публикации. Сверка счетов и разбор отказов показаны на вымышленных данных. Слияние и выкладка согласованы.

- **T-01 PASS.** Hugo 0.172.1 и Extended 0.164.0, Go 1.27.5, Hextra 0.12.3. База до снятия draft — 60 страниц, 63 HTML. Обычная сборка кандидата без -D — 66 страниц, 69 HTML и три карты сайта. Обе проверки README выполнены на двух версиях Hugo.
- **IND-02–05, T-02–08 PASS локально.** Chrome 158.0.8127.109, 66 адресов по HTTP, 360/390/768/1440 px, две темы, 528 сочетаний. Проверены переполнение, выборочный контраст, фокус, пропуск меню, смена языка. С JS и без него пройдены оба каталога, обе отрасли, переходы к решениям и обратно, демо. Проверены темы писем, адреса контактов. Примеры сверены с data/portfolio.
- **IND-06, T-09–12 PASS для локальных проверок.** scripts/check.py проверяет ссылки, SEO, перевод и карты сайта. scripts/test_catalog.py добавляет три временные пары и проверяет 24 ошибочных изменения, включая девять отраслевых. Проверена пара без демо. Инструкции обновлены.
- **IND-07, T-13–15 PASS локально.** Зависимости и workflows не менялись. Проверены diff и документация. Результат удалённой проверки см. в Checks PR. Lighthouse 13.8.0 на локальном прототипе до снятия draft, мобильная эмуляция, по одному запуску на каждом из шести новых адресов. Performance, Accessibility и SEO по 100. Повторный Lighthouse, внешние сайты, доставка сообщений, Safari, физические устройства, полный аудит WCAG и замеры Lighthouse в production — NOT RUN.

## Снимки локальной версии

| Страница | RU · светлая | EN · тёмная |
|---|---|---|
| Отрасли | [390](screenshots/v0.5.0/ru390light.png) / [1440](screenshots/v0.5.0/ru1440light.png) | [390](screenshots/v0.5.0/en390dark.png) / [1440](screenshots/v0.5.0/en1440dark.png) |
| Торговля | [390](screenshots/v0.5.0/retailru390light.png) / [1440](screenshots/v0.5.0/retailru1440light.png) | [390](screenshots/v0.5.0/retailen390dark.png) / [1440](screenshots/v0.5.0/retailen1440dark.png) |
| Профессиональные услуги | [390](screenshots/v0.5.0/professional-servicesru390light.png) / [1440](screenshots/v0.5.0/professional-servicesru1440light.png) | [390](screenshots/v0.5.0/professional-servicesen390dark.png) / [1440](screenshots/v0.5.0/professional-servicesen1440dark.png) |

Предыдущий выпуск — v0.4.0. Для отката после выпуска подготовьте отдельный revert PR, проверьте восстановление 60 страниц и отсутствие ссылок на отрасли, согласуйте повторную публикацию по [инструкции](../DEPLOYMENT.md).
