from flask import Flask, request, render_template_string, redirect, url_for, session
from datetime import datetime

def generar_factura(reserva):
    return {
        "fecha": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "cliente": reserva["nombre"],
        "habitacion": reserva["habitacion"],
        "tipo": reserva["tipo"],
        "dias": reserva["dias"],
        "precio": reserva["precio"],
        "total": reserva["total"]
    }
app = Flask(__name__)

base_style = """
<style>
.btn-volver{
    display:block;
    margin-top:15px;
    color:#8B0D33;
    font-weight:bold;
    text-decoration:none;
}

.btn-volver:hover{
    color:#6D0827;
}
body{
    margin:0;
    font-family:Arial;
    background:#F4ECEE;
    text-align:center;
}

header{
    background:linear-gradient(to bottom,#8B0D33,#6D0827);
    color:white;
    padding:40px;
}

.container{
    width:350px;
    margin:50px auto;
    background:white;
    padding:25px;
    border-radius:20px;
    box-shadow:0px 3px 10px rgba(0,0,0,0.1);
}

input, select{
    width:90%;
    padding:12px;
    margin:10px 0;
    border:1px solid #ccc;
    border-radius:8px;
}

button{
    width:95%;
    padding:12px;
    background:#8B0D33;
    color:white;
    border:none;
    border-radius:8px;
    font-size:16px;
}

button:hover{
    background:#6D0827;
}

a{
    color:#8B0D33;
    text-decoration:none;
    font-weight:bold;
}
</style>
"""
app.secret_key = "hotel_secret_key"

huespedes = []
resultado = None
usuarios = {}


html = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Hotel Hilton</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/flatpickr/dist/flatpickr.min.css">
<script src="https://cdn.jsdelivr.net/npm/flatpickr"></script>
<style>



body{
    margin:0;
    font-family:Arial, sans-serif;
    background:#F4ECEE;
}
.barra-reserva{
    width:90%;
    margin:20px auto;
    background:white;
    border-radius:15px;
    display:flex;
    align-items:center;
    justify-content:space-between;
    padding:15px;
    box-shadow:0px 3px 10px rgba(0,0,0,0.1);
}

.campo{
    display:flex;
    flex-direction:column;
    padding:0 20px;
    border-right:1px solid #ddd;
}

.campo:last-child{
    border-right:none;
}

.campo label{
    font-size:12px;
    color:#777;
    text-transform:uppercase;
    margin-bottom:5px;
}


.campo select{
    border:none;
    font-size:18px;
    outline:none;
}

.btn-tarifas{
    background:#7a5c5c;
    color:white;
    border:none;
    padding:15px 25px;
    border-radius:30px;
    font-size:18px;
    cursor:pointer;
}

.btn-tarifas:hover{
    background:#5f4545;
}
header{
    background:linear-gradient(to bottom,#8B0D33,#6D0827);
    color:white;
    text-align:center;
    padding:40px;
}

header h1{
    font-size:60px;
    margin:0;
}

header p{
    font-size:22px;
}

nav{
    background:#C36A7B;
    text-align:center;
    padding:15px;
}

nav a{
    color:white;
    text-decoration:none;
    font-weight:bold;
    margin:0 30px;
    font-size:20px;
}

.icono-hotel{
    font-size:40px;
    color:#8B0D33;
    margin-bottom:10px;
}

.icono-hotel i{
    color:#8B0D33;
}

.icono{
    color:#8B0D33;
    font-size:22px;
    margin-right:10px;
}

.servicios p{
    font-size:18px;
    margin:15px 0;
}
.bienvenida{
    width:75%;
    margin:20px auto;
    background:white;
    border-radius:20px;
    padding:30px;
    text-align:center;
    box-shadow:0px 3px 10px rgba(0,0,0,0.1);
}

.bienvenida h2{
    color:#8B0D33;
    font-size:38px;
    margin-bottom:15px;
}

.bienvenida p{
    font-size:20px;
    color:#444;
}

.paneles{
    width:80%;
    margin:20px auto;
    display:flex;
    gap:20px;
}

.registro,
.servicios{
    flex:1;
    background:white;
    padding:25px;
    border-radius:20px;
    box-shadow:0px 3px 10px rgba(0,0,0,0.1);
}

input,
select{
    width:95%;
    padding:12px;
    margin:8px 0;
    border:1px solid #ccc;
    border-radius:8px;
    font-size:16px;
    background:white;
    color:#444;
    box-sizing:border-box;
}

button{
    width:100%;
    padding:12px;
    background:#8B0D33;
    color:white;
    border:none;
    border-radius:8px;
    font-size:18px;
}

button:hover{
    background:#6D0827;
}

footer{
    background:#6D0827;
    color:white;
    text-align:center;
    padding:20px;
    margin-top:30px;
}

</style>
</head>

<body>
{% if session.usuario %}
<p style="text-align:center;">
👤 Bienvenido {{ session['usuario'] }} |
<a href="/logout">Cerrar sesión</a>
</p>
{% endif %}

<header>
    <h1>Hotel Hilton</h1>
    <p>¡Lujo, confort y experiencias inolvidables!</p>
</header>

<nav>
    <a href="/"><i class="fas fa-house"></i> Inicio</a>

    <a href="/habitaciones">
        <i class="fas fa-bed"></i> Habitaciones
    </a>

    <a href="/contacto">
        <i class="fas fa-phone"></i> Contacto
    </a>

    <a href="/registro">
        <i class="fas fa-clipboard-list"></i> Registro
    </a>
    <a href="/Iniciar Sesión">Iniciar Sesión</a>
<a href="/registro_usuario">Registro Usuario</a>
</nav>
<div class="barra-reserva">

    <div class="campo">
        <label>Fechas</label>
        <input type="text" id="entrada" placeholder="Entrada">
    </div>

    <div class="campo">
        <label>Salida</label>
        <input type="text" id="salida" placeholder="Salida">
    </div>

    <div class="campo">
        <label>Habitaciones y Huéspedes</label>

        <select>
            <option>1 Habitación, 1 Adulto</option>
            <option>1 Habitación, 2 Adultos</option>
            <option>2 Habitaciones, 4 Adultos</option>
        </select>
    </div>

  <a href="/tarifas">
    <button class="btn-tarifas">
        Ver tarifas
    </button>
</a>

</div>

<div class="bienvenida">

    <div class="icono-hotel">
    <i class="fas fa-hotel"></i>
</div>

    <h2>¡Bienvenidos al Hotel Hilton!</h2>

    <p>
        Disfruta de nuestras habitaciones de lujo,
        atención personalizada y los mejores servicios
        para hacer de tu estadía una experiencia única.
    </p>

</div>

<div class="paneles">

    <div class="registro">
        <h2>Registro de Huéspedes</h2>

        <form method="POST">

    <input type="text" name="nombre" placeholder="Nombre del huésped">

    <input type="number" name="habitacion" placeholder="Habitación">

    <input type="text" id="entrada" name="entrada" placeholder="Fecha de entrada">

    <input type="text" id="salida" name="salida" placeholder="Fecha de salida">

    <select name="tipo_habitacion">
        <option value="simple">Habitación Simple</option>
        <option value="doble">Habitación Doble</option>
        <option value="suite">Suite Premium</option>
    </select>

    <button type="submit">Registrar</button>

</form>

    </div>

   <div class="servicios">

    <h2>Nuestros Servicios</h2>

    <p>
        <i class="fas fa-wifi icono"></i>
        WiFi Gratis
    </p>

    <p>
        <i class="fas fa-square-parking icono"></i>
        Aparcamiento
    </p>

    <p>
        <i class="fas fa-elevator icono"></i>
        Ascensor
    </p>

    <p>
        <i class="fas fa-clock icono"></i>
        Atención 24/7
    </p>

     <p>
    <i class="fas fa-tv icono"></i>
    Tv Smart
</p>

<p>
    <i class="fas fa-bell-concierge icono"></i>
    Servicio a la habitación 24/7
</p>

<p>
    <i class="fas fa-wine-glass icono"></i>
    Minibar incluido
</p>

</div>

</div>

{% if resultado %}
<div class="tarjeta-total">

    <h2>Resumen de la Reserva</h2>

    <p>Tipo de habitación:
       <strong>{{ resultado.tipo }}</strong>
    </p>

    <p>Noches:
       <strong>{{ resultado.dias }}</strong>
    </p>

    <p>Precio por noche:
       <strong>S/. {{ resultado.precio }}</strong>
    </p>

    <div class="precio">
        Total: S/. {{ resultado.total }}
    </div>

</div>

{% endif %}
<footer>
© 2026 Hotel Hilton. Todos los derechos reservados.
</footer>

</body>
<script>

flatpickr("#entrada", {
    dateFormat:"d/m/Y",
    minDate:"today"
});

flatpickr("#salida", {
    dateFormat:"d/m/Y",
    minDate:"today"
});

</script>
"""


@app.route("/habitaciones")
def habitaciones():

    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Habitaciones</title>

        <style>
        body{
            margin:0;
            font-family:Arial;
            background:#F4ECEE;
        }

        header{
            background:linear-gradient(to bottom,#8B0D33,#6D0827);
            color:white;
            text-align:center;
            padding:40px;
        }

        nav{
            background:#C36A7B;
            padding:15px;
            text-align:center;
        }

        nav a{
            color:white;
            text-decoration:none;
            margin:0 20px;
            font-weight:bold;
        }

        .contenedor{
            width:80%;
            margin:30px auto;
        }

        .card{
            background:white;
            padding:20px;
            border-radius:15px;
            margin-bottom:20px;
            box-shadow:0px 3px 10px rgba(0,0,0,0.1);
        }

        h2{
            color:#8B0D33;
        }

        footer{
            background:#6D0827;
            color:white;
            text-align:center;
            padding:20px;
            margin-top:30px;
        }
        </style>
    </head>

    <body>

    <header>
        <h1>Hotel Hilton</h1>
        <p>Nuestras Habitaciones</p>
    </header>

    <nav>
        <a href="/">Inicio</a>
        <a href="/habitaciones">Habitaciones</a>
        <a href="/contacto">Contacto</a>
        <a href="/registro">Registro</a>
    </nav>

    <div class="contenedor">

        <div class="card">
            <h2>Habitación Simple</h2>
            <p>Ideal para una persona.</p>
            <p><strong>S/.150 por noche</strong></p>
        </div>

        <div class="card">
            <h2>Habitación Doble</h2>
            <p>Ideal para parejas.</p>
            <p><strong>S/.250 por noche</strong></p>
        </div>

        <div class="card">
            <h2>Suite Premium</h2>
            <p>Lujo y comodidad total.</p>
            <p><strong>S/.500 por noche</strong></p>
        </div>

    </div>

    <footer>
        © 2026 Hotel Hilton
    </footer>

    </body>
    </html>
    """

@app.route("/contacto")
def contacto():

    return """
    <!DOCTYPE html>
    <html>
   <head>
    <title>Contacto</title>

    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">

    <style>
        body{
            margin:0;
            font-family:Arial;
            background:#F4ECEE;
        }

        header{
            background:linear-gradient(to bottom,#8B0D33,#6D0827);
            color:white;
            text-align:center;
            padding:40px;
        }

        nav{
            background:#C36A7B;
            padding:15px;
            text-align:center;
        }

        nav a{
            color:white;
            text-decoration:none;
            margin:0 20px;
            font-weight:bold;
        }
        .icono-contacto{
    color:#8B0D33;
    font-size:22px;
    margin-right:10px;
}

.contenedor p{
    font-size:18px;
    margin:15px 0;
}

        .contenedor{
            width:70%;
            margin:30px auto;
            background:white;
            padding:30px;
            border-radius:20px;
            text-align:center;
            box-shadow:0px 3px 10px rgba(0,0,0,0.1);
        }

        h2{
            color:#8B0D33;
        }

        footer{
            background:#6D0827;
            color:white;
            text-align:center;
            padding:20px;
            margin-top:30px;
        }
        </style>
    </head>

    <body>

    <header>
        <h1>Hotel Hilton</h1>
        <p>Contáctanos</p>
    </header>

    <nav>
        <a href="/">Inicio</a>
        <a href="/habitaciones">Habitaciones</a>
        <a href="/contacto">Contacto</a>
        <a href="/registro">Registro</a>
    </nav>

    <div class="contenedor">

      <p>
    <i class="fas fa-phone icono-contacto"></i>
    Teléfono: +51 939 332 591
</p>

<p>
    <i class="fas fa-envelope icono-contacto"></i>
    Correo: HotelHilton@gmail.com
</p>

<p>
    <i class="fas fa-location-dot icono-contacto"></i>
    Dirección: HOSTAL HILTON, XXWV+6X4, Orquídeas, San Juan de Lurigancho, Lima - Perú
</p>

<p>
    <i class="fas fa-clock icono-contacto"></i>
    Atención las 24 horas
</p>

    </div>

    <footer>
        © 2026 Hotel Hilton
    </footer>

    </body>
    </html>
    """

@app.route("/registro")
def registro():

    return render_template_string("""

<!DOCTYPE html>
<html>
<head>
<title>Registro de Huéspedes</title>

<style>

body{
    margin:0;
    font-family:Arial;
    background:#F4ECEE;
}

header{
    background:linear-gradient(to bottom,#8B0D33,#6D0827);
    color:white;
    text-align:center;
    padding:40px;
}

nav{
    background:#C36A7B;
    padding:15px;
    text-align:center;
}

nav a{
    color:white;
    text-decoration:none;
    margin:0 20px;
    font-weight:bold;
}

.contenedor{
    width:85%;
    margin:30px auto;
    background:white;
    padding:25px;
    border-radius:20px;
    box-shadow:0px 3px 10px rgba(0,0,0,0.1);
}

h2{
    color:#8B0D33;
    text-align:center;
}

table{
    width:100%;
    border-collapse:collapse;
}

th{
    background:#8B0D33;
    color:white;
    padding:12px;
}

td{
    border:1px solid #ddd;
    padding:10px;
    text-align:center;
}

tr:nth-child(even){
    background:#f9f9f9;
}

footer{
    background:#6D0827;
    color:white;
    text-align:center;
    padding:20px;
    margin-top:30px;
}



.tarjeta-total{
    width:80%;
    margin:25px auto;
    background:white;
    border-radius:20px;
    padding:25px;
    text-align:center;
    box-shadow:0px 4px 15px rgba(0,0,0,0.15);
    border-top:6px solid #8B0D33;
}

.tarjeta-total h2{
    color:#8B0D33;
    margin-bottom:15px;
}

.tarjeta-total .precio{
    font-size:40px;
    font-weight:bold;
    color:#6D0827;
}

</style>
</head>

<body>



<header>
    <h1>Hotel Hilton</h1>
    <p>Registro de habitaciones  </p>
</header>

<nav>
    <a href="/"><i class="fas fa-house"></i> Inicio</a>

    <a href="/habitaciones">
        <i class="fas fa-bed"></i> Habitaciones
    </a>

    <a href="/contacto">
        <i class="fas fa-phone"></i> Contacto
    </a>

    <a href="/registro">
        <i class="fas fa-clipboard-list"></i> Registro
    </a>

    <a href="/tarifas">
        <i class="fas fa-money-bill"></i> Tarifas
    </a>
</nav>

<div class="contenedor">

    <h2>Lista de Huéspedes Registrados</h2>

    <table>

        <tr>
           <th>Nombre</th>
           <th>Habitación</th>
           <th>Entrada</th>
           <th>Salida</th>
           <th>Tipo</th>
           <th>Días</th>
           <th>Precio</th>
           <th>Total</th>
        </tr>

        {% for h in huespedes %}
<tr>
    <td>{{ h.nombre }}</td>
    <td>{{ h.habitacion }}</td>
    <td>{{ h.entrada }}</td>
    <td>{{ h.salida }}</td>
    <td>{{ h.tipo }}</td>
    <td>{{ h.dias }}</td>
    <td>S/. {{ h.precio }}</td>
    <td>S/. {{ h.total }}</td>

    <td>
        <a href="/factura/{{ loop.index0 }}">
            🧾 Ver Factura
        </a>
    </td>

</tr>
{% endfor %}
    </table>

</div>

{% if resultado %}

<div class="tarjeta-total">

    <h2>Resumen de la Reserva</h2>

    <p>
        Tipo de habitación:
        <strong>{{ resultado.tipo }}</strong>
    </p>

    <p>
        Noches:
        <strong>{{ resultado.dias }}</strong>
    </p>

    <p>
        Precio por noche:
        <strong>S/. {{ resultado.precio }}</strong>
    </p>

    <div class="precio">
        Total: S/. {{ resultado.total }}
    </div>

</div>

{% endif %}
<footer>
    © 2026 Hotel Hilton
</footer>

</body>
</html>

""", huespedes=huespedes)
@app.route("/registro_usuario", methods=["GET", "POST"])
def registro_usuario():

    if request.method == "POST":
        usuario = request.form["usuario"]
        password = request.form["password"]

        if usuario in usuarios:
            return render_template_string(base_style + """
            <header><h1>Error ❌</h1></header>
            <div class="container">
                <p>El usuario ya existe</p>
                <a href="/registro_usuario">Volver</a>
            </div>
            """)

        usuarios[usuario] = password
        return redirect("/Iniciar Sesión")

    return render_template_string(base_style + """
    <header>
        <h1>Hotel Hilton</h1>
        <p>Registro de Usuario</p>
    </header>

    <div class="container">
        <form method="POST">
            <input name="usuario" placeholder="Usuario" required>
            <input name="password" type="password" placeholder="Contraseña" required>
            <button>Registrar</button>
            <a href="/" class="btn-volver">⬅ Volver al inicio</a>
        </form>

        <p>¿Ya tienes cuenta? <a href="/Iniciar Sesión">Inicia sesión</a></p>
    </div>
    """)
@app.route("/Iniciar Sesión", methods=["GET", "POST"])
def IniciarSesión():

    if request.method == "POST":
        u = request.form["usuario"]
        p = request.form["password"]

        if u in usuarios and usuarios[u] == p:
            session["usuario"] = u
            return redirect("/")

        return render_template_string(base_style + """
        <header><h1>Error Iniciar Sesión ❌</h1></header>
        <div class="container">
            <p>Usuario o contraseña incorrectos</p>
            <a href="/Iniciar Sesión">Volver</a>
        </div>
        """)

    return render_template_string(base_style + """
    <header>
        <h1>Hotel Hilton</h1>
        <p>Iniciar Sesión</p>
    </header>

    <div class="container">
        <form method="POST">
            <input name="usuario" placeholder="Usuario" required>
            <input name="password" type="password" placeholder="Contraseña" required>
            <button>Entrar</button>
            <a href="/" class="btn-volver">⬅ Volver al inicio</a>
        </form>

        <p>¿No tienes cuenta? <a href="/registro_usuario">Regístrate</a></p>
    </div>
    """)
@app.route("/logout")
def logout():
    session.pop("usuario", None)
    return redirect("/")

@app.route("/factura/<int:id>")
def factura(id):
    reserva = huespedes[id]

    return render_template_string("""
    <html>
    <head>
    <style>
        body{
            font-family:Arial;
            background:#F4ECEE;
            text-align:center;
        }

        .factura{
            width:400px;
            margin:50px auto;
            background:white;
            padding:25px;
            border-radius:20px;
            box-shadow:0px 3px 10px rgba(0,0,0,0.2);
        }

        h1{
            color:#8B0D33;
        }

        .total{
            font-size:30px;
            font-weight:bold;
            color:#6D0827;
        }
    </style>
    </head>

    <body>

    <div class="factura">

        <h1>Hotel Hilton</h1>

        <p><b>Fecha:</b> {{ r.factura.fecha }}</p>
        <p><b>Cliente:</b> {{ r.factura.cliente }}</p>
        <p><b>Habitación:</b> {{ r.factura.habitacion }}</p>
        <p><b>Tipo:</b> {{ r.factura.tipo }}</p>
        <p><b>Días:</b> {{ r.factura.dias }}</p>
        <p><b>Precio:</b> S/. {{ r.factura.precio }}</p>

        <div class="total">
            TOTAL: S/. {{ r.factura.total }}
        </div>
        <br>
        <a href="/" style="
        background:#8B0D33;
        color:white;
        padding:12px 20px;
        border-radius:10px;
        text-decoration:none;
        display:inline-block;
        margin-top:15px;">
        ⬅ Volver al inicio
        </a>

    </div>

    </body>
    </html>
    """, r=reserva)
@app.route("/tarifas")
def tarifas():

    habitaciones = [
    {
        "nombre": "Habitación Económica",
        "precio": 100,
        "descripcion": "Ideal para viajeros individuales."
    },
    {
        "nombre": "Habitación Simple",
        "precio": 150,
        "descripcion": "Cama individual, TV y WiFi."
    },
    {
        "nombre": "Habitación Doble",
        "precio": 250,
        "descripcion": "Perfecta para parejas."
    },
    {
        "nombre": "Habitación Familiar",
        "precio": 350,
        "descripcion": "Capacidad para 4 personas."
    },
    {
        "nombre": "Suite Junior",
        "precio": 450,
        "descripcion": "Mayor espacio y comodidad."
    },
    {
        "nombre": "Suite Premium",
        "precio": 500,
        "descripcion": "Vista panorámica y minibar."
    },
    {
        "nombre": "Suite Presidencial",
        "precio": 900,
        "descripcion": "Máximo lujo y atención exclusiva."
    }
]

    # 🔥 ordenar por precio (MENOR a MAYOR)
    habitaciones = sorted(habitaciones, key=lambda x: x["precio"])
    return render_template_string(base_style + """
<header>
    <h1>Hotel Hilton</h1>
    <p>Tarifas de Habitaciones</p>
</header>

<div class="container">
 <a href="/" class="btn-volver">
        ⬅ Volver al inicio
    </a>

        {% for h in habitaciones %}
<div style="
    background:white;
    padding:20px;
    margin:15px;
    border-radius:15px;
    box-shadow:0 3px 10px rgba(0,0,0,0.1);
">
    <h2>{{ h.nombre }}</h2>

    <p>{{ h.descripcion }}</p>

    <h3 style="color:#8B0D33;">
        Desde S/. {{ h.precio }}
    </h3>

    <button>Reservar Ahora</button>
</div>
{% endfor %}

    </div>
    """, habitaciones=habitaciones)

@app.route("/", methods=["GET", "POST"])
def index():
    global resultado

    resultado = None

    if request.method == "POST":

        nombre = request.form["nombre"]
        habitacion = request.form["habitacion"]
        entrada = request.form["entrada"]
        salida = request.form["salida"]
        tipo = request.form["tipo_habitacion"]

        fecha_entrada = datetime.strptime(entrada, "%d/%m/%Y")
        fecha_salida = datetime.strptime(salida, "%d/%m/%Y")

        dias = (fecha_salida - fecha_entrada).days

        if dias <= 0:
            return "❌ Error: fechas inválidas"

        if tipo == "simple":
            precio = 150
        elif tipo == "doble":
            precio = 250
        else:
            precio = 500

        total = dias * precio

        resultado = {
            "tipo": tipo,
            "dias": dias,
            "precio": precio,
            "total": total
        }
        factura = generar_factura({
    "nombre": nombre,
    "habitacion": habitacion,
    "tipo": tipo,
    "dias": dias,
    "precio": precio,
    "total": total
})

        huespedes.append({
    "nombre": nombre,
    "habitacion": habitacion,
    "entrada": entrada,
    "salida": salida,
    "tipo": tipo,
    "dias": dias,
    "precio": precio,
    "total": total,
    "factura": factura
})

        return redirect("/")  

    return render_template_string(html, huespedes=huespedes, resultado=resultado)
  
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
