import tkinter as tk
from tkinter import messagebox

class Participante:
    def __init__(self,nombre,institucion):
        self.nombre = nombre
        self.institucion = institucion

    def MostrarInfo(self):
        return f"Nombre {self.nombre}, Institucion: {self.institucion}"

class BandaEscolar(Participante):
    CategoriasValidas = ["Primaria" , "Basico" , "Diversificado"]
    Criterios = ["Ritmo", "Uniformidad" , "Coreografia" , "Alineacion" , "Puntualidad"]

    def __init__(self,nombre,institucion,categoria):
        super().__init__(nombre,institucion)
        self._Categoria = None
        self._Puntajes = {}
        self.ConfCategoria(categoria)

    def ConfCategoria(self,categoria):
        if categoria not in BandaEscolar.CategoriasValidas:
            raise ValueError(f"Categoria invalida: {categoria}")
        self._Categoria = categoria

    def RegistrarPuntajes(self,puntajes):
        if set(puntajes.keys()) != set(BandaEscolar.Criterios):
            raise ValueError("Criterios incompletos")
        for criterio, valor in puntajes.items():
            if not (0<= valor <=10):
                raise ValueError(f"Puntaje invalido en {criterio}: {valor}")
        self._Puntajes = puntajes

    def Total(self):
        return(self._Puntajes.values()) if self._Puntajes else 0

    def promedio(self):
        return self.Total / len(BandaEscolar.Criterios) if self._Puntajes else 0

    def MostrarInfo(self):
        info = super().MostrarInfo()
        info += f", Categoria: {self._Categoria}"
        if self._Puntajes:
            info += f", Total: {self.Total()}"
        return info



class Concurso:
    def __init__(self,nombre,fecha):
        self.nombre = nombre
        self.fecha = fecha
        self.bandas = []

    def InscribirBanda(self,banda):
        if any(x.nombre == banda.nombre for x in self.bandas):
            raise ValueError(f"Ya existe una banda con el  nombre {banda.nombre}")
        self.bandas.append(banda)

    def RegistrarEvaluacion(self,nombre_banda, puntajes):
        banda = next((x for x in self.bandas if x.nombre == nombre_banda), None)
        if not banda:
            raise ValueError(f"No se encontro la banda {nombre_banda}")
        banda.RegistrarPuntajes(puntajes)

    def ListaDeBandas(self):
        for x in self.bandas:
            print(x.MostrarInfo())

    def Ranking(self):
        return sorted(
            self.bandas,
            key = lambda  x: [x.Total] + [x._Puntajes[i] for i in BandaEscolar.Criterios] if x._Puntajes else [0]*6,
            reverse=True
        )

class ConcursoBandasApp:
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Concurso de Bandas - Quetzaltenango")
        self.ventana.geometry("1366x768")

        self.Concurso = Concurso("Concurso de Bandas - 15 de Septiembre", "2025-09-15")

        self.menu()

        tk.Label(
            self.ventana,
            text="Sistema de Inscripción y Evaluación de Bandas Escolares\nConcurso 14 de Septiembre - Quetzaltenango",
            font=("Arial", 12, "bold"),
            justify="center"
        ).pack(pady=50)

        self.ventana.mainloop()

    def menu(self):
        barra = tk.Menu(self.ventana)
        opciones = tk.Menu(barra, tearoff=0)
        opciones.add_command(label="Inscribir Banda", command=self.inscribir_banda)
        opciones.add_command(label="Registrar Evaluación", command=self.registrar_evaluacion)
        opciones.add_command(label="Listar Bandas", command=self.listar_bandas)
        opciones.add_command(label="Ver Ranking", command=self.ver_ranking)
        opciones.add_separator()
        opciones.add_command(label="Salir", command=self.ventana.quit)
        barra.add_cascade(label="Opciones", menu=opciones)
        self.ventana.config(menu=barra)

    def inscribir_banda(self):
        ventana = tk.Toplevel(self.ventana)
        ventana.title("Inscribir Banda")

        tk.Label(ventana, text="Nombre de la Banda:").pack()
        entrada_nombre = tk.Entry(ventana)
        entrada_nombre.pack()

        tk.Label(ventana, text="Institución:").pack()
        entrada_institucion = tk.Entry(ventana)
        entrada_institucion.pack()

        tk.Label(ventana, text="Categoría (Primaria/Básico/Diversificado):").pack()
        entrada_categoria = tk.Entry(ventana)
        entrada_categoria.pack()

        def guardar():
            try:
                banda = BandaEscolar(
                    entrada_nombre.get(),
                    entrada_institucion.get(),
                    entrada_categoria.get()
                )
                self.Concurso.InscribirBanda(banda)
                messagebox.showinfo("Éxito", "Banda inscrita correctamente")
                ventana.destroy()
            except ValueError as e:
                messagebox.showerror("Error", str(e))

        tk.Button(ventana, text="Guardar", command=guardar).pack(pady=10)

    def registrar_evaluacion(self):
        ventana = tk.Toplevel(self.ventana)
        ventana.title("Registrar Evaluación")

        tk.Label(ventana, text="Nombre de la Banda:").pack()
        entrada_nombre = tk.Entry(ventana)
        entrada_nombre.pack()

        entradas_criterios = {}
        for criterio in BandaEscolar.Criterios:
            tk.Label(ventana, text=f"{criterio.capitalize()}:").pack()
            entradas_criterios[criterio] = tk.Entry(ventana)
            entradas_criterios[criterio].pack()

        def guardar_puntaje():
            try:
                puntajes = {c: int(entradas_criterios[c].get()) for c in BandaEscolar.Criterios}
                self.Concurso.RegistrarEvaluacion(entrada_nombre.get(), puntajes)
                messagebox.showinfo("Éxito", "Evaluación registrada correctamente")
                ventana.destroy()
            except ValueError as e:
                messagebox.showerror("Error", str(e))

        tk.Button(ventana, text="Guardar Evaluación", command=guardar_puntaje).pack(pady=10)

    def listar_bandas(self):
        ventana = tk.Toplevel(self.ventana)
        ventana.title("Listado de Bandas")

        texto = tk.Text(ventana, width=80, height=20)
        texto.pack()

        for i in self.Concurso.bandas:
            texto.insert
            pass

    def ver_ranking(self):
        ventana = tk.Toplevel(self.ventana)
        ventana.title("Ranking Final")

        texto = tk.Text(ventana, width=80, height=20)
        texto.pack()

        ranking = self.Concurso.Ranking()
        pass



if __name__ == "__main__":
    ConcursoBandasApp()
