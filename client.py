import socket
import threading

HOST = '127.0.0.1'
PORT = 5000

def receive_messages(sock):
    while True:
        try:
            msg = sock.recv(1024).decode('utf-8')
            print(f"\nTin nhắn: {msg}")
        except:
            print("Mất kết nối tới server.")
            sock.close()
            break

def main():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))

    thread = threading.Thread(target=receive_messages, args=(client,))
    thread.start()

    while True:
        msg = input("Bạn: ")
        client.send(msg.encode('utf-8'))

if __name__ == "__main__":
    main()
