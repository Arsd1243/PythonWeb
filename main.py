from flask import Flask, render_template, url_for, request, session
import random

app = Flask(__name__)
app.secret_key = "cualquier_cadena_larga_y_secreta" 
videos = ["Primer_edit.mp4", "Segundo_edit.mp4", "Tercer_edit.mp4", "Cuarto_edit.mp4","Quinto_edit.mp4"]
facts_list = [
    "La mayoría de las personas que sufren adicción tecnológica experimentan un fuerte estrés cuando se encuentran fuera del área de cobertura de la red o no pueden utilizar sus dispositivos.",
    "Según un estudio realizado en 2018, más del 50% de las personas de entre 18 y 34 años se consideran dependientes de sus smartphones.",
    "El estudio de la dependencia tecnológica es una de las áreas más relevantes de la investigación científica moderna.",
    "Según un estudio de 2019, más del 60% de las personas responden a mensajes de trabajo en sus smartphones en los 15 minutos siguientes a salir del trabajo.",
    "Una forma de combatir la dependencia tecnológica es buscar actividades que aporten placer y mejoren el estado de ánimo",
    "Elon Musk afirma que las redes sociales están diseñadas para mantenernos dentro de la plataforma, para que pasemos el mayor tiempo posible viendo contenidos",
    "Elon Musk también aboga por la regulación de las redes sociales y la protección de los datos personales de los usuarios. Afirma que las redes sociales recopilan una enorme cantidad de información sobre nosotros, que luego puede utilizarse para manipular nuestros pensamientos y comportamientos",
    "Las redes sociales tienen aspectos positivos y negativos, y debemos ser conscientes de ambos cuando utilicemos estas plataformas"
]
adivinanzas = [
    {"pregunta": "Blanca por dentro, verde por fuera. Si quieres que te lo diga, espera.", "respuesta": "pera"},
    {"pregunta": "Cuanto más grande es, menos se ve.", "respuesta": "oscuridad"},
    {"pregunta": "Agua pasa por mi casa, cate por mi corazón.", "respuesta": "aguacate"},
    {"pregunta": "Oro parece, plata no es. Quien no lo adivine bien tonto es.", "respuesta": "platano"},
    {"pregunta": "Lleva años en el mar y aún no sabe nadar.", "respuesta": "arena"},
    {"pregunta": "Tiene agujas pero no sabe coser.", "respuesta": "reloj"},
    {"pregunta": "Tengo hojas pero no soy árbol.", "respuesta": "libro"},
    {"pregunta": "Vuelo sin alas, lloro sin ojos.", "respuesta": "nube"},
    {"pregunta": "Tiene dientes pero no muerde.", "respuesta": "peine"},
    {"pregunta": "Mientras más lavo, más sucia me pongo.", "respuesta": "agua"},
    {"pregunta": "Cae al agua y no se moja.", "respuesta": "sombra"},
    {"pregunta": "Sube y baja pero siempre está en el mismo lugar.", "respuesta": "escalera"},
    {"pregunta": "Blanca es, la gallina lo pone, frita se come.", "respuesta": "huevo"},
    {"pregunta": "Pasa por el sol y no se quema.", "respuesta": "sombra"},
    {"pregunta": "Va por el aire sin alas y silba sin boca.", "respuesta": "viento"},
    {"pregunta": "Cuatro patas tiene y no puede andar.", "respuesta": "mesa"},
    {"pregunta": "Siempre va en la tierra pero nunca se ensucia.", "respuesta": "carretera"},
    {"pregunta": "Es tuyo pero lo usan más los demás que tú.", "respuesta": "nombre"},
    {"pregunta": "No es cama, pero duerme un señor.", "respuesta": "camaron"},
    {"pregunta": "Si me nombras, desaparezco.", "respuesta": "silencio"}
]

@app.route("/")
def home():
    
    return '<h1>¡Hola!, En esta página puedes aprender sobre algunos problemas de las dependencias tecnológicas.         </h1><a href="/random_fact">¡Ver un dato aleatorio!</a>'
@app.route("/saludo/<nombre>/")
def saludo(nombre=str):
    return f"<h1>Bienvenido {nombre}!</h1>"
@app.route("/random_fact")
def random_list():
    return f'<p>{random.choice(facts_list)}</p>'
@app.route("/suma/<int:num1>/<int:num2>/") 
def suma(num1, num2):
    return f'<h1>La suma de {num1} + {num2} es {num1+num2} </h1>'
@app.route("/cara-o-cruz")
def cara_o_cruz():
    values = ["Cara", "Cruz"]
    return f"<h1> Salió {random.choice(values)}"
@app.route("/generate_password/<int:n1>")
def random_password(n1):
    chars = "$%&()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ^_abcdefghijklmnopqrstuvwxyz|~"
    password = []
    for i in range(n1):
        password.append(random.choice(chars))
    return f"Tu contraseña es {''.join(password)}"
@app.route("/chess")
def hom():
    video = random.choice(videos)
    return render_template("index.html", video=video)


@app.route("/juego", methods=["GET", "POST"])
def juego():

    # Si es la primera vez → generar adivinanza
    if "actual" not in session:
        session["actual"] = random.choice(adivinanzas)

    mensaje = None
    solucion = None

    if request.method == "POST":
        r = request.form["respuesta"].strip().lower()
        correcta = session["actual"]["respuesta"].lower()

        if r == correcta:
            mensaje = "¡Correcto!"
            # Pasar automáticamente a la siguiente
            session["actual"] = random.choice(adivinanzas)
        else:
            mensaje = "Sigue intentando..."
            solucion = "La respuesta era: " + correcta

    return render_template(
        "adivinanza.html",
        pregunta=session["actual"]["pregunta"],
        mensaje=mensaje,
        solucion=solucion
    )


if __name__ == "__main__":
    app.run(debug=True)
app.run(debug=True)