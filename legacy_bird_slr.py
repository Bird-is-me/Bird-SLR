import random
import time
import sys
import os
import base64
import json
import math
class inputx:
    def __init__(self, value):
        self.value = value
    def s_ouput(self):
        print(str(self.value))
    def n_ouput(self):
        print(str(self.value))
    def nx_ouput(self):
        print(float(self.value))
    def f_ouput(self):
        print(float(self.value))
    def s_return(self):
        return str(self.value)
    def n_return(self):
        return int(self.value)
    def nx_return(self):
        return float(self.value)
    def f_return(self):
        return float(self.value)
    def s_input(self):
        self.value = input()
    def n_input(self):
        self.value = int(input())
    def nx_input(self):
        self.value = float(input())
    def f_input(self):
        self.value = float(input())
    def s_inputs(self, prompt):
        self.value = input(prompt)
    def n_inputs(self, prompt):
        self.value = int(input(prompt))
    def nx_inputs(self, prompt):
        self.value = float(input(prompt))
    def f_inputs(self, prompt):
        self.value = float(input(prompt))
    def s_inputx(self, prompt):
        self.value = input(prompt)
    def n_inputx(self, prompt):
        self.value = int(input(prompt))
    def nx_inputx(self, prompt):
        self.value = float(input(prompt))
    def f_inputx(self, prompt):
        self.value = float(input(prompt))
    def replace(self, old, new):
        self.value = str(self.value).replace(old, new)
    def add(self, other):
        self.value += other
    def remove(self, other):
        self.value = str(self.value).replace(other, "")
    def clear(self):
        self.value = ""
    def insert(self, index, other):
        self.value = str(self.value)[:index] + str(other) + str(self.value)[index:]
    def reverse(self):
        self.value = str(self.value)[::-1]
    def show(self):
        print(str(self.value))
    def strType(self):
        return str(self.value)
    def intType(self):
        return int(self.value)
    def floatType(self):
        return float(self.value)
    def boolType(self):
        return bool(self.value)
    def listType(self):
        return list(self.value)
    def dictType(self):
        return dict(self.value)
    def tupleType(self):
        return tuple(self.value)
    def dataType(self):
        return type(self.value)
    def index(self, other):
        return str(self.value).index(other)
    def find(self, other):
        return str(self.value).find(other)
    def count(self, other):
        return str(self.value).count(other)
    def base64_encode(self):
        return base64.b64encode(str(self.value).encode()).decode()
    def base64_decode(self):
        return base64.b64decode(str(self.value).encode()).decode()
    def base32_encode(self):
        return base64.b32encode(str(self.value).encode()).decode()
    def base32_decode(self):
        return base64.b32decode(str(self.value).encode()).decode()
    def plus(self, other):
        return str(self.value) + str(other)
    def power(self, other):
        return float(self.value) ** float(other)
    def divide(self, other):
        return float(self.value) / float(other)
    def times(self, other):
        return float(self.value) * float(other)
    def factorial(self):
        return math.factorial(int(self.value))
    def sqrt(self):
        return math.sqrt(float(self.value))
    def log(self, base):
        return math.log(float(self.value), float(base))
    def sin(self):
        return math.sin(float(self.value))
    def cos(self):
        return math.cos(float(self.value))
    def tan(self):
        return math.tan(float(self.value))
    def asin(self):
        return math.asin(float(self.value))
    def acos(self):
        return math.acos(float(self.value))
    def atan(self):
        return math.atan(float(self.value))
    def sinh(self):
        return math.sinh(float(self.value))
    def NaN(self):
        return math.nan
    def inf(self):
        return math.inf
    def isNaN(self):
        return math.isnan(float(self.value))
    def isInf(self):
        return math.isinf(float(self.value))
    def round(self, ndigits=0):
        return round(float(self.value), ndigits)
    def real_number(self):
        return float(self.value).is_integer()
    def imaginary_number(self):
        return not float(self.value).is_integer()
    def to_json(self):
        return json.dumps(self.value)
    def from_json(self):
        self.value = json.loads(self.value)
    def to_bytes(self, encoding='utf-8'):
        return str(self.value).encode(encoding)
    def from_bytes(self, b, encoding='utf-8'):
        self.value = b.decode(encoding)
    def to_hex(self):
        return str(self.value).encode().hex()
    def from_hex(self, hex_str):
        self.value = bytes.fromhex(hex_str).decode()
    def to_binary(self):
        return bin(int(self.value))[2:]
    def from_binary(self, binary_str):
        self.value = str(int(binary_str, 2))
    def to_octal(self):
        return oct(int(self.value))[2:]
    def from_octal(self, octal_str):
        self.value = str(int(octal_str, 8))
    def to_base(self, base):
        if base < 2 or base > 36:
            raise ValueError("Base must be between 2 and 36")
        digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        num = int(self.value)
        if num == 0:
            return "0"
        result = ""
        while num > 0:
            result = digits[num % base] + result
            num //= base
        return result
    def from_base(self, base_str, base):
        if base < 2 or base > 36:
            raise ValueError("Base must be between 2 and 36")
        digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        num = 0
        for char in base_str.upper():
            num = num * base + digits.index(char)
        self.value = str(num)
    def is_prime(self):
        num = int(self.value)
        if num <= 1:
            return False
        for i in range(2, int(math.sqrt(num)) + 1):
            if num % i == 0:
                return False
        return True
    def prime_factors(self):
        num = int(self.value)
        factors = []
        for i in range(2, num + 1):
            while num % i == 0:
                factors.append(i)
                num //= i
        return factors
    def gcd(self, other):
        a = int(self.value)
        b = int(other)
        while b:
            a, b = b, a % b
        return a
    def lcm(self, other):
        a = int(self.value)
        b = int(other)
        return abs(a * b) // self.gcd(b)
    def fibonacci(self, n):
        n = int(n)
        fib_sequence = [0, 1]
        for i in range(2, n):
            fib_sequence.append(fib_sequence[-1] + fib_sequence[-2])
        return fib_sequence[:n]
    def collatz_sequence(self):
        num = int(self.value)
        sequence = [num]
        while num != 1:
            if num % 2 == 0:
                num //= 2
            else:
                num = 3 * num + 1
            sequence.append(num)
        return sequence
    def is_perfect_square(self):
        num = int(self.value)
        root = int(math.sqrt(num))
        return root * root == num
    def is_perfect_number(self):
        num = int(self.value)
        if num < 2:
            return False
        divisors_sum = sum(i for i in range(1, num) if num % i == 0)
        return divisors_sum == num
    def is_armstrong_number(self):
        num = int(self.value)
        num_str = str(num)
        power = len(num_str)
        return num == sum(int(digit) ** power for digit in num_str)
    def is_palindrome(self):
        num_str = str(self.value)
        return num_str == num_str[::-1]
    def remove_random_element(self):
        if isinstance(self.value, list) and self.value:
            self.value.pop(random.randint(0, len(self.value) - 1))
    def remove_string(self, substring):
        if isinstance(self.value, str):
            self.value = self.value.replace(substring, "")
    def remove_int(self, number):
        if isinstance(self.value, list):
            self.value = [x for x in self.value if x != number]
    def remove_float(self, number):
        if isinstance(self.value, list):
            self.value = [x for x in self.value if x != number]
class time:
    def __init__(self, value):
        self.value = value
    def sleep(self, seconds):
        time.sleep(seconds)
    def current_time(self):
        return time.time()
    def current_local_time(self):
        return time.localtime()
    def current_utc_time(self):
        return time.gmtime()
    def format_time(self, format_string):
        return time.strftime(format_string, time.localtime())
    def parse_time(self, time_string, format_string):
        return time.strptime(time_string, format_string)
    def wait_until(self, target_time):
        while time.time() < target_time:
            time.sleep(0.1)
    def timeline(self, start_time, end_time):
        return end_time - start_time
class rloop:
    def __init__(self, value, value_start, value_end):
        self.value = value
        self.value_start = value_start
        self.value_end = value_end
    def loop(self):
        for i in range(self.value_start, self.value_end):
            if self.value == int(i):
                print(i)
            else:
                print(self.value)
    def count(self):
        return self.value_end - self.value_start
    def is_even(self):
        return self.value % 2 == 0
    def is_odd(self):
        return self.value % 2 != 0
    def sum(self):
        return sum(range(self.value_start, self.value_end))
    def min(self):
        return min(range(self.value_start, self.value_end))
    def max(self):
        return max(range(self.value_start, self.value_end))
class slr:
    def __init__(self, cmd):
        self.cmd = cmd
    def open_file(self, file_name):
        os.system(f'xdg-open "{file_name}"')
    def file_read(self, file_name):
        with open(file_name, 'r') as file:
            return file.read()
    def file_write(self, file_name, content):
        with open(file_name, 'w') as file:
            file.write(content)
    def create_file(self, file_name):
        with open(file_name, 'w') as file:
            pass
    def delete_file(self, file_name):
        os.remove(file_name)
    def bash(self, command):
        os.system(command)
    def sudo(self, command):
        os.system(f'sudo {command}')
    def node(self, command):
        os.system(f'node -e "{command}"')
    def cmd(self, command):
        os.system(command)
    def shell(self, command):
        os.system(command)
    def ls(self, directory='.'):
        return os.listdir(directory)
    def pwd(self):
        return os.getcwd()
    def cd(self, directory):
        os.chdir(directory)
    def mkdir(self, directory):
        os.makedirs(directory, exist_ok=True)
    def remove_dir(self, directory):
        os.rmdir(directory)
    def rmdir(self, directory):
        os.rmdir(directory)
    def rename(self, old_name, new_name):
        os.rename(old_name, new_name)
    def copy(self, source, destination):
        import shutil
        shutil.copy(source, destination)
    def move(self, source, destination):
        import shutil
        shutil.move(source, destination)
    def exists(self, path):
        return os.path.exists(path)
    def pip(self, package):
        os.system(f'pip install {package}')
    def apt(self, package):
        os.system(f'sudo apt install {package}')
    def pkg(self, package):
        os.system(f'sudo pkg install {package}')
    def brew(self, package):
        os.system(f'brew install {package}')
    def snap(self, package):
        os.system(f'sudo snap install {package}')
    def flatpak(self, package):
        os.system(f'sudo flatpak install {package}')
    def wget(self, url):
        os.system(f'wget {url}')
    def curl(self, url):
        os.system(f'curl -O {url}')
    def git_clone(self, repo_url):
        os.system(f'git clone {repo_url}')
    def github_repo_enter(self, repo_url):
        os.system(f'git clone {repo_url}')
    def github_repo_read_file(self, repo_url, file_path):
        os.system(f'git clone {repo_url} temp_repo && cat temp_repo/{file_path} && rm -rf temp_repo')
    def github_repo_write_file(self, repo_url, file_path, content):
        os.system(f'git clone {repo_url} temp_repo && echo "{content}" > temp_repo/{file_path} && cd temp_repo && git add {file_path} && git commit -m "Update {file_path}" && git push && cd .. && rm -rf temp_repo')
    def github_repo_create_file(self, repo_url, file_path):
        os.system(f'git clone {repo_url} temp_repo && touch temp_repo/{file_path} && cd temp_repo && git add {file_path} && git commit -m "Create {file_path}" && git push && cd .. && rm -rf temp_repo')
    def connect_github(self, username, token):
        os.system(f'git config --global user.name "{username}" && git config --global user.password "{token}"')
    def connect_gitlab(self, username, token):
        os.system(f'git config --global user.name "{username}" && git config --global user.password "{token}"')
    def user(self, username):
        os.system(f'git config --global user.name "{username}"')
    def password(self, token):
        os.system(f'git config --global user.password "{token}"')
    def ls_user(self):
        return os.popen('git config --global user.name').read().strip()
    def read_repo(self, repo_url):
        os.system(f'git clone {repo_url}')
    def read_user_repo(self, username):
        os.system(f'git clone')
    def read_user_repo_file(self, username, repo_name, file_path):
        os.system(f'git clone')
    def search_github(self, query):
        os.system(f'git search {query}')
    def search_gitlab(self, query):
        os.system(f'git search {query}')
    def search_bitbucket(self, query):
        os.system(f'git search {query}')
    def git(self, command):
        os.system(f'git {command}')
    def detected_os(self):
        return os.name
    def detected_platform(self):
        return sys.platform
    def open_ai(self, prompt, key):
        import openai
        openai.api_key = key
        response = openai.Completion.create(
            engine="text-davinci-003",
            prompt=prompt,
            max_tokens=150
        )
        return response.choices[0].text.strip()
    def ai_chatbot(self, prompt, key):
        import openai
        openai.api_key = key
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message['content'].strip()
    def ai_image(self, prompt, key):
        import openai
        openai.api_key = key
        response = openai.Image.create(
            prompt=prompt,
            n=1,
            size="1024x1024"
        )
        return response['data'][0]['url']
    def slr_version(self):
        return "1.0.0"
    def slr_author(self):
        return "Bird SLR Team"
    def slr_license(self):
        return "MIT License"
    def readme(self):
        return "Bird SLR is a simple and powerful scripting language for automation and scripting tasks."
    def help(self):
        return """
        Bird SLR Help:
        - inputx: Class for handling input and output operations.
        - time: Class for handling time-related operations.
        - rloop: Class for handling loops and iterations.
        - slr: Class for handling system-level operations and commands.
        - Each class has various methods for performing specific tasks.
        - Use the methods as per your requirements.
        """
class localhost:
    def __init__(self, port, host='localhost'):
        self.port = port
        self.host = host
    def start_server(self):
        from http.server import HTTPServer, SimpleHTTPRequestHandler
        server_address = (self.host, self.port)
        httpd = HTTPServer(server_address, SimpleHTTPRequestHandler)
        print(f"Starting server at http://{self.host}:{self.port}")
        httpd.serve_forever()
    def stop_server(self):
        # This is a placeholder; stopping the server programmatically requires more complex handling.
        print("Stopping server is not implemented in this version.")
    def index_file(self, code):
        with open('index.html', 'w') as file:
            file.write(code)
    def serve_file(self, file_path):
        from http.server import HTTPServer, SimpleHTTPRequestHandler
        import os
        os.chdir(os.path.dirname(file_path))
        server_address = (self.host, self.port)
        httpd = HTTPServer(server_address, SimpleHTTPRequestHandler)
        print(f"Serving {file_path} at http://{self.host}:{self.port}")
        httpd.serve_forever()
    def ping(self):
        import socket
        try:
            socket.create_connection((self.host, self.port), timeout=5)
            return True
        except OSError:
            return False
    def get_ip(self):
        import socket
        return socket.gethostbyname(self.host)
    def get_hostname(self):
        import socket
        return socket.gethostname()
    def get_mac_address(self):
        import uuid
        mac_num = hex(uuid.getnode()).replace('0x', '').upper()
        mac = ':'.join(mac_num[i:i+2] for i in range(0, 11, 2))
        return mac
    def get_network_interfaces(self):
        import psutil
        return psutil.net_if_addrs()
    def get_network_stats(self):
        import psutil
        return psutil.net_io_counters()
    def get_network_connections(self):
        import psutil
        return psutil.net_connections()
    def get_network_speed(self):
        import psutil
        net_io = psutil.net_io_counters()
        return {'bytes_sent': net_io.bytes_sent, 'bytes_recv': net_io.bytes_recv}
    def get_network_latency(self, target_host):
        import subprocess
        import platform
        param = '-n' if platform.system().lower()=='windows' else '-c'
        command = ['ping', param, '1', target_host]
        result = subprocess.run(command, stdout=subprocess.PIPE)
        return result.returncode == 0
    def get_network_bandwidth(self):
        import psutil
        net_io = psutil.net_io_counters()
        return {'bytes_sent': net_io.bytes_sent, 'bytes_recv': net_io.bytes_recv}
    def css_file(self, css_code):
        with open('style.css', 'w') as file:
            file.write(css_code)
    def js_file(self, js_code):
        with open('script.js', 'w') as file:
            file.write(js_code)
    def run_localhost_with_files(self, port, html_code, css_code=None, js_code=None):
        self.index_file(html_code)
        if css_code:
            self.css_file(css_code)
        if js_code:
            self.js_file(js_code)
        self.start_server()
    def run_localhost_with_directory(self, port, directory):
        import http.server
        import socketserver
        os.chdir(directory)
        handler = http.server.SimpleHTTPRequestHandler
        with socketserver.TCPServer(("", port), handler) as httpd:
            print(f"Serving at port {port}")
            httpd.serve_forever()
        def stop_localhost(self):
            # Stopping the server programmatically requires more complex handling.
            print("Stopping server is not implemented in this version.")
        def global_variables(self):
            return globals()
class website:
    def __init__(self, url):
        self.url = url
    def ls_files(self):
        import requests
        from bs4 import BeautifulSoup
        response = requests.get(self.url)
        soup = BeautifulSoup(response.text, 'html.parser')
        return [link.get('href') for link in soup.find_all('a')]
    def read_file(self, file_path):
        import requests
        response = requests.get(f"{self.url}/{file_path}")
        return response.text
    def write_file(self, file_path, content):
        import requests
        response = requests.put(f"{self.url}/{file_path}", data=content)
        return response.status_code
    def delete_file(self, file_path):
        import requests
        response = requests.delete(f"{self.url}/{file_path}")
        return response.status_code
    def upload_file(self, file_path, file_content):
        import requests
        files = {'file': (file_path, file_content)}
        response = requests.post(f"{self.url}/upload", files=files)
        return response.status_code
    def download_file(self, file_path):
        import requests
        response = requests.get(f"{self.url}/{file_path}")
        return response.content
    def search_files(self, query):
        import requests
        response = requests.get(f"{self.url}/search", params={'q': query})
        return response.json()
    def url(self):
        return self.url
    def status_code(self):
        import requests
        response = requests.get(self.url)
        return response.status_code
    def headers(self):
        import requests
        response = requests.get(self.url)
        return response.headers
    def content(self):
        import requests
        response = requests.get(self.url)
        return response.content
    def text(self):
        import requests
        response = requests.get(self.url)
        return response.text
    def json(self):
        import requests
        response = requests.get(self.url)
        return response.json()
    def cookies(self):
        import requests
        response = requests.get(self.url)
        return response.cookies
    def history(self):
        import requests
        response = requests.get(self.url)
        return response.history
    def server(self):
        import requests
        response = requests.get(self.url)
        return response.headers.get('Server')
    def clone_website(self, destination):
        import requests
        import os
        from bs4 import BeautifulSoup
        response = requests.get(self.url)
        soup = BeautifulSoup(response.text, 'html.parser')
        os.makedirs(destination, exist_ok=True)
        for link in soup.find_all('a'):
            href = link.get('href')
            if href and not href.startswith('#'):
                file_response = requests.get(f"{self.url}/{href}")
                with open(os.path.join(destination, href), 'wb') as f:
                    f.write(file_response.content)
class bytes:
    def __init__(self, value):
        self.value = value
    def to_string(self):
        return self.value.decode('utf-8')
    def from_string(self, string):
        self.value = string.encode('utf-8')
    def to_base64(self):
        import base64
        return base64.b64encode(self.value).decode('utf-8')
    def from_base64(self, base64_string):
        import base64
        self.value = base64.b64decode(base64_string)
    def to_hex(self):
        return self.value.hex()
    def from_hex(self, hex_string):
        self.value = bytes.fromhex(hex_string)
    def bin_code(self):
        return ''.join(format(byte, '08b') for byte in self.value)
    def from_bin_code(self, bin_string):
        self.value = int(bin_string, 2).to_bytes((len(bin_string) + 7) // 8, byteorder='big')
    def to_json(self):
        import json
        return json.dumps(self.value.decode('utf-8'))
    def from_json(self, json_string):
        import json
        self.value = json.loads(json_string).encode('utf-8')
    def to_bytes(self):
        return self.value
    def from_bytes(self, byte_value):   
        self.value = byte_value
    def to_int(self):
        return int.from_bytes(self.value, byteorder='big')
    def from_int(self, int_value):
        self.value = int_value.to_bytes((int_value.bit_length() + 7) // 8, byteorder='big')
    def to_float(self):
        import struct
        return struct.unpack('!f', self.value)[0]
    def from_float(self, float_value):
        import struct
        self.value = struct.pack('!f', float_value)
    def url_encode(self):
        import urllib.parse
        return urllib.parse.quote(self.value.decode('utf-8'))
    def url_decode(self, url_string):
        import urllib.parse
        self.value = urllib.parse.unquote(url_string).encode('utf-8')
    def random_str(self, length):
        import random
        import string
        self.value = ''.join(random.choices(string.ascii_letters + string.digits, k=length)).encode('utf-8')
    def random_bytes(self, length):
        import os
        if length < 0:
            raise ValueError("Length cannot be negative")
        self.value = os.urandom(length)

__version__ = "1.0.0"


def main(argv=None):
    import argparse

    parser = argparse.ArgumentParser(
        prog="bird-slr",
        description="Bird SLR scripting toolkit",
    )
    parser.add_argument("--version", action="version", version=f"Bird SLR {__version__}")
    parser.add_argument("--demo", action="store_true", help="run a short library demo")
    subparsers = parser.add_subparsers(dest="command")

    run_parser = subparsers.add_parser("run", help="run a .slr source file")
    run_parser.add_argument("file", help="Bird SLR source file")

    build_parser = subparsers.add_parser("build", help="build .slr source as Python")
    build_parser.add_argument("file", help="Bird SLR source file")
    build_parser.add_argument("-o", "--output", help="generated Python file")

    args = parser.parse_args(argv)

    if args.demo:
        print("Bird SLR " + __version__)
        print("Fibonacci:", inputx(0).fibonacci(8))
        print("Working directory:", slr("").pwd())
    elif args.command == "run":
        from bird_language import run_file
        run_file(args.file)
    elif args.command == "build":
        from bird_language import build_file
        output = build_file(args.file, args.output)
        print(f"Built {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


inf = float("inf")
ninf = float("-inf")