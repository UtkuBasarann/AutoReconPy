import socket
import threading

def scan_port(target, port, open_ports):
    try:
        sock = socket.socket()
        sock.settimeout(0.1)
        sock.connect((target, port))
        open_ports.append(port)
        sock.close()
    except:
        pass

def scan_ports(target):
    open_ports = []
    threads = []

    print("Port taraması başlatılıyor (1–1024)...")

    for port in range(1, 1025):
        t = threading.Thread(target=scan_port, args=(target, port, open_ports))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    if open_ports:
        print(f"Açık portlar: {open_ports}")
    else:
        print("Açık port bulunamadı.")
