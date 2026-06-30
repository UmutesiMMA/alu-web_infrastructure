from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json

PORT=5000

class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parse_path = urlparse(self.path)
        path_params = parse_path.path.strip("/")
        query_params = parse_qs(parse_path.query)
        a = query_params.get('a')
        b = query_params.get('b')

        try: 
            parsed_a = float(a[0])
            parsed_b = float(b[0])
        except ValueError:
            error = json.dumps({"error":"a and b must be numbers"}).encode()
            self.send_response(400)
            self.send_header("Content-Type","application/json")
            self.send_header("Content-Length",str(len(error)))
            self.end_headers()
            self.wfile.write(error)
            return

        match path_params:

            case  "add":
                result = parsed_a + parsed_b
            case   "subtract":
                result = parsed_a-parsed_b
            case "multiply":
                result = parsed_a*parsed_b
            case _:
                result = None    


        data={"a":parsed_a,"b":parsed_b,"operation":"","result":result}


        body = json.dumps(data).encode()

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length",str(len(body)))
        self.send_header("Cache-Control","no-cache")

        self.end_headers()

        self.wfile.write(body)

if __name__ == "__main__":
    server=HTTPServer(("",PORT), RequestHandler)
    server.serve_forever()