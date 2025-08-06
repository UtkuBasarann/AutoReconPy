from modules.port_scan import scan_ports
from modules.whois_lookup import get_whois
from modules.dns_enum import enum_dns

def main():
    target = input("Hedef IP veya domain girin: ")

    print("[*] Whois sorgulanıyor...")
    get_whois(target)

    print("[*] DNS bilgileri alınıyor...")
    enum_dns(target)

    print("[*] Port taraması başlatılıyor...")
    scan_ports(target)

if __name__ == "__main__":
    main()
