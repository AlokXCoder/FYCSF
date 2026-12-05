import xmlrpc.client


def main():
    host = "localhost"
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    try:
        proxy = xmlrpc.client.ServerProxy(f"http://{host}:8000/")
        result = proxy.minimum(a, b)
        print(f"Minimum = {result}")
    except Exception as e:
        print("RPC call failed:", e)


if __name__ == "__main__":
    main()