from flask import Flask, render_template, request, redirect, url_for

from funciones import obtener_inventario, actualizar_stock, restar_stock, agregar_elemento, obtener_equipos, obtener_resumen_estados

app = Flask(__name__)

@app.route('/')
def mostrar_inventario():
    inventario_data = obtener_inventario()
    return render_template('index.html', inventario=inventario_data)


@app.route('/equipos', methods=['GET'])
def mostrar_equipos():
    equipos = obtener_equipos()
    resumen_estados = obtener_resumen_estados()
    print(equipos)
    return render_template('equipos.html', equipos=equipos, resumen=resumen_estados)

@app.route('/sumar_stock', methods=['GET', 'POST'],endpoint='sumar_stock')
def sumar_stock():
    if request.method == 'POST':
        producto = request.form['producto'].strip().upper()
        cantidad = int(request.form['cantidad'])
        actualizar_stock(producto, cantidad)
        return redirect(url_for('mostrar_inventario'))
    else:
        productos = [item[0] for item in obtener_inventario()]
        return render_template('sumar_stock.html', productos=productos)

@app.route('/restar_stock', methods=['GET', 'POST'], endpoint='restar_stock')
def restar_stock_view():
    if request.method == 'POST':
        producto = request.form['producto'].strip().upper()
        cantidad = int(request.form['cantidad'])
        restar_stock(producto, cantidad)
        return redirect(url_for('mostrar_inventario'))
    else:
        productos = [item[0] for item in obtener_inventario()]
        return render_template('restar_stock.html', productos=productos)



@app.route('/agregar_elemento', methods=['GET', 'POST'], endpoint='agregar_elemento')
def agregar_elemento_view():
    if request.method == 'POST':
        producto = request.form['producto'].strip().upper()
        cantidad = int(request.form['cantidad'])
        agregar_elemento(producto, cantidad)
        return redirect(url_for('mostrar_inventario'))
    else:
        return render_template('agregar_elemento.html')


if __name__ == '__main__':
    app.run(debug=True)
