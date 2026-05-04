import json

class HTTPRequest:
    """Represents a parsed HTTP Request."""
    def __init__(self, method, path, headers, body):
        self.method = method
        self.path = path
        self.headers = headers
        self.body = body
        self.json = None
        
        if "application/json" in self.headers.get("content-type", "") and self.body:
            try:
                self.json = json.loads(self.body)
            except json.JSONDecodeError:
                pass

def parse_request(raw_data):
    """
    Parses raw bytes from a socket into an HTTPRequest object.
    Format:
    METHOD PATH VERSION\r\n
    Header: Value\r\n
    \r\n
    Body
    """
    try:
        decoded_data = raw_data.decode('utf-8')
        lines = decoded_data.split("\r\n")
        
        if not lines or not lines[0]:
            return None
            
        # Request Line
        request_line = lines[0].split(" ")
        if len(request_line) < 2:
            return None
            
        method = request_line[0]
        path = request_line[1]
        
        # Headers
        headers = {}
        idx = 1
        while idx < len(lines) and lines[idx] != "":
            header_line = lines[idx]
            if ":" in header_line:
                key, value = header_line.split(":", 1)
                headers[key.strip().lower()] = value.strip()
            idx += 1

        # Body
        body = ""
        if idx < len(lines):
            body = "\r\n".join(lines[idx+1:])
        
        return HTTPRequest(method, path, headers, body)
    except Exception as e:
        print(f"Parsing error: {e}")
        return None
