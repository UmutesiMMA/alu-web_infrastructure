from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json

PORT=5000

class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parse_path = urlparse(self.path)
        path_params = parse_qs(parse_path.path).strip("/")
        query_params = parse_qs(parse_path.query)
        a = query_params.get('a')
        b = query_params.get('b')

        match path_params:

            case  "add":
                result = float(a) + float(b)
            case   "subtract":
                result = float(a)-float(b)
            case "multiply":
                result = float(a)*float(b)


        data={"a":float(a),"b":float(b),"operation":"","result":result}
        print(sum)

        body = json.dumps(data).encode

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length",str(len(body)))
        self.send_header("Cache-Control","no-cache")

        self.end_headers()

        self.wfile.write(body)

if __name__ == "__main__":
    server=HTTPServer(("",PORT), RequestHandler)