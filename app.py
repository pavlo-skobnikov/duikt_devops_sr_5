from flask import Flask, jsonify
import logging
import socket

# Logger configuration.
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[ logging.FileHandler('app.log', encoding='utf-8')]
)

logger = logging.getLogger(__name__)

# StatsD client.
STATSD_HOST = 'localhost'
STATSD_PORT = 8125

def send_to_statsd(message):
    """Надсилає повідомлення до імітаційного StatsD через UDP"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.sendto(message.encode('utf-8'), (STATSD_HOST, STATSD_PORT))
        sock.close()
    except Exception as e:
        logger.warning(f'Не вдалося надіслати метрику до StatsD: {e}')

# Flask application definition.
app = Flask(__name__)


# Routes.
@app.route('/')
def service_works():
    logger.info('Головна сторінка відвідана')
    return 'Сервіс працює'

@app.route('/error')
def error_route():
    logger.warning('Спроба доступу до заборонённого маршруту /error')
    raise Exception('Не можна використовувати цей маршрут 😡')

@app.route('/status')
def json_route():
    logger.info('Джейсон маршрут відвіданий')
    return jsonify(
        response_type = 'json',
        message = 'Привіт, я Jason! 😊',
    )

# Error handling.
@app.errorhandler(Exception)
def handle_exception(e):
    logger.exception('Виникла помилка в додатку')

    send_to_statsd(f'error:1|c|#{type(e).__name__}:{str(e)}')

    return jsonify(error='Помилочка 🤷‍♂️'), 500

if __name__ == '__main__':
    logger.info('Запуск Flask додатку')
    app.run()
    logger.info('Flask додаток зупинено')
