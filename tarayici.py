import socket

# Hedef bilgisi
target = input("Taramak istediğiniz IP adresini girin (Örn: 127.0.0.1): ")

print(f"\n{target} adresi taranıyor...\n")

try:
    # 1'den 100'e kadar olan portları kontrol edelim (En yaygın olanlar)
    for port in range(1, 101):
        # AF_INET: IPv4 kullanacağımızı belirtir
        # SOCK_STREAM: TCP bağlantısı kuracağımızı belirtir
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Soketin çok uzun süre beklemesini engelle
        sock.settimeout(0.5)
        
        # connect_ex hata kodu döndürür; 0 ise bağlantı başarılı (port açık) demektir
        result = sock.connect_ex((target, port))
        
        if result == 0:
            try:
                # Portun standart ismini al (Örn: 53 -> domain, 80 -> http)
                service = socket.getservbyport(port)
            except:
                service = "Bilinmeyen Servis"
            
            print(f"[+] Port {port}: AÇIK ({service})")
        sock.close()

except KeyboardInterrupt:
    print("\nTarama kullanıcı tarafından durduruldu.")
except Exception as e:
    print(f"Bir hata oluştu: {e}")

print("\nTarama tamamlandı.")