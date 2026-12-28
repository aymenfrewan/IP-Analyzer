import ipaddress

ip = input("Enter IP Address: ")

try:
    address = ipaddress.ip_address(ip)

    # 1. IP Validation
    print()
    print("==== IP Validation ====")
    print()

    print("Valid IP Address")
    print("IP Version:", address.version)

    # 2. IP Classification
    print()
    print("==== IP Classification ====")
    print()

    if address.is_loopback:
        print("Loopback IP")
    elif address.is_multicast:
        print("Multicast IP")
    elif address.is_link_local:
        print("Link-Local IP")
    elif address.is_unspecified:
        print("Unspecified IP")
    elif address.is_private:
        print("Private or Non-Global IP")
    elif address.is_global:
        print("Public IP")
    else:
        print("Special IP Address")

    # 3. Subnet Calculator
    print()
    print("==== Subnet Calculator ====")
    print()

    if address.version == 4:
        prefix = input("Enter Subnet Prefix: ")

        network = ipaddress.IPv4Network(ip + "/" + prefix, strict=False)

        print("CIDR:", network)
        print("Network ID:", network.network_address)
        print("Broadcast Address:", network.broadcast_address)
        print("Subnet Mask:", network.netmask)
        print("Wildcard Mask:", network.hostmask)
        print("Total Addresses:", network.num_addresses)

        if network.prefixlen <= 30:
            print("Usable Hosts:", network.num_addresses - 2)
            print("First Host:", network.network_address + 1)
            print("Last Host:", network.broadcast_address - 1)
        else:
            print("Usable Hosts:", network.num_addresses)
            print("First Host:", network.network_address)
            print("Last Host:", network.broadcast_address)
    else:
        print("Subnet Calculator supports IPv4 only")

except ValueError:
    print("Invalid IP Address or Subnet Prefix")
