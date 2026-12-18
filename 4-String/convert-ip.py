def convert_ip(ip):
    new = []
    address = list(ip)
    for a in address:  
        if a == ".":
            new += "[.]"
        else:
            new += a
    new = "".join(new)
    return new

print(convert_ip("192.168.1.1"))