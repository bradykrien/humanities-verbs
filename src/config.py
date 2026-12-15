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

# Read config file

# expand ~ 
from pathlib import Path
import os
print(Path.cwd())
os.path.isfile(os.path.join(os.path.expanduser('~'), 'OneDrive - UW-Madison'))


