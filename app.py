from flask import Flask, render_template

app = Flask(__name__)

# Дані про товари (поки що просто список)
products_list = [
    {"name": "Корм для котів", "price": "250 грн", "image": "https://images.prom.ua/4730722359_w640_h640_korm-dlya-sterilizovannyh.jpg"},
    {"name": "Іграшка-мишка", "price": "80 грн", "image": "https://images.prom.ua/3932269209_w640_h640_interaktivnaya-igrushka-dlya.jpg"},
    {"name": "Дряпка для котів", "price": "400 грн", "image": "https://images.prom.ua/3676882249_w640_h640_kogtetochka-drapak-dlya.jpg"},
]

@app.route('/')
def home():
    """Головна сторінка"""
    return render_template('index.html')

@app.route('/about')
def about():
    """Сторінка 'Про нас'"""
    return render_template('about.html')

@app.route('/products')
def products():
    """Сторінка з товарами"""
    return render_template('products.html', products=products_list)

if __name__ == '__main__':
    app.run(debug=True)