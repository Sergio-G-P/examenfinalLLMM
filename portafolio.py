import json
from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "clave_secreta"

def cargar_datos():
    with open("portafolio.json", "r") as f:
        return json.load(f)

def guardar_datos(datos):
    with open("portafolio.json", "w") as f:
        json.dump(datos, f, indent=4)

@app.route("/")
def inicio():
    datos = cargar_datos()
    return render_template("portafolio.html", contenido=datos, admin=session.get("admin"))

# LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():
    datos = cargar_datos()

    if request.method == "POST":
        user = request.form["usuario"]
        pwd = request.form["password"]

        if user == datos["admin"]["usuario"] and pwd == datos["admin"]["password"]:
            session["admin"] = True
            return redirect("/")
    
    return render_template("login.html")

# LOGOUT
@app.route("/logout")
def logout():
    session.pop("admin", None)
    return redirect("/")

# PANEL ADMIN
@app.route("/admin")
def admin():
    if not session.get("admin"):
        return redirect("/")
    
    datos = cargar_datos()
    return render_template("admin.html", contenido=datos)

# AÑADIR PROYECTO
@app.route("/add", methods=["POST"])
def add():
    if not session.get("admin"):
        return redirect("/")
    
    datos = cargar_datos()

    nuevo = {
        "proyecto_titulo": request.form["titulo"],
        "resumen": request.form["resumen"]
    }

    datos["proyectos"].append(nuevo)
    guardar_datos(datos)

    return redirect("/admin")

# ELIMINAR PROYECTO
@app.route("/delete/<int:index>")
def delete(index):
    if not session.get("admin"):
        return redirect("/")
    
    datos = cargar_datos()
    datos["proyectos"].pop(index)
    guardar_datos(datos)

    return redirect("/admin")

if __name__ == "__main__":
    app.run(debug=True)
