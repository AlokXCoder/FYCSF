from xmlrpc.server import SimpleXMLRPCServer


def minimum(a, b):
    return a if a < b else b


server = SimpleXMLRPCServer(("0.0.0.0", 8000), allow_none=True)
server.register_function(minimum, "minimum")

print("RPC server running on port 8000...")
server.serve_forever()