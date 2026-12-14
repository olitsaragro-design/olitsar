# SEO-журнал olitsar.com

Ця папка не публікується на сайті (див. `.vercelignore`).
Щотижнева задача записує сюди знімок пошукових запитів із Google Search Console
і перелік змін, щоб наступного тижня порівнювати результати.

- `log.md` — журнал змін по тижнях (дата, що змінено, на який запит, позиція/кліки «до»).
- `gsc-YYYY-MM-DD.csv` — експорт запитів за 28 днів (query, page, clicks, impressions, ctr, position).

## Файли для AI-агентів
- `python3 seo/build_ai.py` (потрібні `html2text`, `beautifulsoup4`) — перегенеровує `llms.txt` і Markdown-версії сторінок у `md/`.
  Запускати після кожної зміни або додавання сторінок, перед комітом.
- `proxy.js` (Routing Middleware, підключений у vercel.json → proxy) віддає `md/<шлях>.md`, коли запит має `Accept: text/markdown`; заголовки — у `vercel.json`.

## AI-пошук (ChatGPT, Copilot, Perplexity, Claude, Gemini)
- ChatGPT-пошук і Copilot беруть результати з індексу **Bing**, Gemini і AI-огляди — з Google. Тому сторінки мають бути в обох індексах.
- **IndexNow** (Bing та інші): ключ-файл `3c61ee0275c72712428dacaccabf1e49.txt` у корені сайту — не видаляти.
  Після кожного деплою: `python3 seo/indexnow.py змінені` (або `усі`) → POST отриманого JSON на `https://www.bing.com/indexnow`
  (з вкладки bing.com у вбудованому браузері: `fetch('/indexnow',{method:'POST',headers:{'Content-Type':'application/json; charset=utf-8'},body})`). 200/202 — прийнято.
- `robots.txt` явно дозволяє пошукових і AI-ботів; `llms.txt`, `llms-full.txt` і `md/` — для AI-агентів (генерує `seo/build_ai.py`).
- На /krupy є блок «Коротко» (#korotko) — головні факти одним списком; при зміні цін оновлювати і його.

## Ціни на крупу
- Сергій, 08.12.2026: ціни на крупу не змінюються («ціни оновлюй сам»). Опт від 1 т: «Полтавська» №3, №4 — 15 грн/кг, «Артек» — 16 грн/кг; роздріб 22/24 грн/кг.
- Сергій, 14.12.2026: ціни на крупу — **з ПДВ**. Писати «з ПДВ» поруч із датою цін на всіх сторінках про крупу.
- Щомісяця (або коли дата старша за ~4 тижні) оновлювати дату «Ціни на ДД.ММ.РРРР» / «Ціни дійсні на …» на всіх сторінках про крупу (krupy.html, блок #korotko, statti/*krup*, pshenychna-krupa-optom), dateModified і lastmod у sitemap; самі цифри не змінювати без нових даних від Сергія.
