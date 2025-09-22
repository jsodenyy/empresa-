from flask import Flask, render_template, request, redirect, url_for, flash
import pandas as pd

app = Flask(__name__)
app.secret_key = "inventario123"  # Necesario para usar flash messages

# Archivo Excel
EXCEL_FILE = "productos.xlsx"

# Función para cargar datos
def cargar_datos():
    return pd.read_excel(EXCEL_FILE)

# Función para guardar datos
def guardar_datos(df):
    df.to_excel(EXCEL_FILE, index=False)

@app.route("/", methods=["GET", "POST"])
def index():
    mensaje = None
    producto = None
    df = cargar_datos()

    if request.method == "POST":
        codigo = request.form.get("codigo", "").strip()
        if codigo == "":
            mensaje = "Ingrese un código."
        else:
            resultado = df[df["codigo"].astype(str) == str(codigo)]
            if not resultado.empty:
                row = resultado.iloc[0]
                producto = {
                    "codigo": row.get("codigo", ""),
                    "nombre": row.get("nombre", ""),
                    "maquina": row.get("maquina", ""),
                    "stock": int(row.get("stock", 0))
                }
            else:
                mensaje = f"Producto con código '{codigo}' no encontrado."

    # Primeras filas para mostrar en la página
    df_head = df.head(8)

    return render_template("index.html", producto=producto, mensaje=mensaje, df_head=df_head)

@app.route("/descontar", methods=["POST"])
def descontar():
    codigo = request.form.get("codigo", "").strip()
    try:
        cantidad = int(request.form.get("cantidad", "0"))
    except ValueError:
        flash("Cantidad inválida.", "error")
        return redirect(url_for("index"))

    if cantidad <= 0:
        flash("La cantidad debe ser mayor a 0.", "error")
        return redirect(url_for("index"))

    df = cargar_datos()
    resultado = df[df["codigo"].astype(str) == str(codigo)]

    if not resultado.empty:
        idx = resultado.index[0]
        stock_actual = int(df.at[idx, "stock"])

        if stock_actual >= cantidad:
            df.at[idx, "stock"] = stock_actual - cantidad
            guardar_datos(df)
            flash(f"Se descontaron {cantidad} unidades del producto {codigo}.", "success")
        else:
            flash("No hay suficiente stock disponible.", "error")
    else:
        flash(f"Producto con código '{codigo}' no encontrado.", "error")

    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
