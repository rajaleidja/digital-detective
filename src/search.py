import requests
from src.config import *
from src.utils import save_result


def search_by_name(name):
    name = f"{name}"
    url = "https://serpapi.com/search.json"
    headers = {"api_key": SERP_API_KEY}
    params = {
        "q": name,
        "engine": "google",
        "api_key": SERP_API_KEY
    }
    
    response = requests.get(url, headers=headers, params=params)
    
    if response.status_code == 200:
        data = response.json()
        print(f"{GREEN}[+] Found:{RESET} {data}")
        save_result(f"n_{name.replace(' ', '_')}.txt", data)
    else:
        print(f"{RED}[-] ERROR SEACHING BY NAME{RESET}")

def search_by_ip(ip):
    url = f"https://ipgeolocation.abstractapi.com/v1/?api_key={ABSTRACT_GEO_API_KEY}&ip_address={ip}"
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        print(f"[+] IP: {data}")
        save_result(f"ip_{ip.replace('.', '_')}.txt", data)
    else:
        print(f"{RED}[-] ERROR SEARCHING BY IP{RESET}")

def search_by_username(username):
    #import requests


    platforms = {
    "Twitter": f"https://twitter.com/{username}",
    "Facebook": f"https://www.facebook.com/{username}",
    "Instagram": f"https://www.instagram.com/{username}",
    "LinkedIn": f"https://www.linkedin.com/in/{username}",
    "GitHub": f"https://github.com/{username}",
    "Reddit": f"https://www.reddit.com/user/{username}",
    "YouTube": f"https://www.youtube.com/{username}",
    "TikTok": f"https://www.tiktok.com/@{username}",
    "Pinterest": f"https://www.pinterest.com/{username}/",
    "Snapchat": f"https://www.snapchat.com/add/{username}",
    "Medium": f"https://medium.com/@{username}",
    "Twitch": f"https://www.twitch.tv/{username}",
    "Steam": f"https://steamcommunity.com/id/{username}",
    "DeviantArt": f"https://www.deviantart.com/{username}",
    "Flickr": f"https://www.flickr.com/people/{username}/",
    "SoundCloud": f"https://soundcloud.com/{username}",
    "VK": f"https://vk.com/{username}",
    "OK.ru": f"https://ok.ru/{username}",
    "Tumblr": f"https://{username}.tumblr.com",
    "Mastodon": f"https://mastodon.social/@{username}",
    "GitLab": f"https://gitlab.com/{username}",
    "Bitbucket": f"https://bitbucket.org/{username}/",
    "500px": f"https://500px.com/{username}",
    "Ask.fm": f"https://ask.fm/{username}",
    "MixCloud": f"https://www.mixcloud.com/{username}/",
    "Dribbble": f"https://dribbble.com/{username}",
    "Patreon": f"https://www.patreon.com/{username}",
    "Spotify": f"https://open.spotify.com/user/{username}",
    "IMDb": f"https://www.imdb.com/user/{username}/",
    "Riot Games": f"https://account.riotgames.com/{username}",
}

    results = {}
    result_lines = []

    print(f"{BLUE}[+] Username: {username} {RESET}")

    for platform, url in platforms.items():
        try:
            response = requests.get(url, allow_redirects=True, timeout=5)
            if response.status_code == 200:
                status = f"{GREEN}Yes{RESET}"
            else:
                status = f"{RED}No{RESET}"
        except requests.exceptions.RequestException:
            status = f"{YELLOW}Error{RESET}"

        results[platform] = status
        line = f"{platform}: {status}"
        print(line)
        result_lines.append(line.replace(GREEN, "").replace(RED, "").replace(YELLOW, "").replace(RESET, ""))

    result_text = "\n".join(result_lines)
    save_result(f"un_{username.replace('.', '_')}.txt", result_text)

    #return results
