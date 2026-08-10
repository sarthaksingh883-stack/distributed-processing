import random
import datetime

endpoints = ["/", "/cart", "/login", "/products", "/checkout", "/about", "/api/v1/search"]
regular_ips = [f"192.168.1.{i}" for i in range(10, 50)]
scraper_ip = "10.0.0.99"

with open("logs.txt", "w") as f:
    start_time = datetime.datetime.now() - datetime.timedelta(days=1)
    
    for i in range(50000):
        if random.random() < 0.10:
            ip = scraper_ip
            endpoint = "/api/v1/search"
        else:
            ip = random.choice(regular_ips)
            endpoint = random.choices(
                endpoints, 
                weights=[30, 15, 10, 25, 10, 5, 5], 
                k=1
            )[0]
            
        timestamp = start_time + datetime.timedelta(seconds=i*2)
        time_str = timestamp.strftime("%d/%b/%Y:%H:%M:%S +0000")
        
        status = 200 if random.random() < 0.95 else 404
        
        log_line = f'{ip} - - [{time_str}] "GET {endpoint} HTTP/1.1" {status} 1024 "-" "Mozilla/5.0"\n'
        f.write(log_line)
