import tkinter as tk, requests
a = tk.Tk()
a.title("Weather")
a.geometry("400x500")

e = tk.Entry(a); e.insert(0,""); e.pack()
t = tk.Label(a, text="Weather shows here"); t.pack()
def go():
    try:
        c = e.get()
        g = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={c}").json()

        lat = g["results"][0]["latitude"]
        lon = g["results"][0]["longitude"]
        w = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&hourly=temperature_2m,weather_code").json()
        txt = c+"\n\n"

        for i in range(24):
            temp = w["hourly"]["temperature_2m"][i]
            code = w["hourly"]["weather_code"][i]
            cond = "Clear" if code==0 else "Cloudy" if code<3 else "Rain" if code<60 else "Storm"
            txt += f"{i}: {temp}°C | {cond}\n"
        t.config(text=txt)
    except Exception as ex:
        t.config(text=f"Error: {ex}")
tk.Button(a, text="Get", command=go).pack()

a.mainloop()