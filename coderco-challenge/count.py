
from flask import Flask
import redis

app = Flask(__name__)
r = redis.Redis(host='redis', port=6379, db=0)

@app.route('/')
def home():
    return "coderco container challenge! Keep grinding "

@app.route('/count')
def count():
     visits = r.incr('visits')  # increment 'visits' in Redis
     return f'This page has been visited: {visits} times'

if  __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)