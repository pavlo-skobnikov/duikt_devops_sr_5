from flask import Flask, jsonify
import logging

# Налаштування логування
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[
        logging.FileHandler('app.log', encoding='utf-8'),
        logging.StreamHandler()  # Додатково виводить логи в консоль
    ]
)

logger = logging.getLogger(__name__)

app = Flask(__name__)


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

if __name__ == '__main__':
    logger.info('Запуск Flask додатку')
    app.run()
    logger.info('Flask додаток зупинено')
