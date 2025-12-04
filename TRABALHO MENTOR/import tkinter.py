import tkinter

tela = tkinter.Tk()
tela.configure(bg="#132929")
tela.title("TESTE")
tela.minsize(700,400)

MENU_G = tkinter.Menu(tela)
SUB_MENU = tkinter.Menu(MENU_G, tearoff=0)
SUB_MENU.add_command(label="P1")
SUB_MENU.add_command(label="P2")

MENU_G.add_cascade(label="Programas", menu=SUB_MENU)
tela.config(menu=MENU_G)
tela.mainloop()