import socket
import time
import sys

#take host and port as an arguments for creating connection

host = sys.argv[1]
port = int(sys.argv[2])

#create a socket object using module socket and method create_connection
def check_port(host, port):
    try:
        startTime    = time.time()
        createSocket = socket.create_connection((host, port), timeout=1)
        endTime      = time.time()
        latency      = (endTime - startTime) * 1000
        sockName     = createSocket.getsockname()
        createSocket.close()
        return True, round(latency, 2), sockName
    except socket.timeout:
        return False, None, "A timeout occurred"
    except socket.error as e:
        return False, None, str(e)
    
#run the function above aka port testing.

status, latency, sockName = check_port(host,port) #returning tuple of three values from function.

#print("Status: ", status,"Latency: ",latency,"ms","Socket: ",createSocket)

if status:
    while status == True:
        print("Connecting to",host,":","from", sockName,":",latency,"ms")
        time.sleep(1)
        status, latency, sockName = check_port(host,port)
elif status == False:
    while status == False:
        print(f"A connection attempt to {host}:{port} failed")
else:
    print("Timeout occurred: ", sockName)        