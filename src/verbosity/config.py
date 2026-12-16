"""
This is the scratchpad python file and it's excluded from 
the repository
"""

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


# Locate config file
def locate_config_toml():
    if sys.platform == 'darwin':
        config_toml = '~/Library/Application Support/verbosity/config.toml'
    elif sys.platform == 'linux':
        config_toml = '~/.config/verbosity/config.toml'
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


