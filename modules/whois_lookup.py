import whois

def get_whois(target):
    try:
        result = whois.whois(target)
        print(result)
    except Exception as e:
        print(f"Whois sorgusu başarısız: {e}")
