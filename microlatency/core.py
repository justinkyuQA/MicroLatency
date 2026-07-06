import socket
import time

def test(host, port=443):

    print()
    print("MicroLatency")
    print("=" * 40)

    start=time.perf_counter()

    s=socket.create_connection((host,port),timeout=5)

    elapsed=(time.perf_counter()-start)*1000

    s.close()

    print("Host      :",host)
    print("Port      :",port)
    print("Latency   : %.2f ms"%elapsed)
