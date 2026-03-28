# GEREKLİ KÜTÜPHANELER: pip install flask flask-cors openai
import openai
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app) # Telefonunun sunucuya bağlanmasına izin verir

# İŞTE BÜYÜ BURADA: GPT'NİN BEYNİNE BAĞLANTI KABLOSU
openai.api_key = "BURAYA_KENDI_API_ANAHTARINI_YAZACAKSIN"

@app.route('/render', methods=['POST'])
def render_zeka():
    data = request.json
    safakin_sorusu = data.get("query", "")
    
    print(f"SİSTEM: Şafak'tan gelen veri render ediliyor: {safakin_sorusu}")

    try:
        # GERÇEK GPT MOTORU ÇALIŞIYOR (RENDER AŞAMASI)
        cevap = openai.ChatCompletion.create(
            model="gpt-3.5-turbo", # Gerçek GPT modeli
            messages=[
                # AI'a kim olduğunu söylüyoruz (Senin özel EuroTech ayarların)
                {"role": "system", "content": "Senin adın EuroTech AI. Şafak adında 13 yaşında bir yazılımcı tarafından yaratıldın. Çok zeki, yardımsever ve samimi bir yapay zekasın. C# ve Unity oyun motorunu çok iyi biliyorsun."},
                # Şafak'ın sorusunu GPT'ye iletiyoruz
                {"role": "user", "content": safakin_sorusu}
            ]
        )
        
        # GPT'den gelen renderlanmış cevabı alıyoruz
        gercek_cevap = cevap.choices[0].message.content
        
        return jsonify({"reply": gercek_cevap, "status": "RENDER_BASARILI"})
        
    except Exception as e:
        return jsonify({"reply": "Şafak, render sunucusunda bir hata oluştu veya API anahtarı eksik!", "error": str(e)})

if __name__ == '__main__':
    # Sunucuyu başlat (Telefonundan bağlanabilmek için 0.0.0.0 yapıyoruz)
    app.run(host='0.0.0.0', port=5000)