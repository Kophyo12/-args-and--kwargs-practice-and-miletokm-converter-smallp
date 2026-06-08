import tkinter as tk

window = tk.Tk()
window.title("Miles to Km Converter")
window.config(padx=20,pady=20)

def miles_to_kilo():
    miles = float(miles_input.get())
    km = miles * 1.609
    kilo_result_label.config(text=f"{km}")


miles_input = tk.Entry(width=7)
miles_input.grid(row=0,column=1)

miles_label = tk.Label(text="miles ")
miles_label.grid(row=0,column=2)

is_equal_to = tk.Label(text="is equal to")
is_equal_to.grid(row=1,column=0)

kilo_result_label = tk.Label(text="0")
kilo_result_label.grid(row=1,column=1)


kilo_label = tk.Label(text="km")
kilo_label.grid(row=1,column=2)


calculate_button = tk.Button(text="Calculate", command=miles_to_kilo)
calculate_button.grid(row=2,column=1)





window.mainloop()