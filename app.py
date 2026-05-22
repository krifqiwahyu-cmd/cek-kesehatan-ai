# =========================================
# app.py
# WEBSITE CEK KESEHATAN BERBASIS AI
# =========================================

from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# =========================================
# API GOOGLE CUSTOM SEARCH
# =========================================

API_KEY = "AIzaSyAr_wYvdMNgIIRqVyPrWKE-tM2Gh4TF21w"
CX = "95d2a33c6297645f7"

# =========================================
# HITUNG IMT
# =========================================

def hitung_imt(berat, tinggi):

    tinggi_m = tinggi / 100

    imt = berat / (tinggi_m ** 2)

    return round(imt, 2)

# =========================================
# KATEGORI IMT
# =========================================

def kategori_imt(imt):

    if imt < 18.5:
        return "Kurus"

    elif 18.5 <= imt < 25:
        return "Normal"

    else:
        return "Gemuk"

# =========================================
# AI HEALTH ASSISTANT
# =========================================

def ai_health(kategori, olahraga, keluhan):

    query = f"""
    saran kesehatan remaja
    kategori {kategori}
    olahraga {olahraga}
    keluhan {keluhan}
    """

    url = f"https://www.googleapis.com/customsearch/v1?q={query}&key={API_KEY}&cx={CX}"

    try:

        response = requests.get(url)

        data = response.json()

        if "items" in data:

            hasil_singkat = ""

            # AMBIL 3 HASIL GOOGLE
            for item in data["items"][:3]:

                snippet = item["snippet"]

                # HAPUS ENTER & TITIK BERLEBIH
                snippet = snippet.replace("\n", " ")
                snippet = snippet.replace("...", "")

                # POTONG HASIL
                potong = snippet[:180]

                # JADI PARAGRAF
                hasil_singkat += potong + ". "

            return hasil_singkat

        else:

            return "AI tidak menemukan jawaban."

    except:

        return "Terjadi kesalahan saat mengambil data dari Google API."

# =========================================
# ROUTE
# =========================================

@app.route("/", methods=["GET", "POST"])

def index():

    hasil = None

    if request.method == "POST":

        nama = request.form["nama"]

        umur = int(request.form["umur"])

        tinggi = float(request.form["tinggi"])

        berat = float(request.form["berat"])

        olahraga = request.form["olahraga"]

        keluhan = request.form["keluhan"]

        # HITUNG IMT
        imt = hitung_imt(berat, tinggi)

        # KATEGORI
        kategori = kategori_imt(imt)

        # AI
        saran_ai = ai_health(
            kategori,
            olahraga,
            keluhan
        )

        hasil = {

            "nama": nama,
            "umur": umur,
            "imt": imt,
            "kategori": kategori,
            "olahraga": olahraga,
            "keluhan": keluhan,
            "saran_ai": saran_ai
        }

    return render_template(
        "index.html",
        hasil=hasil
    )

# =========================================
# RUN APP
# =========================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )