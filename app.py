# Importación de módulos
from os import getenv
from dotenv import load_dotenv
from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient
from my_forms import AnimalForm, RegisterForm, LoginForm
from bson.objectid import ObjectId
from flask import redirect
from flask import flash
from flask import session
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps


# /////////// LEER VARIABLES DE ENTORNO ///////////
# Cargar las variables de entorno que existan en el fichero .env
load_dotenv()

# /////////// MONGO ///////////
# Se conecta al servidor Mongo y permite realizar operaciones CRUD con BBDD y Colecciones
cliente = MongoClient(getenv("MONGO_URI"))

# Comprobamos si ya existe la BBDD ZOOLOGICO, si no existe la creamos
if "zoologico" not in cliente.list_database_names():
    # Selecciona la BBDD llamada ZOOLOGICO, si no existe la crea
    db = cliente.zoologico

    # Selecciona la COLECCIÓN llamada ANIMALES, si no existe la crea
    tabla = db.animales

    # Insertamos un documento reminder para crear la colección
    tabla.insert_one({
        "nombre": "Ejemplo",
        "especie": "Animal de prueba"
    })
else:
    db = cliente.zoologico
    tabla = db.animales


# Creamos una nueva colección de usuarios para el login
usuarios = db.usuarios


# /////////// MONGO ///////////

# /////////// API FLASK ///////////
# Creación de una instancia de la clase Flask, sirve para iniciar el servidor
app = Flask(__name__)

#Clave secreta, sino WTForms no funciona
app.config['SECRET_KEY'] = getenv("SECRET_KEY")

# DECORADOR PARA PROTEGER RUTAS
# Verifica que el usuario tenga sesión iniciada antes de permitir el acceso.
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "user" not in session:
            flash("Debes iniciar sesión para acceder a esta página", "danger")
            return redirect('/login')
        return f(*args, **kwargs)
    return decorated_function

# Definición de los endpoints usando decoradores
# RUTA INICIO
@app.route('/', methods=['GET'])
def home():
    # Hacemos un conteo de los animales para mejorar el diseño del inicio
    total_animales = tabla.count_documents({})
    # Mostramos estadísticas por especie
    mamiferos = tabla.count_documents({"tipo": "mamifero"})
    aves = tabla.count_documents({"tipo": "ave"})
    reptiles = tabla.count_documents({"tipo": "reptil"})
    peces = tabla.count_documents({"tipo": "pez"})
    # Renderiza la página de inicio
    return render_template("inicio.html",
                           total=total_animales,
                           mamiferos=mamiferos,
                           aves=aves,
                           reptiles=reptiles,
                           peces=peces)

# RUTA FORMULARIO AÑADIR ANIMAL
@app.route('/add', methods=['GET', 'POST'])
@login_required
def add_animal():
    
    form = AnimalForm()

    if form.validate_on_submit():
        nuevo_animal = {
            "nombre": form.nombre.data,
            "especie": form.especie.data,
            "edad": form.edad.data,
            "tipo": form.tipo.data
        }

        tabla.insert_one(nuevo_animal)

        flash("Animal añadido correctamente" , "success")
        return redirect('/list')

    return render_template("add.html", form=form)

# RUTA LISTAR ANIMALES
@app.route('/list', methods=['GET'])
def list_animals():
    # Obtener todos los animales de la colección
    animales_db = tabla.find()

    # Renderizar la plantilla con los datos
    return render_template("read.html", animales=animales_db)

# RUTA BORRAR ANIMALES
@app.route('/delete/<id>', methods=['GET', 'POST'])
@login_required
def delete_animal(id):
    animal = tabla.find_one({"_id": ObjectId(id)})

    if request.method == 'POST':
        tabla.delete_one({"_id": ObjectId(id)})

        flash("Animal eliminado correctamente" , "danger")
        return redirect('/list')

    return render_template("remove.html", animal=animal)

# RUTA EDITAR ANIMALES
@app.route('/update/<id>', methods=['GET', 'POST'])
@login_required
def update_animal(id):

    animal = tabla.find_one({"_id": ObjectId(id)})

    form = AnimalForm(data=animal)

    if form.validate_on_submit():

        tabla.update_one(
            {"_id": ObjectId(id)},
            {"$set": {
                "nombre": form.nombre.data,
                "especie": form.especie.data,
                "edad": form.edad.data,
                "tipo": form.tipo.data
            }}
        )

        flash("Animal actualizado correctamente" , "info")
        return redirect('/list')

    return render_template("update.html", form=form)

# RUTA REGISTRO DE USUARIO
# Gestiona el alta de nuevos usuarios.
# Comprueba si el usuario ya existe y almacena la contraseña cifrada en MongoDB.
@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()

    if form.validate_on_submit():

        usuario_existente = usuarios.find_one({"username": form.username.data})

        if usuario_existente:
            flash("El usuario ya existe", "danger")
            return redirect('/register')

        usuarios.insert_one({
            "username": form.username.data,
            "password": generate_password_hash(form.password.data)
        })

        flash("Usuario registrado correctamente", "success")
        return redirect('/login')

    return render_template("register.html", form=form)

# RUTA LOGIN DE USUARIO
# Permite iniciar sesión comprobando las credenciales contra la base de datos.
@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()

    if form.validate_on_submit():

        usuario = usuarios.find_one({"username": form.username.data})

        if usuario and check_password_hash(usuario["password"], form.password.data):
            session["user"] = usuario["username"]
            flash("Sesión iniciada correctamente", "success")
            return redirect('/')

        flash("Credenciales incorrectas", "danger")

    return render_template("login.html", form=form)

# RUTA LOGOUT
# Cierra la sesión del usuario eliminando la variable de sesión.
@app.route('/logout')
def logout():
    session.pop("user", None)
    flash("Sesión cerrada correctamente", "info")
    return redirect('/')



# Definición del bloque IfName, para controlar la ejecución del módulo principal
if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)