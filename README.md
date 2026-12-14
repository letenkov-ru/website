# letenkov.ru

Двуязычный сайт независимого инженера Евгения Летенкова. [Релиз v0.1.0](https://github.com/letenkov-ru/website/releases/tag/v0.1.0) включает коммерческую главную, профиль и инженерную экспертизу. Сайт собирается Hugo Modules с [Hextra](https://github.com/imfing/hextra) v0.12.3.

## Запуск

Для повторения CI используйте Hugo Extended 0.164.0, Go 1.26 и Python 3.9+ для проверки экспорта. При первом запуске нужен доступ к модулям Go. Dev Container пока закрепляет более старый Hugo 0.145.0.

```sh
hugo version
go version
hugo mod graph
hugo server --disableFastRender
```

Откройте http://localhost:1313/ или http://localhost:1313/en/. Для проверки production-сборки из корня репозитория выполните

```sh
out=$(mktemp -d)
hugo --gc --minify --destination "$out" && python3 scripts/check.py "$out"
python3 scripts/test_catalog.py
```

## Изменения

[Релиз v0.2.0](https://github.com/letenkov-ru/website/releases/tag/v0.2.0) добавляет [каталог](docs/CATALOG-0.2.0.md) из 14 пар страниц. Локально откройте http://localhost:1313/solutions/ и http://localhost:1313/en/solutions/. [Результаты и снимки](docs/RELEASE-0.2.0.md).

[Релиз v0.3.0](https://github.com/letenkov-ru/website/releases/tag/v0.3.0) добавляет семь форматов сотрудничества и двусторонние ссылки между услугами и решениями. Откройте http://localhost:1313/services/ и http://localhost:1313/en/services/. См. [ТЗ](docs/SERVICES-0.3.0.md) и [отчёт со снимками](docs/RELEASE-0.3.0.md).

В [релизе v0.4.0](https://github.com/letenkov-ru/website/releases/tag/v0.4.0) добавлены разбор собственного сайта и два демонстрационных расчёта. Откройте http://localhost:1313/portfolio/ или http://localhost:1313/en/portfolio/. [Проверки и снимки](docs/RELEASE-0.4.0.md).

В [релизе v0.5.0](https://github.com/letenkov-ru/website/releases/tag/v0.5.0) добавлены страницы торговли и профессиональных услуг. Откройте http://localhost:1313/industries/ или http://localhost:1313/en/industries/. [ТЗ](docs/INDUSTRIES-0.5.0.md) и [результаты проверок](docs/RELEASE-0.5.0.md).

Кандидат v0.6.0 добавляет [инженерные статьи](docs/RELEASE-0.6.0.md). Для проверки откройте http://localhost:1313/posts/ и http://localhost:1313/en/posts/.

- [Руководство владельца](USER_GUIDE.md) описывает тексты, контакты и каталог.
- [Архитектура](ARCHITECTURE.md) и [ADR](docs/adr/README.md) фиксируют устройство сайта.
- [Проверки](TESTING.md) и [отчёт](docs/RELEASE-REPORT.md) содержат сценарии, результаты и снимки.
- [Доставка и откат](DEPLOYMENT.md) описывают GitHub Pages. Проверка PR ограничена чтением репозитория. Push в main запускает публикацию, требуется согласие владельца.
- Обновления Renovate рассматриваются отдельными PR. Не обновляйте зависимости в рамках правок оформления.
