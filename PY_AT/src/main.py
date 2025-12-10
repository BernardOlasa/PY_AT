import json
import os
from scraper import get_movies
from models import Series
from database import init_db, save_to_db
from analysis import analyze_data


def load_config():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    config_path = os.path.join(project_root, 'config.json')
    print(f"Lendo configuração de: {config_path}")

    with open(config_path, 'r') as f:
        return json.load(f)


def main():
    config = load_config()

    headers = config.get('headers')

    print("Iniciando Scraping...")

    catalog = get_movies(config['url'], headers, config['n_filmes'])

    if not catalog:
        print("AVISO: Nenhum filme foi encontrado pelo scraper. Verifique os seletores ou bloqueio do site.")

    s1 = Series("Breaking Bad", 2008, 5, 62)
    s2 = Series("Game of Thrones", 2011, 8, 73)
    catalog.extend([s1, s2])

    if catalog:
        print(f"\nExemplo de objeto: {catalog[0]}")

    print("Salvando no Banco de Dados...")
    engine = init_db()
    save_to_db(engine, catalog)

    print("Iniciando Análise de Dados...")
    analyze_data(engine)


if __name__ == "__main__":
    main()