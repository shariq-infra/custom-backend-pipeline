from http.server import BaseHTTPRequestHandler, HTTPServer
import time
from prometheus_client import start_http_server, Counter, Histogram

REQUEST_COUNT = Counter('app_requests_total', 'Total number of HTTP requests handled by the API')
REQUEST_LATENCY = Histogram('app_request_latency_seconds', 'Time spent processing HTTP requests')

class SimpleBackendAPI(BaseHTTPRequestHandler):
    def do_GET(self):
        start_time = time.time()
        REQUEST_COUNT.inc()
        
        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        
        response_json = '{"status": "healthy", "service": "custom-backend", "monitored": true}'
        self.wfile.write(bytes(response_json, "utf-8"))
        
        latency = time.time() - start_time
        REQUEST_LATENCY.observe(latency)

if __name__ == "__main__":
    # FIX: Explicitly bind the telemetry server to 0.0.0.0 so Prometheus can reach it
    start_http_server(8000, addr='0.0.0.0')
    print("Telemetry exporter running smoothly on port 8000...")
    
    # The main app server (already correctly bound to 0.0.0.0)
    server = HTTPServer(("0.0.0.0", 8080), SimpleBackendAPI)
    print("Application server running smoothly on port 8080...")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    
    server.server_close()
    print("Application server stopped safely.")
