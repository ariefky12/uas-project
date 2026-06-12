from flask import Flask, render_template, request, redirect, url_for
import os

app = Flask(__name__)
application = app  # Wajib untuk Procfile dosen

@app.route('/')
def login_page():
    return render_template('login.html')

# JALUR MENUJU HALAMAN KLONINGAN INDIVIDU
@app.route('/login/google')
def google_page():
    return render_template('google.html')

@app.route('/login/facebook')
def facebook_page():
    return render_template('facebook.html')

@app.route('/login/instagram')
def instagram_page():
    return render_template('instagram.html')

# PROSES AKHIR: Menerima input acak dari medsos mana pun, lalu buang datanya dan ke Dashboard
@app.route('/login-process', methods=['POST'])
def login_process():
    platform = request.form.get('platform', 'Umum')
    username = request.form.get('username', 'Pengguna')
    
    # Password sengaja diabaikan/tidak diambil demi privasi
    return redirect(url_for('dashboard_page', user=username, via=platform))

@app.route('/dashboard')
def dashboard_page():
    username = request.args.get('user', 'Pengguna')
    platform = request.args.get('via', 'Umum')
    return render_template('dashboard.html', username=username, platform=platform)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)