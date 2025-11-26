import webview
import threading
import http.server
import socketserver
import sys
import os

# Define a porta do servidor interno
PORT = 23948 

# Garante que o script encontre o index.html e skills.txt mesmo quando virar EXE
if getattr(sys, 'frozen', False):
    os.chdir(os.path.dirname(sys.executable))
else:
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

def start_server():
    """Inicia um servidor local silencioso em segundo plano"""
    # Redireciona logs para o 'vazio' para não aparecer nada no terminal
    Handler = http.server.SimpleHTTPRequestHandler
    Handler.log_message = lambda self, format, *args: None
    
    with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as httpd:
        httpd.serve_forever()

if __name__ == '__main__':
    # 1. Inicia o servidor em uma thread separada (fio paralelo)
    # Isso permite que o fetch('skills.txt') funcione
    t = threading.Thread(target=start_server)
    t.daemon = True
    t.start()

    # 2. Cria a janela do aplicativo
    # width e height definem o tamanho inicial da janela
    webview.create_window(
        title='Passive Skill Drawer', 
        url=f'http://127.0.0.1:{PORT}/index.html',
        width=900,
        height=700,
        resizable=True
    )

    # 3. Inicia o loop da aplicação
    webview.start()