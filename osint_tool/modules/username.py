import requests
from concurrent.futures import ThreadPoolExecutor

PLATFORMS = {
    'GitHub':    'https://github.com/{}',
    'Reddit':    'https://www.reddit.com/user/{}',
    'Instagram': 'https://www.instagram.com/{}',
    'TikTok':    'https://www.tiktok.com/@{}',
    'Twitch':    'https://www.twitch.tv/{}',
    'Medium':    'https://medium.com/@{}',
    'Dev.to':    'https://dev.to/{}',
    'Keybase':   'https://keybase.io/{}',
    'Pinterest': 'https://www.pinterest.com/{}',
}

HEADERS = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

def _check_platform(name, url_template, username):
    url = url_template.format(username)
    try:
        r = requests.get(url, headers=HEADERS, timeout=5)
        if r.status_code == 200:
            print(f'  [FOUND]     {name}: {url}')
        elif r.status_code == 404:
            print(f'  [NOT FOUND] {name}')
        else:
            print(f'  [UNKNOWN {r.status_code}] {name}')
    except requests.exceptions.RequestException as e:
        print(f'  [ERROR]     {name}: {e}')

def check_username(username):
    print(f'Searching username: {username}')
    print('=' * 50)
    with ThreadPoolExecutor(max_workers=10) as executor:
        for name, url in PLATFORMS.items():
            executor.submit(_check_platform, name, url, username)