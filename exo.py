import tkinter as tk

# Fonction de conversion Fahrenheit -> Celsius
def fahrenheit_to_celsius():
    fahrenheit = float(ent_temperature.get())
    celsius = (fahrenheit - 32) * 5 / 9
    lbl_result["text"] = f"{round(celsius, 2)} \N{DEGREE CELSIUS}"

# Création de la fenêtre
window = tk.Tk()
window.title("Convertisseur de température")
window.resizable(width=False, height=False)

# Cadre contenant le champ de saisie
frm_entry = tk.Frame(master=window)

# Champ de saisie
ent_temperature = tk.Entry(master=frm_entry, width=10)

# Étiquette Fahrenheit
lbl_temp = tk.Label(master=frm_entry, text="\N{DEGREE FAHRENHEIT}")

# Placement des widgets dans le Frame
ent_temperature.grid(row=0, column=0, sticky="e")
lbl_temp.grid(row=0, column=1, sticky="w")

# Bouton de conversion
btn_convert = tk.Button(
    master=window,
    text="\N{RIGHTWARDS BLACK ARROW}",
    command=fahrenheit_to_celsius
)

# Étiquette du résultat
lbl_result = tk.Label(master=window, text="\N{DEGREE CELSIUS}")

# Placement des widgets dans la fenêtre
frm_entry.grid(row=0, column=0, padx=10)
btn_convert.grid(row=0, column=1, pady=10)
lbl_result.grid(row=0, column=2, padx=10)

# Lancement de l'application
window.mainloop()