import time
import tkinter as tk

def abrir_calculadora():
    ventana = tk.Tk()
    ventana.title("Calculadora")
    ventana.resizable(False, False)
    ventana.configure(bg="#1e1e1e")

    pantalla = tk.Entry(
        ventana,
        font=("Helvetica", 24),
        bg="#2d2d2d",
        fg="white",
        bd=0,
        justify="right"
    )
    pantalla.grid(row=0, column=0, columnspan=4, padx=10, pady=15, ipady=10, sticky="nsew")

    def presionar(valor):
        pantalla.insert(tk.END, str(valor))

    def limpiar():
        pantalla.delete(0, tk.END)

    def calcular():
        try:
            resultado = eval(pantalla.get())
            pantalla.delete(0, tk.END)
            pantalla.insert(0, str(resultado))
        except Exception:
            pantalla.delete(0, tk.END)
            pantalla.insert(0, "Error")

    botones = [
        ("C", 1, 0, limpiar, "#d9534f"),
        ("/", 1, 3, lambda: presionar("/"), "#f0ad4e"),
        ("7", 2, 0, lambda: presionar("7"), "#3a3a3a"),
        ("8", 2, 1, lambda: presionar("8"), "#3a3a3a"),
        ("9", 2, 2, lambda: presionar("9"), "#3a3a3a"),
        ("*", 2, 3, lambda: presionar("*"), "#f0ad4e"),
        ("4", 3, 0, lambda: presionar("4"), "#3a3a3a"),
        ("5", 3, 1, lambda: presionar("5"), "#3a3a3a"),
        ("6", 3, 2, lambda: presionar("6"), "#3a3a3a"),
        ("-", 3, 3, lambda: presionar("-"), "#f0ad4e"),
        ("1", 4, 0, lambda: presionar("1"), "#3a3a3a"),
        ("2", 4, 1, lambda: presionar("2"), "#3a3a3a"),
        ("3", 4, 2, lambda: presionar("3"), "#3a3a3a"),
        ("+", 4, 3, lambda: presionar("+"), "#f0ad4e"),
        ("0", 5, 0, lambda: presionar("0"), "#3a3a3a"),
        (".", 5, 2, lambda: presionar("."), "#3a3a3a"),
        ("=", 5, 3, calcular, "#5cb85c"),
    ]

    for texto, fila, col, accion, color in botones:
        ancho = 2 if texto in ("C", "0") else 1
        tk.Button(
            ventana,
            text=texto,
            font=("Helvetica", 18),
            bg=color,
            fg="white",
            bd=0,
            width=5 * ancho,
            height=2,
            command=accion
        ).grid(row=fila, column=col, columnspan=ancho, padx=3, pady=3, sticky="nsew")

    ventana.mainloop()

def main():
    while True:
        print("\n//Menu Principal//")
        print("1. Calculadora")
        print("2. Salir")

        Opcion = input("Ingrese una opción: ")

        if Opcion == "1":
            print("Abriendo calculadora...")
            abrir_calculadora()
        elif Opcion == "2":
            print("Saliendo del programa...")
            time.sleep(1)
            exit()
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()