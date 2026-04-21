from flask import Flask, render_template


app = Flask(_name_)

@app.route('/')

def index():
    lista=['La guitarra','Para no verte mas','Balada para un gordo']
    return render_template('lista.html', titulo='canciones',musicas=listas)