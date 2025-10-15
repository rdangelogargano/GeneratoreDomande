import logging.config
from colorlog import ColoredFormatter


LOGGING_CONFIG = {
    'version': 1,
    'disable_existing_loggers': True,

    'formatters': {
        'standard': {
            'format': '%(asctime)s | %(levelname)s | %(module)s | %(funcName)s | %(message)s',
        },
        'color': {
            '()': 'colorlog.ColoredFormatter',
            'format': '%(log_color)s%(asctime)s | %(levelname)s | %(module)s | %(funcName)s | %(message)s',
            'log_colors': {
                'NOTSET': 'light_purple',
                'DEBUG': 'cyan',
                'INFO': 'green',
                'WARNING': 'yellow',
                'ERROR': 'red',
                'CRITICAL': 'bold_red',
            }
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'level': 'DEBUG',
            'formatter': 'color',
        },

    },
    'loggers': {
        '': {  # root logger
            'handlers': ['console'],
            'level': 'NOTSET',
            'propagate': True
        }
    }
}


def setup_logging():
    logging.config.dictConfig(LOGGING_CONFIG)
