#program to test TCP port connectivity and measure latency by creating own socket not by using create_connection function of module socket.

import socket
import time
import sys

host = str(sys.argv[1]) # ip or fqdn
port = int(sys.argv[2]) # HTTPS port

def check_port(host, port, timeout=2):
    try:
        #create a TCP socket
        createSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #created a socket
        createSocket.settimeout(timeout)
        startTIme = time.time()
        createSocket.connect((host,port)) #created a connection now using socket object "createSocket"
        endTime   = time.time()
        latency_ms = (endTime - startTIme) * 1000
        sockName = createSocket.getsockname() #returned tuple source address and source port used during socket creation
        createSocket.close()
        return True, round(latency_ms, 2), sockName # Connected successfully 
    
    except socket.timeout: #incase if timeout exception raised by try code above.
        sockName = createSocket.getsockname()
        return False, None, sockName  # Timed out

    except socket.error as e:
        return False, None, str(e)  # Other error
    
    except OverflowError as e:
        return False, None, f"Invalid port number: {port}. Port must be 0-65535."
        #print("Error details:", e)

status, latency, sockName  = check_port(host, port)

"""only for debug purpose
print("Status: ", status)
print("Latency", latency)
print("Socket Name", sockName )
"""

if status:
    while status:
        try:
            print(f"✅ Connected to {host}:{port} from {sockName[0]}:{sockName[1]} in {latency} ms") #accessing tuple using index values
            time.sleep(1)
            status, latency, sockName = check_port(host, port)
        except KeyboardInterrupt:
            print("\nStopped by User.") 
            sys.exit(0)   #graceful exit
else:
    print(f"❌ Could not connect to {host}:{port} from {sockName[0]}:{sockName[1]}. A timeout has occurred. Please try again or check your network connectivity.")
