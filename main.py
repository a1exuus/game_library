from environs import Env
import requests


def main(api_key):
    list_of_games = get_list_of_games(api_key)
    for game in list_of_games:
        response = requests.get(f'https://api.rawg.io/api/games/{game['slug']}/screenshots', params={'key': api_key}).json()
        screenshots = []
        for screenshot in response['results']:
            screenshots.append(screenshot['image'])

        response = requests.get(f'https://api.rawg.io/api/games/{game['slug']}/stores', params={'key': api_key}).json()
        stores = []
        for store in response['results']:
            stores.append(store['url'])
        print(f"""Название игры: {game['name']}
Дата выхода: {game['released']}
Ссылка на игру: https://rawg.io/games/{game['slug']}
Скриншоты из игры:
{'\n'.join(screenshots)}
Где купить:
{'\n'.join(stores)}
""")


def get_list_of_games(api_key):
    params = {
        'key': api_key,
        'genres': 'strategy',
        'page_size': 10,
        'ordering': '-metacritic',
        'tags': 'multiplayer'
    }
    response = requests.get('https://api.rawg.io/api/games', params=params)
    return response.json()['results']


if __name__ == '__main__':
    env = Env()
    env.read_env()
    api_key = env('API_KEY')
    main(api_key)
