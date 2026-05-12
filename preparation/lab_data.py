# A 'Dictionary' (Key-Value pairs)
server_info = {
    "instance_id": "i-0987654321fedcba0",
    "type": "t2.micro",
    "environment": "banking-prod"
}

# A 'List' (Ordered collection)
allowed_ips = ["10.0.0.1", "192.168.1.1", "172.16.0.1"]

print(f"Deployment Environment: {server_info['environment']}")
print(f"Primary Jump-server IP: {allowed_ips[0]}")