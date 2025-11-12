from environs import Env
import requests


def get_list_of_games(api_key):
    params = {
        'key': api_key,
        'genres': 'strategy',
        'page_size': 10,
        'metacritic': '80,100',
        'ordering': '-metacritic',
        'tags': 'multiplayer'
    }
    response = requests.get('https://api.rawg.io/api/games', params=params)
    return response.json()['results']


def main():
    env = Env()
    env.read_env()
    api_key = env('API_KEY')
    params = {'key': api_key}
    list_of_games = get_list_of_games(api_key)
    for game in list_of_games:
        response = requests.get(f'https://api.rawg.io/api/games/{game['slug']}/screenshots', params=params).json()
        screenshots = []
        for screenshot in response['results']:
            screenshots.append(screenshot['image'])

        response = requests.get(f'https://api.rawg.io/api/games/{game['slug']}/stores', params=params).json()
        stores = []
        for store in response['results']:
            stores.append(store['url'])
        print(f"""Название игры: {game['name']}
Дата выхода: {game['released']}
Ссылка на игру: https://rawg.io/games/{game['slug']}
Оценка Metacritic: {game['metacritic']}
Скриншоты из игры:
{'\n'.join(screenshots)}
Где купить:
{'\n'.join(stores)}
""")


if __name__ == '__main__':
    main()
