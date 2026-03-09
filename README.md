# ai-agent

Простая утилита для генерации случайных прокси в формате:

`protocol://ip:port`

## Запуск

```bash
python3 proxy_generator.py
```

## Полезные параметры

- `-n, --count` — сколько прокси сгенерировать (по умолчанию `10`)
- `-p, --protocol` — протокол (`http`, `https`, `socks4`, `socks5`)
- `-o, --output` — сохранить результат в файл

## Примеры

Сгенерировать 5 HTTPS-прокси:

```bash
python3 proxy_generator.py -n 5 -p https
```

Сгенерировать 50 SOCKS5-прокси и сохранить в файл:

```bash
python3 proxy_generator.py -n 50 -p socks5 -o proxies.txt
```

> Важно: скрипт генерирует случайные адреса для тестов/демо и не проверяет, что прокси реально доступны.
