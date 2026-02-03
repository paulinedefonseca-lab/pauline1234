#!/usr/bin/env python3
"""
Web scraper voor books.toscrape.com
Haalt boektitels, prijzen en sterbeoordelingen op en slaat ze op in een CSV-bestand.
"""

import requests
from bs4 import BeautifulSoup
import csv


def get_star_rating(rating_class):
    """Converteer rating class naar numerieke waarde."""
    rating_map = {
        'One': 1,
        'Two': 2,
        'Three': 3,
        'Four': 4,
        'Five': 5
    }
    
    for rating_text, rating_value in rating_map.items():
        if rating_text in rating_class:
            return rating_value
    return 0


def scrape_books():
    """Scrape boekgegevens van books.toscrape.com."""
    url = 'https://books.toscrape.com'
    
    print(f"Pagina ophalen van {url}...")
    response = requests.get(url)
    response.raise_for_status()
    
    print("HTML parseren...")
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Zoek alle boekartikelcontainers
    books = soup.find_all('article', class_='product_pod')
    
    book_data = []
    
    print(f"{len(books)} boeken gevonden. Gegevens extraheren...")
    
    for book in books:
        # Titel extraheren
        title = book.h3.a['title']
        
        # Prijs extraheren
        price = book.find('p', class_='price_color').text
        
        # Sterbeoordeling extraheren
        star_element = book.find('p', class_='star-rating')
        rating_class = star_element['class']
        rating = get_star_rating(rating_class)
        
        book_data.append({
            'title': title,
            'price': price,
            'rating': rating
        })
    
    return book_data


def save_to_csv(book_data, filename='books.csv'):
    """Sla boekgegevens op in een CSV-bestand."""
    print(f"Gegevens opslaan in {filename}...")
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['title', 'price', 'rating']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        writer.writerows(book_data)
    
    print(f"Succesvol {len(book_data)} boeken opgeslagen in {filename}")


def main():
    """Hoofdfunctie."""
    try:
        book_data = scrape_books()
        save_to_csv(book_data)
        print("\nKlaar!")
    except requests.RequestException as e:
        print(f"Fout bij ophalen van de pagina: {e}")
    except Exception as e:
        print(f"Er is een fout opgetreden: {e}")


if __name__ == '__main__':
    main()
