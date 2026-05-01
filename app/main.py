import socket  # noqa: F401


def main():

    print("Server is listing to requests on http://localhost:4221")


    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("localhost", 4221))
    server.listen(1)

    while True:
    
        # request comes in three parts in bytes where first part is http method and request and then headers and then third is body optional
        # this data is printed on the stdout of client
        # keep listening to request
        conn, addr = server.accept()
        data = conn.recv(1024)
    
        # decode bytes into utf8 readable string
        readable_request = data.decode("utf8")
        request, *headers, body = readable_request.splitlines()
        print("\n---start of request----")
        print(request)
        print(headers)
        print (body)
        print("---end of request----")
        # sent over client pipe to output over there
        conn.sendall(b"HTTP/1.1 200 OK\r\n\r\n") # send the http response
        conn.close()


if __name__ == "__main__":
    main()
