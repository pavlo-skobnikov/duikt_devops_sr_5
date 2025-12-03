#!/usr/bin/env python3
"""
Імітаційний StatsD UDP сервер
Приймає UDP повідомлення та виводить їх у консоль
"""

import socket
import logging
from datetime import datetime

# Logger configuration.
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)

logger = logging.getLogger(__name__)

# Server configuration.
HOST = 'localhost'
PORT = 8125
BUFFER_SIZE = 1024

def start_statsd_mock():
    """Запуск імітаційного StatsD UDP сервера"""
    # Create UDP socket.
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((HOST, PORT))

    logger.info(f'Імітаційний StatsD сервер запущено на {HOST}:{PORT}')
    logger.info('Очікування повідомлень...')

    try:
        while True:
            # Receive data.
            data, addr = sock.recvfrom(BUFFER_SIZE)
            message = data.decode('utf-8')
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

            # Output the received message.
            print(f'\n{"="*60}')
            print(f'[{timestamp}] Отримано повідомлення від {addr[0]}:{addr[1]}')
            print(f'Вміст: {message}')
            print(f'{"="*60}\n')

    except KeyboardInterrupt:
        logger.info('\nЗупинка сервера...')
    finally:
        sock.close()
        logger.info('Сервер зупинено')

if __name__ == '__main__':
    start_statsd_mock()
