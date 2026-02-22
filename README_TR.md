# 🛡️ AI Destekli USB Guard ve BadUSB Simülasyonu

Bu proje, Raspberry Pi Pico kullanarak gerçekleştirilen bir **HID (Klavye Emülasyonu) Saldırısını** ve bu saldırıyı durduran **Davranışsal Analiz Tabanlı Savunma Sistemi**ni içermektedir.

## 🚀 Çalışma Mantığı
1. **Saldırı:** Raspberry Pi Pico, bir "BadUSB" cihazı gibi davranarak sisteme sızar ve yetkisiz komutlar (not defteri açma vb.) çalıştırır.
2. **Savunma (USB Guard):** Arka planda çalışan Python scripti, klavye vuruş hızını (CPS) ölçer ve şüpheli komut kalıplarını (`powershell`, `cmd`, vb.) tarar.
3. **Önleme:** Bir anomali tespit edildiği anda, script klavye girişini yazılımsal olarak kilitler ve saldırıyı durdurur.

## 🛠️ Özellikler
- **Anomali Tespiti:** İnsan sınırlarını aşan (saniyede 20+ karakter) giriş hızlarını yakalar.
- **Örüntü Tanıma:** Zararlı anahtar kelimeleri gerçek zamanlı olarak tespit eder.
- **CircuitPython Entegrasyonu:** Pico için hızlı konuşlandırılabilir saldırı scriptleri.

## 📸 Demo Görseli
![USB Guard Demo](assets/demo.png)

## ⚖️ Yasal Uyarı
Bu proje tamamen eğitim ve etik hacking amaçlıdır. Sahibi olmadığınız sistemlerde denemeyiniz.