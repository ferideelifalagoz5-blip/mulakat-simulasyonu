from flask import Flask, render_template

app = Flask(__name__)

# Ana sayfayı render eden route
@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    # Geliştirme modunda çalıştır, hataları kolayca gör
    app.run(debug=True)