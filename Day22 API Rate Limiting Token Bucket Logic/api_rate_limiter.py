import time

class RateLimiter:

    def __init__(self , token_capacity,refill_rate_per_sec):
        self.capacity = token_capacity
        self.refill_rate = refill_rate_per_sec
        self.ledger = {}

    def allow_request(self, client_ip):
        now = time.time()

        if client_ip not in self.ledger:
            self.ledger[client_ip] = {
                "tokens": self.capacity,
                "last_updated": now
            }
                
        state = self.ledger[client_ip]
        elapsed = now - state["last_updated"]

        state["tokens"] = min(
            self.capacity,
            state["tokens"] + (elapsed * self.refill_rate)
        )
        state["last_updated"] = now
    
        if state["tokens"] >= 1:
            state["tokens"] -= 1
            return True

        return False

# Simulate rapid requests from one client
limiter = RateLimiter(token_capacity=3, refill_rate_per_sec=0.5)

client_ip = "192.168.1.100"

for request_number in range(10):
    allowed = limiter.allow_request(client_ip)

    if allowed:
        print(f"[ALLOWED] Client {client_ip} - Request {request_number + 1}")
    else:
        print(f"[BLOCKED] Client {client_ip} - Request {request_number + 1}")

    time.sleep(0.2)

print("[*] Waiting for token refill...")
time.sleep(2)

if limiter.allow_request(client_ip):
    print("[ALLOWED] Request after refill")
else:
    print("[BLOCKED] Request after refill")