# psping-for-mac

🔌 Python Socket Port Checker

This script tests connectivity to a given host and port, measures the latency, and prints the connection status in real time.

It’s useful for network diagnostics, latency monitoring, and basic port availability checks.

📌 Features

Accepts host and port as command-line arguments.

Uses Python’s built-in socket module.

Measures latency (ms) for successful connections.

Displays the source IP and port used in the connection (getsockname).

Continuously prints status:

✅ Success → shows latency and source details every second.

❌ Failure → prints connection failure message.

⏳ Timeouts are clearly indicated.

📦 Requirements

Python 3.x

Works on macOS, Linux, and Windows

🚀 Usage
1. Save script

Save the code as port_checker.py

2. Run script
python3 port_checker.py <host> <port>

3. Example
python3 port_checker.py example.com 80


Output (if successful):

Connecting to example.com : from ('192.168.1.10', 52344) : 35.21 ms
Connecting to example.com : from ('192.168.1.10', 52344) : 34.88 ms
...


If the port is closed/unreachable:

A connection attempt to example.com:80 failed


If it times out:

Timeout occurred:  A timeout occurred

⚙️ Code Explanation

socket.create_connection((host, port), timeout=1) → tries to connect with a 1-second timeout.

Latency is calculated by measuring the time difference before and after the attempt.

getsockname() retrieves the local IP and port used for the connection.

The script uses a while loop to continuously monitor connectivity.

🛠️ Future Improvements

Add logging to file.

Support multiple hosts/ports in parallel.

Add CLI options for interval (--interval) and timeout (--timeout).
