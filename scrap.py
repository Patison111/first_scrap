import requests
from bs4 import BeautifulSoup
from pathlib import Path

#1. Определяем путь к рабочему столу
desktop = Path.home() / "Desktop"
if not desktop.exists():
    desktop = Path.home() / "OneDrive" / "Desktop"

#На всякий случай создаем папку, если путь не найден
desktop.mkdir(parents=True, exist_ok=True)

file_path = desktop / "list_books.txt"

#2. Подготовка к парсингу
page_number = 1
base_url = "https://books.toscrape.com/catalogue/category/books/fantasy_19/page-{}.html"
total_books_count = 0

#Сначала очищаем файл или создаем новый (один раз в начале)
with open(file_path, "w", encoding="utf-8") as f:
    f.write("Сбор данных о книгах (Fantasy):\n" + "=" * 30 + "\n")

#Узнаем общее количество страниц
response = requests.get(base_url.format(page_number))
soup = BeautifulSoup(response.text, 'html.parser')
pagination_text = soup.find('li', class_='current').get_text(strip=True)
total_pages = int(pagination_text.split()[-1])

#3. Основной цикл
while page_number <= total_pages:
    current_url = base_url.format(page_number)
    response = requests.get(current_url)
    soup = BeautifulSoup(response.text, 'html.parser')

    books = soup.find_all('article', class_='product_pod')

    #ВАЖНО: используем режим "a" (append), чтобы добавлять данные, а не стирать их
    with open(file_path, "a", encoding="utf-8") as f:
        f.write(f"\n--- Страница {page_number} (найдено на странице: {len(books)}) ---\n")
        for book in books:
            title = book.h3.a['title']
            price = book.find('p', class_='price_color').text
            f.write(f"Книга: {title} | Цена: {price}\n")  #Добавил \n для переноса строк
            total_books_count += 1

    print(f"Обработана страница {page_number} из {total_pages}")
    page_number += 1

#Записываем финальный итог
with open(file_path, "a", encoding="utf-8") as f:
    f.write(f"\n" + "=" * 30 + f"\nИтого найдено книг во всей категории: {total_books_count}")

print(f"\nГотово! Файл сохранен: {file_path}")
