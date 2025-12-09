import google.generativeai as genai
import os
from dotenv import load_dotenv

# .env dosyasını yükle
load_dotenv()

# API Anahtarını al
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("❌ HATA: API anahtarı bulunamadı! Lütfen .env dosyasını kontrol et.")
else:
    print(f"🔑 Anahtar bulundu, Google'a bağlanılıyor...")
    genai.configure(api_key=api_key)

    print("\n📋 KULLANILABİLİR MODELLER LİSTESİ:")
    try:
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                print(f"   ✅ {m.name}")
    except Exception as e:
        print(f"❌ Bir hata oluştu: {e}")