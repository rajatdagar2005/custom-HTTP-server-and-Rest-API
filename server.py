# import socket
# import threading
# from datetime import datetime
# from utils.parser import parse_request
# from router import route_request

# # CONFIGURATION
# # Using Port 3000 because it's the only externally accessible port in this environment
# HOST = '0.0.0.0'
# PORT = 3000

# STATUS_MESSAGES = {
#     200: "OK",
#     201: "Created",
#     400: "Bad Request",
#     404: "Not Found",
#     500: "Internal Server Error"
# }

# def handle_client(client_socket, address):
#     """Handles an individual client connection."""
#     try:
#         # Receive the request headers first
#         buffer = b""
#         while b"\r\n\r\n" not in buffer:
#             chunk = client_socket.recv(4096)
#             if not chunk:
#                 break
#             buffer += chunk

#         if not buffer:
#             client_socket.close()
#             return

#         header_end = buffer.find(b"\r\n\r\n")
#         if header_end == -1:
#             client_socket.close()
#             return

#         header_bytes = buffer[:header_end + 4]
#         header_text = header_bytes.decode('utf-8', errors='replace')
#         content_length = 0
#         for line in header_text.split('\r\n'):
#             if line.lower().startswith('content-length:'):
#                 try:
#                     content_length = int(line.split(':', 1)[1].strip())
#                 except ValueError:
#                     content_length = 0

#         body_bytes = buffer[header_end + 4:]
#         while len(body_bytes) < content_length:
#             chunk = client_socket.recv(4096)
#             if not chunk:
#                 break
#             body_bytes += chunk

#         raw_request = header_bytes + body_bytes

#         # 1. Parse Request
#         request = parse_request(raw_request)
#         if not request:
#             client_socket.close()
#             return

#         # Log request
#         timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#         print(f"[{timestamp}] {address[0]}:{address[1]} - {request.method} {request.path}")

#         # 2. Route & Generate Response Data
#         try:
#             status_code, content, content_type = route_request(request)
#         except Exception as e:
#             print(f"Error handling route: {e}")
#             status_code = 500
#             content = '{"error": "Internal Server Error"}'
#             content_type = "application/json"

#         # 3. Construct HTTP Response
#         status_msg = STATUS_MESSAGES.get(status_code, "Unknown")
#         response_line = f"HTTP/1.1 {status_code} {status_msg}\r\n"
        
#         headers = [
#             f"Content-Type: {content_type}",
#             f"Content-Length: {len(content.encode('utf-8'))}",
#             "Connection: close",
#             "Server: CustomPythonServer/1.0",
#             "Access-Control-Allow-Origin: *",
#             "Access-Control-Allow-Methods: GET, POST, PUT, DELETE, OPTIONS",
#             "Access-Control-Allow-Headers: Content-Type"
#         ]
        
#         response_headers = "\r\n".join(headers) + "\r\n\r\n"
#         full_response = response_line + response_headers + content

#         # 4. Send Response
#         client_socket.sendall(full_response.encode('utf-8'))
        
#     except Exception as e:
#         print(f"Socket handling error: {e}")
#     finally:
#         client_socket.close()

# def start_server():
#     """Initializes and runs the custom socket server."""
#     # Create Socket
#     # AF_INET = IPv4, SOCK_STREAM = TCP
#     server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
#     # Allow port reuse to avoid 'Address already in use' errors during development
#     server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
#     try:
#         server_socket.bind((HOST, PORT))
#         server_socket.listen(5) # Backlog of 5 connections
#         print(f"✅ Server running on http://localhost:{PORT}")
#         print(f"📡 Waiting for connections...")

#         while True:
#             # Accept new connection
#             client_socket, address = server_socket.accept()
            
#             # Create a new thread for each client
#             client_thread = threading.Thread(target=handle_client, args=(client_socket, address))
#             client_thread.daemon = True # Allows thread to exit when main thread exits
#             client_thread.start()
            
#     except KeyboardInterrupt:
#         print("\n🛑 Server shutting down...")
#     except Exception as e:
#         print(f"❌ Server Error: {e}")
#     finally:
#         server_socket.close()

# if __name__ == "__main__":
#     start_server()

import socket
import threading
import os
from datetime import datetime

from utils.parser import parse_request
from router import route_request


# CONFIGURATION
HOST = "0.0.0.0"
PORT = int(os.environ.get("PORT", 3000))


STATUS_MESSAGES = {
    200: "OK",
    201: "Created",
    400: "Bad Request",
    404: "Not Found",
    500: "Internal Server Error",
}


def handle_client(client_socket, address):
    """Handles an individual client connection."""

    try:
        # Receive request headers first
        buffer = b""

        while b"\r\n\r\n" not in buffer:
            chunk = client_socket.recv(4096)

            if not chunk:
                break

            buffer += chunk

        if not buffer:
            return

        header_end = buffer.find(b"\r\n\r\n")

        if header_end == -1:
            return

        header_bytes = buffer[:header_end + 4]
        header_text = header_bytes.decode("utf-8", errors="replace")

        # Read Content-Length
        content_length = 0

        for line in header_text.split("\r\n"):
            if line.lower().startswith("content-length:"):
                try:
                    content_length = int(line.split(":", 1)[1].strip())
                except ValueError:
                    content_length = 0

        # Read request body
        body_bytes = buffer[header_end + 4:]

        while len(body_bytes) < content_length:
            chunk = client_socket.recv(4096)

            if not chunk:
                break

            body_bytes += chunk

        raw_request = header_bytes + body_bytes

        # Parse request
        request = parse_request(raw_request)

        if not request:
            return

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        print(
            f"[{timestamp}] "
            f"{address[0]}:{address[1]} - "
            f"{request.method} {request.path}"
        )

        # Route request
        try:
            status_code, content, content_type = route_request(request)

        except Exception as e:
            print(f"Error handling route: {e}")

            status_code = 500
            content = '{"error": "Internal Server Error"}'
            content_type = "application/json"

        # Construct HTTP response
        status_msg = STATUS_MESSAGES.get(
            status_code,
            "Unknown"
        )

        response_line = (
            f"HTTP/1.1 {status_code} {status_msg}\r\n"
        )

        encoded_content = content.encode("utf-8")

        # headers = [
        #     f"Content-Type: {content_type}",
        #     f"Content-Length: {len(encoded_content)}",
        #     "Connection: close",
        #     "Server: CustomPythonServer/1.0",
        #     "Access-Control-Allow-Origin: *",
        #     "Access-Control-Allow-Methods: GET, POST, PUT, DELETE, OPTIONS",
        #     "Access-Control-Allow-Headers: Content-Type",
        # ]

        headers = [
            f"Content-Type: {content_type}; charset=utf-8",
            f"Content-Length: {len(encoded_content)}",
            "Connection: close",
            "Server: CustomPythonServer/1.0",
            "Access-Control-Allow-Origin: *",
            "Access-Control-Allow-Methods: GET, POST, PUT, DELETE, OPTIONS",
            "Access-Control-Allow-Headers: Content-Type",
        ]

        response_headers = (
            "\r\n".join(headers)
            + "\r\n\r\n"
        )

        full_response = (
            response_line
            + response_headers
        ).encode("utf-8") + encoded_content

        # Send response
        client_socket.sendall(full_response)

    except Exception as e:
        print(f"Socket handling error: {e}")

    finally:
        client_socket.close()


def start_server():
    """Initializes and runs the custom socket server."""

    server_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    # Allow port reuse
    server_socket.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    try:
        server_socket.bind((HOST, PORT))
        server_socket.listen(5)

        print(
            f"✅ Server running on "
            f"http://{HOST}:{PORT}"
        )

        print("📡 Waiting for connections...")

        while True:
            client_socket, address = server_socket.accept()

            client_thread = threading.Thread(
                target=handle_client,
                args=(client_socket, address)
            )

            client_thread.daemon = True
            client_thread.start()

    except KeyboardInterrupt:
        print("\n🛑 Server shutting down...")

    except Exception as e:
        print(f"❌ Server Error: {e}")

    finally:
        server_socket.close()


if __name__ == "__main__":
    start_server()