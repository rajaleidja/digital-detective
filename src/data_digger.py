import argparse
from src.search import search_by_name, search_by_ip, search_by_username

def main():
    parser = argparse.ArgumentParser(description="OSINT CLI Tool")
    parser.add_argument("-n", "--name", help="Search by name")
    parser.add_argument("-ip", "--ip", help="Search by IP")
    parser.add_argument("-un", "--username", help="Search by username")

    args = parser.parse_args()

    if args.name:
        search_by_name(args.name)
    elif args.ip:
        search_by_ip(args.ip)
    elif args.username:
        search_by_username(args.username)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
