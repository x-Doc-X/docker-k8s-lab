from flask import Flask
import redis
import os

app = Flask(__name__)

redis_client = redis.Redis(
    host=os.getenv('REDIS_HOST', 'localhost'),
    port=int(os.getenv('REDIS_PORT', 6379)),
    decode_responses=True
)

@app.route('/')
def home():
    try:
        redis_client.incr('visit_count')
        visits = redis_client.get('visit_count')
    except:
        visits = 'Redis unavailable'
    return f'<h1>Hello from Docker Container!</h1><p>Visit count: {visits}</p>'

@app.route('/health')
def health():
    return {'status': 'healthy', 'version': '1.0'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)