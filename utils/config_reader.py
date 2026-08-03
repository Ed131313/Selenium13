import configparser
import os

config = configparser.ConfigParser()
config_path = os.path.join(os.path.dirname(__file__), "..", "config", "config.ini")
config.read(config_path)


def get_browser():
    return config["settings"]["browser"]


def get_base_url():
    return config["settings"]["base_url"]

def get_timeout():
    return config.getint("settings", "timeout", fallback=5)