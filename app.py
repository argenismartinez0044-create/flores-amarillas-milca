from flask import Flask, render_template_string

app = Flask(__name__)

pagina = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Flores amarillas para Milca</title>

<style>

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    background: #030207;
    color: white;
    font-family: 'Segoe UI', cursive;
    overflow-x: hidden;
}

/* PANTALLA INICIAL */

#inicio {
    position: fixed;
    inset: 0;
    background: radial-gradient(circle, #171000, #030207 70%);
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    z-index: 10;
    transition: opacity 1.5s;
}

.flor-inicio {
    font-size: 75px;
    cursor: pointer;
    animation: flotar 2s infinite ease-in-out;
    filter: drop-shadow(0 0 20px gold);
}

#inicio p {
    color: #ffe66b;
    margin-top: 20px;
    font-size: 15px;
    text-align: center;
    padding: 0 20px;
    text-shadow: 0 0 12px gold;
}

#inicio small {
    margin-top: 12px;
    color: #c7a94b;
    font-size: 12px;
}

@keyframes flotar {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-15px); }
}

/* PRESENTACIÓN */

#presentacion {
    display: none;
    min-height: 100vh;
    position: relative;
    overflow: hidden;
    background:
    radial-gradient(ellipse at center, #191000 0%, #08050d 45%, #020106 100%);
    padding: 30px 15px;
    text-align: center;
}

.titulo {
    color: #ffdf62;
    font-size: clamp(25px, 5vw, 45px);
    margin: 25px 0;
    text-shadow: 0 0 15px #ffbb00;
    animation: aparecer 2s ease;
}

.dedicatoria {
    color: #fff1b0;
    font-size: 20px;
    margin-bottom: 30px;
    text-shadow: 0 0 10px #d99b00;
}

/* PLANETA CENTRAL */

.espacio {
    height: 320px;
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
}

.planeta {
    width: 110px;
    height: 110px;
    background: radial-gradient(circle at 35% 30%,
        #33302b, #090909 65%);
    border-radius: 50%;
    position: relative;
    z-index: 2;
    box-shadow: 0 0 35px #ffc400;
}

.anillo {
    position: absolute;
    width: 320px;
    height: 100px;
    border: 22px solid #ffcf20;
    border-left-color: #ffe889;
    border-right-color: #eaa500;
    border-radius: 50%;
    transform: rotate(-8deg);
    box-shadow: 0 0 35px #ffca00,
                inset 0 0 20px #fff000;
    animation: girar 8s linear infinite;
}

@keyframes girar {
    from { transform: rotate(-8deg); }
    to { transform: rotate(352deg); }
}

/* FLORES */

.flor {
    position: absolute;
    font-size: 35px;
    animation: flotar 4s infinite ease-in-out;
    filter: drop-shadow(0 0 10px #ffcc00);
    pointer-events: none;
}

.f1 { top: 10%; left: 8%; }
.f2 { top: 25%; right: 8%; animation-delay: 1s; }
.f3 { top: 60%; left: 15%; animation-delay: 2s; }
.f4 { top: 75%; right: 12%; animation-delay: 1.5s; }
.f5 { top: 5%; right: 30%; animation-delay: 2s; }
.f6 { top: 65%; left: 45%; animation-delay: 1s; }

/* MENSAJES */

.mensajes {
    max-width: 850px;
    margin: auto;
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 20px;
    padding: 20px 10px;
}

.mensaje {
    background: rgba(255, 196, 0, 0.07);
    border: 1px solid rgba(255, 210, 50, 0.35);
    border-radius: 15px;
    padding: 22px;
    color: #ffe9a0;
    font-size: 17px;
    box-shadow: 0 0 15px rgba(255, 190, 0, 0.12);
    animation: aparecer 2s ease;
    transition: transform .3s, background .3s;
}

.mensaje:hover {
    transform: translateY(-8px);
    background: rgba(255, 196, 0, 0.15);
}

.mensaje span {
    display: block;
    font-size: 28px;
    margin-bottom: 10px;
}

.final {
    padding: 45px 15px;
    color: #ffdf62;
    font-size: 22px;
    text-shadow: 0 0 15px gold;
}

@keyframes aparecer {
    from {
        opacity: 0;
        transform: translateY(20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@media(max-width: 500px) {
    .anillo {
        width: 260px;
        height: 80px;
        border-width: 17px;
    }

    .espacio {
        height: 260px;
    }

    .flor {
        font-size: 25px;
    }
}

</style>
</head>

<body>

<!-- PANTALLA DE INICIO -->

<div id="inicio">

    <div class="flor-inicio" onclick="abrirPresentacion()">
        🌻
    </div>

    <p>
        Toca para ver Las flores amarillas
        para Milca Odeilis Delgado D' Martínez
    </p>

    <small>🌼 Una sorpresa especial 🌼</small>

</div>


<!-- CONTENIDO PRINCIPAL -->

<div id="presentacion">

    <h1 class="titulo">
        🌻 Feliz Día de las Flores Amarillas 🌻
    </h1>

    <div class="dedicatoria">
        Para Milca Odeilis Delgado Martínez 
    </div>

    <!-- FLORES DECORATIVAS -->

    <div class="flor f1">🌻</div>
    <div class="flor f2">🌼</div>
    <div class="flor f3">🌻</div>
    <div class="flor f4">🌼</div>
    <div class="flor f5">🌻</div>
    <div class="flor f6">🌼</div>

    <!-- PLANETA CON ANILLOS -->

    <div class="espacio">

        <div class="anillo"></div>
        <div class="planeta"></div>

    </div>


    <!-- MENSAJES -->

    <div class="mensajes">

        <div class="mensaje">
            <span>🌻</span>
            Que nunca te falten motivos
            para sonreír.
        </div>

        <div class="mensaje">
            <span>💛</span>
            Que tu vida siempre esté
            llena de luz y felicidad.
        </div>

        <div class="mensaje">
            <span>🌼</span>
            Así como las flores buscan
            el sol, que siempre encuentres
            cosas bonitas en tu camino.
        </div>

        <div class="mensaje">
            <span>✨</span>
            Que cada día te regale
            nuevas razones para ser feliz.
        </div>

        <div class="mensaje">
            <span>🌻</span>
            Nunca dejes de brillar
            y de ser esa persona especial mi Odeilis.
        </div>

        <div class="mensaje">
            <span>💛</span>
            Hoy las flores amarillas
            son para ti mi Ode.
        </div>

    </div>


    <div class="final">
        🌻 Con mucho cariño, para ti. 💛
        <br><br>
        <span style="font-size:35px;">🌻 🌼 🌻</span>
    </div>

</div>


<script>

function abrirPresentacion() {

    let inicio = document.getElementById("inicio");
    let presentacion = document.getElementById("presentacion");

    inicio.style.opacity = "0";

    setTimeout(function() {

        inicio.style.display = "none";
        presentacion.style.display = "block";

        window.scrollTo(0, 0);

    }, 1500);

}

</script>

</body>
</html>
"""


@app.route("/")
def inicio():
    return render_template_string(pagina)


if __name__ == "__main__":
    app.run(debug=True)