import socket
import threading


HOST = "0.0.0.0"
PORT = 5000

print_lock = threading.Lock()


def handle_client(conn, addr):
    with print_lock:
        print(f"Client verbunden: {addr}")

    try:
        with conn.makefile("r", encoding="utf-8") as client:
            for line in client:
                with print_lock:
                    print(f"{addr}: {line}", end="")

    except ConnectionError:
        with print_lock:
            print(f"Verbindung zu {addr} verloren")

    finally:
        conn.close()

        with print_lock:
            print(f"Client getrennt: {addr}")


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    server.bind((HOST, PORT))
    server.listen()

    print(f"Logging Server läuft auf Port {PORT}")

    try:
        while True:
            conn, addr = server.accept()

            thread = threading.Thread(
                target=handle_client,
                args=(conn, addr),
                daemon=True
            )

            thread.start()

    except KeyboardInterrupt:
        print("\nServer wird beendet...")

    finally:
        server.close()


if __name__ == "__main__":
    main()