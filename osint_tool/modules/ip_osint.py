import socket, requests, whois

def ip_osint(target):
    print(f'IP/Domain OSINT: {target}')
    print('=' * 50)

    try:
        ip = socket.gethostbyname(target)
        print(f'[+] Resolved IP  : {ip}')
    except:
        ip = target
        print(f'[+] Target IP    : {ip}')

    try:
        response = requests.get(f'http://ip-api.com/json/{ip}', timeout=5)
        data = response.json()
        if data.get('status') == 'success':
            print(f'[+] Country      : {data.get("country")}')
            print(f'[+] Region       : {data.get("regionName")}')
            print(f'[+] City         : {data.get("city")}')
            print(f'[+] ISP          : {data.get("isp")}')
            print(f'[+] Organisation : {data.get("org")}')
            print(f'[+] Timezone     : {data.get("timezone")}')
            print(f'[+] Coordinates  : {data.get("lat")}, {data.get("lon")}')
    except Exception as e:
        print(f'[-] Geolocation failed: {e}')

    try:
        w = whois.whois(target)
        print(f'[+] Registrar    : {w.registrar}')
        print(f'[+] Created      : {w.creation_date}')
        print(f'[+] Expires      : {w.expiration_date}')
        print(f'[+] Name Servers : {w.name_servers}')
    except Exception as e:
        print(f'[-] WHOIS failed: {e}')