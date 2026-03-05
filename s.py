import socket

HOST = '127.0.0.1'
PORT = 50002
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind((HOST, PORT))


#main function that does all the work
def manageConnection(con, addr):
    print('Connected by', addr)

    while True:
        data = con.recv(1024)
        if not data:
            break #if no data is received, exit the loop

        print("rec: ", str(data))

        #Looks for commands
        if b"<ping>" in data:
            print("found ping command")
            con.send(b"We got the ping command on the server")

        elif b"<hello>" in data:
            print("we got the hello command")
            con.send(b"Hello to you too")

        elif b"<add-1-2>" in data:

            print("found the add command\n")
            parts = str(data).split('-')
            print("token0: ", parts[0])
            print("token1: ", parts[1])
            print("token2: ", parts[2])

            var1 = parts[1]
            var2 = str(parts[2])[0:-2]

            print("var1: ", var1)
            print("var2: ", var2)

            con.send(("Got numbers " + var1+ " and " +var2).encode())



        elif b"<q>" in data:
            print("Closing connection and shutting down server")
            con.close()
            quit()




s.listen(1)
conn, addr = s.accept()

#start a new thread for each connection
manageConnection(conn, addr)