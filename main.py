import os
import tkinter

# Получаем данные о сетях
networks = os.popen('netsh wlan show networks').read()
print(networks) # ONLY FOR DEBBUGING AND DEVELOPERS, DONT FOR USERS!!!

window = tkinter.Tk()
window.title("Dad of Wi-Fi")

try:
    window.iconbitmap("icon.ico")
except:
    pass

labelgolova = tkinter.Label(window, text="Dad of Wi-Fi", font=("Arial", 12, "bold"))
label2 = tkinter.Label(window, text="Все найденные Wi-Fi вокруг вас:")
labelgolova.pack()
label2.pack()




frame = tkinter.Frame(window)
frame.pack(padx=10, pady=10, fill="both", expand=True)


scrollbar = tkinter.Scrollbar(frame)
scrollbar.pack(side="right", fill="y")


listofwifi = tkinter.Text(frame, font="{Segoe UI}", bg="black", fg="white", 
                          yscrollcommand=scrollbar.set, height=15, width=60)
listofwifi.pack(side="left", fill="both", expand=True)


scrollbar.config(command=listofwifi.yview)


listofwifi.insert("1.0", networks)
listofwifi.config(state="disabled") 

window.mainloop()
