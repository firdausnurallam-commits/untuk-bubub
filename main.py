from flask import Flask
import os

app = Flask(__name__)

# HTML template yang sama seperti asli (tidak diubah)
html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=no">
    <title>Untuk Anisa Tersayang</title>
    <style>
        body {
            font-family: 'Arial', sans-serif;
            background: linear-gradient(to bottom, #ffe6f0, #fff5f5);
            color: #d63384;
            margin: 0;
            padding: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            overflow-x: hidden;
        }
        .container {
            text-align: center;
            width: 90%;
            max-width: 400px; /* Lebih kecil untuk mobile */
            padding: 15px;
            background: rgba(255, 255, 255, 0.95);
            border-radius: 10px;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
            animation: fadeIn 1s ease-in;
            margin: 10px;
        }
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(-10px); }
            to { opacity: 1; transform: translateY(0); }
        }
        .hearts {
            font-size: 1.5em; /* Lebih kecil untuk mobile */
            margin-bottom: 15px;
            animation: float 3s ease-in-out infinite;
        }
        @keyframes float {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-5px); }
        }
        h1 {
            font-size: 1.5em; /* Sesuaikan ukuran untuk mobile */
            color: #e91e63;
            margin: 10px 0;
        }
        h2 {
            font-size: 1.2em;
            color: #e91e63;
            margin: 10px 0;
        }
        p {
            font-size: 1em; /* Lebih kecil untuk readability di mobile */
            line-height: 1.5;
            margin: 15px 0;
        }
        button {
            background: linear-gradient(45deg, #ff69b4, #ffb6c1);
            color: white;
            border: none;
            padding: 12px 25px; /* Lebih besar untuk touch */
            border-radius: 20px;
            font-size: 1em;
            cursor: pointer;
            transition: transform 0.2s, box-shadow 0.2s;
            margin: 8px;
            width: 80%; /* Lebar penuh untuk mobile */
            max-width: 200px;
        }
        button:hover, button:active {
            transform: scale(1.05);
            box-shadow: 0 2px 6px rgba(0, 0, 0, 0.2);
        }
        .hidden {
            display: none;
        }
        .reveal-btn {
            animation: pulse 2s infinite;
        }
        @keyframes pulse {
            0% { box-shadow: 0 0 0 0 rgba(255, 105, 180, 0.7); }
            70% { box-shadow: 0 0 0 8px rgba(255, 105, 180, 0); }
            100% { box-shadow: 0 0 0 0 rgba(255, 105, 180, 0); }
        }
        /* Media query untuk layar sangat kecil */
        @media (max-width: 480px) {
            .container {
                width: 95%;
                padding: 10px;
            }
            h1 {
                font-size: 1.3em;
            }
            h2 {
                font-size: 1.1em;
            }
            p {
                font-size: 0.9em;
            }
            button {
                padding: 10px 20px;
                font-size: 0.9em;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div id="start-screen">
            <h1>Untuk Anisa Tersayang 💖</h1>
            <p>pencet untuk mulai pesan misterius.</p>
            <button id="start-btn">Mulai</button>
        </div>

        <div id="greeting" class="hidden">
            <div class="hearts">
                <span>❤️</span><span>💕</span><span>❤️</span><span>💕</span><span>❤️</span>
            </div>
            <div id="message-1">
                <h2 id="message-title">perasaan serius pesan misterius</h2>
                <p id="message-text">Hp Xiaomi, kartu Tri. Cocok ga sih kalau kita jadi Xiaomi is Tri? sinyalku mungkin 4G, tapi hatiku 4U, xixixixi

🌹 SaLam sANtun & Bah4g1a s3lalu😍🥰 kiw kiw cewe cakep🧚🏻‍♀️💋💕 </p>
                <button id="next-btn-1" class="reveal-btn">Lanjutkan</button>
            </div>

            <div id="message-2" class="hidden">
                <p>Indonesia punya lebih dari 700 bahasa dan punya sekitar 120.000 kosakata, tapi pas liat kamu aku malah ga bisa berkata kata 💋💕</p>
                <button id="next-btn-2" class="reveal-btn">Lanjutkan</button>
            </div>

            <div id="message-3" class="hidden">
                <p>Gitar ku petik, bass ku betot, kiw cantik, apakah kamu termasuk 7 keajaiban dunia on the spot? aku ga bermaksd genit, tp kecantikan mu melebihi limit 🌹💋🥰💕😘💘😍</p>
                <button id="next-btn-3" class="reveal-btn">Selesai</button>
            </div>

            <div id="final-message" class="hidden">
                <p>Love you bububku anisa 💕</p>
            </div>
        </div>
    </div>

    <script>
        document.addEventListener('DOMContentLoaded', function() {
            const startBtn = document.getElementById('start-btn');
            const startScreen = document.getElementById('start-screen');
            const greeting = document.getElementById('greeting');
            const message1 = document.getElementById('message-1');
            const nextBtn1 = document.getElementById('next-btn-1');
            const message2 = document.getElementById('message-2');
            const nextBtn2 = document.getElementById('next-btn-2');
            const message3 = document.getElementById('message-3');
            const nextBtn3 = document.getElementById('next-btn-3');
            const finalMessage = document.getElementById('final-message');

            startBtn.addEventListener('click', function() {
                startScreen.classList.add('hidden');
                greeting.classList.remove('hidden');
            });

            nextBtn1.addEventListener('click', function() {
                message1.classList.add('hidden');
                message2.classList.remove('hidden');
            });

            nextBtn2.addEventListener('click', function() {
                message2.classList.add('hidden');
                message3.classList.remove('hidden');
            });

            nextBtn3.addEventListener('click', function() {
                message3.classList.add('hidden');
                finalMessage.classList.remove('hidden');
            });
        });
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return html_content

if __name__ == "__main__":
    # Port dinamis untuk Render (default 5000 jika tidak ada env var)
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)