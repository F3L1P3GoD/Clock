"""
=======================================================
  TALLER - DESARROLLO DE UN RELOJ CON PYTHON
  Estructuras de Datos - Universidad Cooperativa
  Docente: Jhonatan Andres Mideros Narvaez
=======================================================
  Librerias usadas: tkinter, math, datetime
  (todas incluidas en Python, no se instala nada)
=======================================================
"""

import tkinter as tk
import math
import datetime


# ═══════════════════════════════════════════════════
#   LISTA CIRCULAR DOBLE  (estructura vista en clase)
# ═══════════════════════════════════════════════════

class Nodo:
    def __init__(self, dato):
        self.dato      = dato
        self.siguiente = None
        self.prev      = None


class ListaCircularDoble:
    def __init__(self):
        self.cabeza = None

    def insertar_al_final(self, dato):
        nuevo = Nodo(dato)
        if self.cabeza is None:
            self.cabeza          = nuevo
            nuevo.siguiente      = nuevo
            nuevo.prev           = nuevo
        else:
            ultimo               = self.cabeza.prev
            ultimo.siguiente     = nuevo
            nuevo.prev           = ultimo
            nuevo.siguiente      = self.cabeza
            self.cabeza.prev     = nuevo

    def obtener_todo(self):
        items = []
        if self.cabeza is None:
            return items
        actual = self.cabeza
        while True:
            items.append(actual.dato)
            actual = actual.siguiente
            if actual is self.cabeza:
                break
        return items


# Historial de alarmas guardado en Lista Circular Doble
historial = ListaCircularDoble()


# ═══════════════════════════════════════════════════
#   APLICACION RELOJ
# ═══════════════════════════════════════════════════

class RelojApp:

    # ─── colores ────────────────────────────────────
    BG         = "#0d1117"
    CARA       = "#161b22"
    BORDE      = "#58a6ff"
    HORA_M     = "#ff7b72"
    MIN_M      = "#ffffff"
    SEG_M      = "#f0c000"
    CENTRO     = "#58a6ff"
    MARCA_H    = "#58a6ff"
    MARCA_M    = "#30363d"
    NUM_COL    = "#c9d1d9"
    DIG_COL    = "#58a6ff"
    FECHA_COL  = "#8b949e"
    PANEL_BG   = "#161b22"
    BTN_ON     = "#238636"
    BTN_OFF    = "#b62324"
    BTN_HIS    = "#1f6feb"
    ALARMA_COL = "#f0c000"

    def __init__(self, root):
        self.root = root
        self.root.title("Reloj - Estructuras de Datos")
        self.root.configure(bg=self.BG)
        self.root.resizable(False, False)

        # Estado alarma
        self.alarma_activa    = False
        self.alarma_disparada = False
        self.alarma_h         = tk.StringVar(value="00")
        self.alarma_m         = tk.StringVar(value="00")

        self._construir_ui()
        self._tick()

    # ─── construir interfaz ─────────────────────────
    def _construir_ui(self):

        # ── Encabezado ──────────────────────────────
        tk.Label(
            self.root,
            text="RELOJ PYTHON",
            font=("Consolas", 20, "bold"),
            bg=self.BG, fg=self.BORDE
        ).pack(pady=(18, 2))

        tk.Label(
            self.root,
            text="Estructuras de Datos  ·  Lista Circular Doble",
            font=("Consolas", 9),
            bg=self.BG, fg=self.FECHA_COL
        ).pack()

        # ── Canvas del reloj ────────────────────────
        self.canvas = tk.Canvas(
            self.root,
            width=340, height=340,
            bg=self.BG,
            highlightthickness=0
        )
        self.canvas.pack(pady=14)

        # ── Hora digital ────────────────────────────
        self.lbl_digital = tk.Label(
            self.root,
            text="00:00:00",
            font=("Consolas", 36, "bold"),
            bg=self.BG, fg=self.DIG_COL
        )
        self.lbl_digital.pack()

        self.lbl_fecha = tk.Label(
            self.root,
            text="",
            font=("Consolas", 11),
            bg=self.BG, fg=self.FECHA_COL
        )
        self.lbl_fecha.pack(pady=(3, 14))

        # ── Panel alarma ────────────────────────────
        panel = tk.Frame(self.root, bg=self.PANEL_BG, bd=0)
        panel.pack(fill="x", padx=30, pady=(0, 6))

        tk.Label(
            panel,
            text="  ALARMA",
            font=("Consolas", 11, "bold"),
            bg=self.PANEL_BG, fg=self.ALARMA_COL
        ).grid(row=0, column=0, columnspan=6, sticky="w", pady=(10, 6))

        # Spinboxes hora y minuto
        estilos = dict(
            font=("Consolas", 14),
            justify="center",
            bg="#21262d", fg="white",
            buttonbackground="#21262d",
            relief="flat", bd=0,
            width=3
        )

        tk.Label(panel, text="HH", bg=self.PANEL_BG,
                 fg=self.FECHA_COL, font=("Consolas", 9)).grid(row=1, column=0, padx=(10,2))

        self.spin_h = tk.Spinbox(
            panel, from_=0, to=23,
            textvariable=self.alarma_h,
            format="%02.0f", **estilos
        )
        self.spin_h.grid(row=1, column=1, padx=2)

        tk.Label(panel, text=":", bg=self.PANEL_BG,
                 fg="white", font=("Consolas", 16, "bold")).grid(row=1, column=2)

        tk.Label(panel, text="MM", bg=self.PANEL_BG,
                 fg=self.FECHA_COL, font=("Consolas", 9)).grid(row=1, column=3, padx=(2,2))

        self.spin_m = tk.Spinbox(
            panel, from_=0, to=59,
            textvariable=self.alarma_m,
            format="%02.0f", **estilos
        )
        self.spin_m.grid(row=1, column=4, padx=(2, 10), pady=(0, 10))

        # ── Botones ─────────────────────────────────
        frame_btn = tk.Frame(self.root, bg=self.BG)
        frame_btn.pack(pady=4)

        self.btn_alarma = tk.Button(
            frame_btn,
            text="  Activar Alarma  ",
            font=("Consolas", 10, "bold"),
            bg=self.BTN_ON, fg="white",
            activebackground="#2ea043",
            relief="flat", bd=0,
            padx=10, pady=6,
            cursor="hand2",
            command=self._toggle_alarma
        )
        self.btn_alarma.pack(side="left", padx=6)

        tk.Button(
            frame_btn,
            text="  Ver Historial  ",
            font=("Consolas", 10, "bold"),
            bg=self.BTN_HIS, fg="white",
            activebackground="#388bfd",
            relief="flat", bd=0,
            padx=10, pady=6,
            cursor="hand2",
            command=self._ver_historial
        ).pack(side="left", padx=6)

        # Estado de la alarma
        self.lbl_estado = tk.Label(
            self.root,
            text="Alarma  OFF",
            font=("Consolas", 10),
            bg=self.BG, fg=self.FECHA_COL
        )
        self.lbl_estado.pack(pady=(6, 16))

    # ─── dibujar el reloj ───────────────────────────
    def _dibujar(self, h, m, s):
        c  = self.canvas
        cx = cy = 170
        R  = 140

        c.delete("all")

        # Sombra exterior
        c.create_oval(
            cx - R - 4, cy - R - 4,
            cx + R + 4, cy + R + 4,
            fill="", outline="#1f6feb", width=1
        )

        # Cara del reloj
        c.create_oval(
            cx - R, cy - R, cx + R, cy + R,
            fill=self.CARA, outline=self.BORDE, width=3
        )

        # Marcas de minutos (60 marcas finas)
        for i in range(60):
            ang  = math.radians(i * 6 - 90)
            r1   = R - 6
            r2   = R - 13 if i % 5 == 0 else R - 10
            col  = self.MARCA_H if i % 5 == 0 else self.MARCA_M
            ancho = 2 if i % 5 == 0 else 1
            c.create_line(
                cx + r1 * math.cos(ang), cy + r1 * math.sin(ang),
                cx + r2 * math.cos(ang), cy + r2 * math.sin(ang),
                fill=col, width=ancho
            )

        # Números 1-12
        for i in range(1, 13):
            ang = math.radians(i * 30 - 90)
            xn  = cx + (R - 28) * math.cos(ang)
            yn  = cy + (R - 28) * math.sin(ang)
            c.create_text(
                xn, yn, text=str(i),
                font=("Consolas", 11, "bold"),
                fill=self.NUM_COL
            )

        # ── Manecilla HORAS ──────────────────────────
        ang_h = math.radians((h % 12) * 30 + m * 0.5 + s * (0.5 / 60) - 90)
        self._manecilla(c, cx, cy, ang_h, R * 0.48, self.HORA_M, 7)

        # ── Manecilla MINUTOS ────────────────────────
        ang_m = math.radians(m * 6 + s * 0.1 - 90)
        self._manecilla(c, cx, cy, ang_m, R * 0.70, self.MIN_M, 4)

        # ── Manecilla SEGUNDOS ───────────────────────
        ang_s = math.radians(s * 6 - 90)
        # cola
        xc = cx - (R * 0.18) * math.cos(ang_s)
        yc = cy - (R * 0.18) * math.sin(ang_s)
        xp = cx + (R * 0.82) * math.cos(ang_s)
        yp = cy + (R * 0.82) * math.sin(ang_s)
        c.create_line(xc, yc, xp, yp,
                      fill=self.SEG_M, width=2, capstyle="round")

        # Centro
        c.create_oval(cx - 9, cy - 9, cx + 9, cy + 9,
                      fill=self.CENTRO, outline=self.BG, width=2)
        c.create_oval(cx - 4, cy - 4, cx + 4, cy + 4,
                      fill=self.SEG_M)

    def _manecilla(self, c, cx, cy, ang, largo, color, grosor):
        xp = cx + largo * math.cos(ang)
        yp = cy + largo * math.sin(ang)
        xc = cx - (largo * 0.15) * math.cos(ang)
        yc = cy - (largo * 0.15) * math.sin(ang)
        c.create_line(xc, yc, xp, yp,
                      fill=color, width=grosor, capstyle="round")

    # ─── tick cada 1 segundo ────────────────────────
    def _tick(self):
        ahora = datetime.datetime.now()
        h = ahora.hour
        m = ahora.minute
        s = ahora.second

        # Dibujar reloj analógico
        self._dibujar(h, m, s)

        # Hora digital
        self.lbl_digital.config(
            text=f"{h:02d}:{m:02d}:{s:02d}"
        )

        # Fecha en español
        DIAS   = ["Lunes","Martes","Miércoles","Jueves",
                  "Viernes","Sábado","Domingo"]
        MESES  = ["Enero","Febrero","Marzo","Abril","Mayo","Junio",
                  "Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"]
        self.lbl_fecha.config(
            text=f"{DIAS[ahora.weekday()]}  {ahora.day} de "
                 f"{MESES[ahora.month-1]} de {ahora.year}"
        )

        # Verificar alarma
        if self.alarma_activa and not self.alarma_disparada:
            try:
                ah = int(self.alarma_h.get())
                am = int(self.alarma_m.get())
                if h == ah and m == am and s == 0:
                    self.alarma_disparada = True
                    registro = f"{ah:02d}:{am:02d}  —  {ahora.strftime('%d/%m/%Y')}"
                    historial.insertar_al_final(registro)
                    # Popup de alarma
                    ventana_alarma = tk.Toplevel(self.root)
                    ventana_alarma.title("ALARMA")
                    ventana_alarma.configure(bg="#161b22")
                    ventana_alarma.resizable(False, False)
                    tk.Label(
                        ventana_alarma,
                        text=f"\n  ¡ALARMA!  {ah:02d}:{am:02d}  \n",
                        font=("Consolas", 18, "bold"),
                        bg="#161b22", fg="#f0c000"
                    ).pack(padx=30, pady=10)
                    tk.Button(
                        ventana_alarma, text="  Cerrar  ",
                        font=("Consolas", 11),
                        bg="#238636", fg="white", relief="flat",
                        command=ventana_alarma.destroy
                    ).pack(pady=(0, 20))
                    self._toggle_alarma()
            except ValueError:
                pass

        self.root.after(1000, self._tick)

    # ─── acciones de botones ────────────────────────
    def _toggle_alarma(self):
        self.alarma_activa    = not self.alarma_activa
        self.alarma_disparada = False
        if self.alarma_activa:
            try:
                ah = int(self.alarma_h.get())
                am = int(self.alarma_m.get())
                self.btn_alarma.config(
                    text="  Desactivar Alarma  ", bg=self.BTN_OFF
                )
                self.lbl_estado.config(
                    text=f"Alarma  ON  →  {ah:02d}:{am:02d}",
                    fg=self.ALARMA_COL
                )
            except ValueError:
                self.alarma_activa = False
                self.lbl_estado.config(
                    text="Hora inválida", fg="#ff7b72"
                )
        else:
            self.btn_alarma.config(
                text="  Activar Alarma  ", bg=self.BTN_ON
            )
            self.lbl_estado.config(
                text="Alarma  OFF", fg=self.FECHA_COL
            )

    def _ver_historial(self):
        registros = historial.obtener_todo()

        ven = tk.Toplevel(self.root)
        ven.title("Historial de Alarmas")
        ven.configure(bg="#161b22")
        ven.resizable(False, False)

        tk.Label(
            ven,
            text="Historial de Alarmas",
            font=("Consolas", 13, "bold"),
            bg="#161b22", fg=self.BORDE
        ).pack(pady=(16, 4))

        tk.Label(
            ven,
            text="(Almacenado en Lista Circular Doble)",
            font=("Consolas", 9),
            bg="#161b22", fg=self.FECHA_COL
        ).pack()

        frame_lista = tk.Frame(ven, bg="#161b22")
        frame_lista.pack(padx=24, pady=14)

        if not registros:
            tk.Label(
                frame_lista,
                text="\n  Sin alarmas registradas aún.  \n",
                font=("Consolas", 11),
                bg="#161b22", fg=self.FECHA_COL
            ).pack()
        else:
            for i, r in enumerate(registros, 1):
                tk.Label(
                    frame_lista,
                    text=f"  {i:02d}.  {r}  ",
                    font=("Consolas", 11),
                    bg="#21262d", fg="white",
                    anchor="w"
                ).pack(fill="x", pady=2, padx=4)

        tk.Button(
            ven, text="  Cerrar  ",
            font=("Consolas", 10),
            bg=self.BTN_HIS, fg="white",
            relief="flat", pady=5,
            command=ven.destroy
        ).pack(pady=(0, 16))


# ═══════════════════════════════════════════════════
#   MAIN
# ═══════════════════════════════════════════════════

if __name__ == "__main__":
    ventana = tk.Tk()
    app = RelojApp(ventana)
    ventana.mainloop()
