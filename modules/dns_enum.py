import dns.resolver

def enum_dns(domain):
    record_types = ["A", "MX", "NS", "TXT"]
    for rtype in record_types:
        try:
            answers = dns.resolver.resolve(domain, rtype)
            for rdata in answers:
                print(f"{rtype} kaydı: {rdata}")
        except:
            continue
