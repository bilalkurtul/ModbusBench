# ModbusBench — Modbus RTU Deney ve Paket Simülatörü

ESP32, MAX485 uyumlu dönüştürücü üzerinden Modbus RTU master olarak iki holding register okumayı dener. Bilgisayardaki Python aracı seri porta ihtiyaç duymadan örnek cevap çerçevesi üretir ve CRC16 hesaplamasını test eder.

## Gerekenler
- Klasik ESP32 DevKit
- MAX485/RS-485 modülü (ESP32 lojik seviyesiyle uyumluluğu doğrulanmış)
- Test için Modbus RTU slave ya da USB-RS485 adaptörü

## ESP32 bağlantısı
RX2 → GPIO16, TX2 → GPIO17. DE ve /RE pinlerini birleştirip GPIO4'e bağla. A/B hattını karşı cihazın A/B uçlarına bağla; etiket adları üreticiye göre ters olabildiğinden ölçüm/cihaz dokümanından doğrula. GND referansını ve hat sonlandırma/bias gereksinimini değerlendir. Enerjiliyken kablo söküp takma.

## Bilgisayarda kullanım
Python 3 ile bu klasörde:

```bash
python -m unittest discover -s tests -v
python host/modbus_sim.py "01 03 00 00 00 02 c4 0b"
```

Firmware'i PlatformIO ile derleyip karta yükle. Gerçek bir slave'in baud hızı, parity, slave adresi ve register haritasıyla kaynak ayarlarının eşleşmesi gerekir.

## Sınırlar
Python simülatörü gerçek RS-485 hattını veya cihaz uyumluluğunu kanıtlamaz. Fiziksel Modbus testi yapılmadı. İzole olmayan RS-485 donanımını uzun/kirli endüstriyel hatta bağlama.
