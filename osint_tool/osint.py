import argparse
from modules.username    import check_username
from modules.email_osint import email_osint
from modules.ip_osint    import ip_osint

def main():
    parser = argparse.ArgumentParser(
        description='OSINT Reconnaissance Tool',
        epilog='Example: python osint.py --username johndoe'
    )
    parser.add_argument('--username', help='Target username')
    parser.add_argument('--email',    help='Target email address')
    parser.add_argument('--ip',       help='Target IP or domain')
    args = parser.parse_args()

    if not any(vars(args).values()):
        parser.print_help()
        return

    if args.username: check_username(args.username)
    if args.email:    email_osint(args.email)
    if args.ip:       ip_osint(args.ip)

if __name__ == '__main__':
    main()
    
