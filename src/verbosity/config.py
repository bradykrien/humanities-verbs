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


# Locate config file
import sys

def locate_config():
    if sys.platform == 'darwin':
        config_file = '~/Library/Application Support/verbosity/config.toml'
    elif sys.platform == 'linux':
        config_file = '~/.config/verbosity/config.toml'
    else:
        raise OSError(f'Operating system {sys.platform} is unrecognized')

# Read config file

# expand ~ 
from pathlib import Path
import os
print(Path.cwd())
os.path.isfile(os.path.join(os.path.expanduser('~'), ''))


