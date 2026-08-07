def power(base,exponent=2):
    print(base**exponent)
power(3)
power(2,3)

def connect(host, port=3306, protocol='TCP'):
    print(f"This host {host} on port {port} having secure protocal {protocol}")
connect("localhost")
connect("192.168.1.1", 8080)
connect("8.8.8.8", 53, "UDP")
connect("database.internal", protocol="UDP")
connect(host="://service.com", protocol="HTTP", port=443)
connect(host="10.0.0.5", port=22, protocol="SSH")

def discount_price(price, discount=10):
    print((1-discount/100)*price)
discount_price(100)
discount_price(200,20)

def multiply_all(*args):
    ts=1
    for num in args:
        ts=ts*num
    print(ts)
multiply_all(1,2,3)