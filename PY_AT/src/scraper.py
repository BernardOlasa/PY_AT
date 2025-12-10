import requests
from bs4 import BeautifulSoup
from models import Movie


def get_movies(url, headers, limit=250):
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'html.parser')
        movies_data = []

        items = soup.select('li.ipc-metadata-list-summary-item')
        print(f"DEBUG: Encontrados {len(items)} itens na página.")

        for item in items[:limit]:
            try:
                # 1. Título
                title_tag = item.select_one('h3.ipc-title__text')
                if not title_tag:
                    title_tag = item.select_one('.ipc-title__text')

                if title_tag:
                    title_text = title_tag.get_text().strip()
                    title = title_text.split('. ', 1)[1] if '. ' in title_text else title_text
                else:
                    print("DEBUG: Título não encontrado em um item.")
                    continue

                # 2. Metadados (Ano)
                metadata_items = item.select('span.cli-title-metadata-item')
                year = 0
                if metadata_items:
                    year_text = metadata_items[0].get_text().strip()
                    if year_text.isdigit():
                        year = int(year_text)

                # 3. Nota (CORREÇÃO AQUI)
                rating_tag = item.select_one('span.ipc-rating-star--rating')
                rating = 0.0
                if rating_tag:
                    # Substitui vírgula por ponto para corrigir erro "could not convert string to float"
                    rating_text = rating_tag.get_text().strip().replace(',', '.')
                    rating = float(rating_text)

                movie_obj = Movie(title, year, rating)
                movies_data.append(movie_obj)

            except Exception as e:
                print(f"Erro ao processar item: {e}")
                continue

        print(f"Total de filmes extraídos com sucesso: {len(movies_data)}")
        return movies_data

    except requests.exceptions.RequestException as e:
        print(f"Erro ao acessar o IMDb: {e}")
        return []