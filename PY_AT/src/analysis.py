import pandas as pd
import os


def categorize_rating(rating):
    if rating >= 9.0: return "Obra-prima"
    if 8.0 <= rating < 9.0: return "Excelente"
    if 7.0 <= rating < 8.0: return "Bom"
    return "Mediano"


def analyze_data(engine):
    try:
        df_movies = pd.read_sql("SELECT * FROM movies", engine)
        df_series = pd.read_sql("SELECT * FROM series", engine)

        print("\n--- 5 Primeiros Filmes do DB ---")
        print(df_movies.head())

        df_movies = df_movies.sort_values(by='rating', ascending=False)
        top_movies = df_movies[df_movies['rating'] > 9.0]

        print("\n--- Filmes Nota > 9.0 ---")
        print(top_movies[['title', 'rating']].head())

        os.makedirs('data', exist_ok=True)
        df_movies.to_csv('data/movies.csv', index=False)
        df_series.to_csv('data/series.csv', index=False)
        df_movies.to_json('data/movies.json', orient='records')
        print("\nArquivos CSV e JSON exportados na pasta data/.")

        df_movies['categoria'] = df_movies['rating'].apply(categorize_rating)
        print("\n--- Categorias ---")
        print(df_movies[['title', 'rating', 'categoria']].head(10))

        resumo = df_movies.pivot_table(index='year', columns='categoria', values='title', aggfunc='count', fill_value=0)
        print("\n--- Resumo por Ano e Categoria ---")
        print(resumo.tail())

    except Exception as e:
        print(f"Erro na análise de dados: {e}")