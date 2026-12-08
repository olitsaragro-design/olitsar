"""IndexNow: список URL із sitemap.xml для миттєвого повідомлення Bing (ChatGPT-пошук, Copilot) та інших пошуковиків.

Ключ: файл <KEY>.txt у корені сайту (https://olitsar.com/<KEY>.txt).
Запуск: python3 seo/indexnow.py [усі|змінені]  -> друкує JSON-тіло для POST https://www.bing.com/indexnow
  «змінені» — лише URL, у яких lastmod = сьогодні.
Відправка: POST JSON (Content-Type: application/json; charset=utf-8) на https://www.bing.com/indexnow
або https://api.indexnow.org/indexnow. Відповідь 200/202 — прийнято.
"""
import glob, json, os, re, sys, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = "3c61ee0275c72712428dacaccabf1e49"

def main():
    os.chdir(ROOT)
    assert os.path.exists(f"{KEY}.txt"), "немає ключ-файлу"
    xml = open("sitemap.xml", encoding="utf-8").read()
    urls = re.findall(r"<url>\s*<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", xml)
    mode = sys.argv[1] if len(sys.argv) > 1 else "усі"
    today = datetime.date.today().isoformat()
    sel = [u for u, d in urls if mode == "усі" or d == today]
    print(json.dumps({"host": "olitsar.com", "key": KEY,
                      "keyLocation": f"https://olitsar.com/{KEY}.txt", "urlList": sel}, ensure_ascii=False))

if __name__ == "__main__":
    main()
