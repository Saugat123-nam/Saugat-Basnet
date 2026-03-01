import re, socket, hashlib, requests
import dns.resolver

FREE_PROVIDERS = [
    'gmail.com', 'yahoo.com', 'hotmail.com',
    'outlook.com', 'protonmail.com', 'icloud.com'
]

def email_osint(email):
    print(f'Email OSINT: {email}')
    print('=' * 50)

    if not re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email):
        print('[-] Invalid email format.')
        return

    domain = email.split('@')[1]
    print(f'[+] Domain       : {domain}')

    try:
        ip = socket.gethostbyname(domain)
        print(f'[+] Domain IP    : {ip}')
    except:
        print('[-] Could not resolve domain IP')

    try:
        mx_records = dns.resolver.resolve(domain, 'MX')
        mx_list = ', '.join(str(r.exchange) for r in mx_records)
        print(f'[+] MX Records   : {mx_list}')
    except:
        print('[-] MX lookup failed')

    email_hash = hashlib.md5(email.strip().lower().encode()).hexdigest()
    gravatar_url = f'https://www.gravatar.com/avatar/{email_hash}?d=404'
    r = requests.get(gravatar_url)
    gravatar_status = 'Found' if r.status_code == 200 else 'Not found'
    print(f'[+] Gravatar     : {gravatar_status}')

    provider = 'Free Provider' if domain in FREE_PROVIDERS else 'Custom/Corporate'
    print(f'[+] Provider Type: {provider}')