from flask import Flask, render_template, request, session

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ejercicio1", methods=["GET","POST"])
def ejercicio1():
    if request.method == "POST":
        for campo in ['nombre', 'edad', 'cantidad']:
            if request.form[campo] == '':
                return render_template('ejercicio1.html', resultado = f'El campo {campo} no puede estar vacio' ) 
                
            
        nombre = request.form["nombre"]
        edad = int(request.form["edad"])
        cantidad = int(request.form["cantidad"])
        precio = 9000
        precio_total = cantidad * precio

        if edad <= 0 or cantidad <= 0:
            return render_template('ejercicio1.html', resultado='Edad y cantidad deben ser mayores a 0')

        if edad >= 18 and edad <= 30:
            descuento = round(cantidad * precio  * 0.15, 0)
        elif edad > 30:
            descuento = round(cantidad * precio * 0.25, 0)
        else:
            descuento = 0

        precio_total_fmt = f"{precio_total:,.0f}".replace(",", ".")
        descuento_fmt = f"{descuento:,.0f}".replace(",", ".")
        total_pagar_fmt = f"{round(precio_total - descuento, 0):,.0f}".replace(",", ".")
            
        return render_template("ejercicio1.html",
            nombre=nombre,
            precio_total=precio_total_fmt,
            descuento=descuento_fmt,
            total_pagar=total_pagar_fmt,
            tipo="exito"
        )   
    
    return render_template("ejercicio1.html")

@app.route("/ejercicio2", methods=["GET","POST"])
def ejercicio2():
    if request.method == "POST":
        for campo in ['nombre', 'password']:
            if request.form[campo] == '':
                return render_template('ejercicio2.html', resultado = f'El campo {campo} no puede estar vacio' ) 
        
        nombre = request.form["nombre"]
        password = request.form["password"]
        if nombre == 'juan' and password == 'admin':
            return render_template("ejercicio2.html", resultado = f"Bienvenido Administrador {nombre}", tipo="exito")
        elif nombre == 'pepe' and password == 'user':
            return render_template("ejercicio2.html", resultado = f"Bienvenido Usuario {nombre}", tipo="exito")
        else:
            return render_template("ejercicio2.html", resultado = f"Usuario o contraseña incorrecta")
    return render_template("ejercicio2.html")

if __name__ == "__main__":
    app.run(debug=True)