from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, Usuario, Datos

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///basedatos.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = 'clave_secreta'

db.init_app(app)

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['usuario']
        password = request.form['clave']
        user = Usuario.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            session['usuario'] = username
            return redirect(url_for('formulario'))
        else:
            return render_template('index.html', error="Credenciales incorrectas")
    return render_template('index.html')


@app.route('/logout')
def logout():
    session.pop('usuario', None)
    return redirect(url_for('login'))


@app.route('/formulario', methods=['GET', 'POST'])
def formulario():
    if 'usuario' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        marca = request.form['marca'].strip()
        modelo = request.form['modelo'].strip()
        errores = []

        try:
            anio = int(request.form['anio'])
            precio = float(request.form['precio'])
        except ValueError:
            errores.append("El año y el precio deben ser numéricos válidos.")
            dato = Datos(marca=marca, modelo=modelo, anio=0, precio=0, combustible=request.form.get('combustible', ''))
            return render_template('formulario.html', errores=errores, dato=dato)

        combustible = request.form['combustible']

        if not marca or not modelo:
            errores.append("Marca y modelo son obligatorios.")
        if anio < 1900 or anio > 2100:
            errores.append("El año ingresado no es válido.")
        if precio < 0:
            errores.append("El precio no puede ser negativo.")
        if not combustible:
            errores.append("Debe seleccionar un tipo de combustible.")

        if errores:
            dato = Datos(marca=marca, modelo=modelo, anio=anio, precio=precio, combustible=combustible)
            return render_template('formulario.html', errores=errores, dato=dato)

        nuevo = Datos(marca=marca, modelo=modelo, anio=anio, precio=precio, combustible=combustible)
        db.session.add(nuevo)
        db.session.commit()
        return redirect(url_for('listado'))


    return render_template('formulario.html', errores=None, dato=None)




@app.route('/listado')
def listado():
    if 'usuario' not in session:
        return redirect(url_for('login'))
    datos = Datos.query.all()
    return render_template('listado.html', datos=datos)



@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    if 'usuario' not in session:
        return redirect(url_for('login'))
    dato = Datos.query.get_or_404(id)
    if request.method == 'POST':
        dato.marca = request.form['marca']
        dato.modelo = request.form['modelo']
        dato.anio = int(request.form['anio'])
        dato.precio = float(request.form['precio'])
        dato.combustible = request.form['combustible']
        db.session.commit()
        return redirect(url_for('listado'))
    return render_template('formulario.html', dato=dato)


@app.route('/eliminar/<int:id>')
def eliminar(id):
    if 'usuario' not in session:
        return redirect(url_for('login'))
    dato = Datos.query.get_or_404(id)
    db.session.delete(dato)
    db.session.commit()
    return redirect(url_for('listado'))



@app.route('/acerca')
def acerca():
    return render_template('acerca.html')



if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        if not Usuario.query.filter_by(username='politecnico').first():
            nuevo = Usuario(username='politecnico', password=generate_password_hash('malvinas'))
            db.session.add(nuevo)


        if not Usuario.query.filter_by(username='franco').first():
            usuario_franco = Usuario(username='franco', password=generate_password_hash('autos123'))
            db.session.add(usuario_franco)

        db.session.commit()

    app.run(debug=True)
