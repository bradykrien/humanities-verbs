"""
CONFIG LOADER
Specs: 
[] find the config: --config if given, otherwise the OS default folder
[] read the TOML
[] treat "" as "not set"
[] expand ~
[] check that `data_root` is a folder and contains `manifest-md5.txt'
[] raise clear errors that never print the whole config
"""
# Packages
import sys
import tomllib
from pathlib import Path

# Custom Error Defition
class ConfigError(Exception): 
    """The config file was found but its contents are not usable."""


# Locate config file
def default_config_path():
    if sys.platform == 'darwin':
        config_toml = Path('~/Library/Application Support/verbosity/config.toml').expanduser()
    elif sys.platform == 'linux':
        config_toml = Path('~/.config/verbosity/config.toml').expanduser()
    else:
        raise OSError(f'Operating system {sys.platform} is unrecognized')
    return config_toml

# Check if the config file exists

# Read config file
def read_config(config_toml):
    with open(config_toml, 'rb') as config_file:
        config = tomllib.load(config_file)
        

# expand ~ 
from pathlib import Path
import os
print(Path.cwd())
os.path.isfile(os.path.join(os.path.expanduser('~'), ''))

# Check if toml file exists
def check_toml_exists(toml_path, config):
    if not Path(toml_path).is_file():
        if config is None:
            raise FileNotFoundError(f'Unable to locate config.toml file in default directory:{toml_path}. Copy config.example.toml there or pass a path with --config.')
        else:
            raise FileNotFoundError(f'Unable to locate config.toml at {toml_path}')
