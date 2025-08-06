# AutoReconPy

AutoReconPy, hedef sistemlerle ilgili temel bilgileri hızlıca toplamak için geliştirilmiş basit bir Python aracı. WHOIS, DNS ve port taraması gibi klasik keşif işlemlerini otomatikleştirir. Özellikle CTF'lerde ya da hızlı ön analizlerde iş görür.

## Özellikler

- Domain veya IP için WHOIS sorgusu
- A, MX, NS, TXT gibi temel DNS kayıtlarının çözümü
- 1–1024 arası hızlı port taraması (çoklu thread'li)

## Kullanım

```bash
pip install -r requirements.txt
python autorecon.py
```

Komut sonrası hedef IP veya domain girmen istenir.

## Yapı

```
modules/
├── whois_lookup.py
├── dns_enum.py
└── port_scan.py
```

## Notlar

- `python-whois` sayesinde sistem bağımsız WHOIS yapılır.
- Port tarama kısmı threading desteklidir; uzun sürmez.
