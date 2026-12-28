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

'''
Variables
config_path = The path to the config.toml file. Can be specified by the user or it can default to the standard location for the specific operating system in the absense of a specified --config location
data_path = The path to the data directory identified in the config.toml file. 

'''

"""
1
**Config File Exists**: When the script checks for the config file at the default or passes location, there's a config file there.
"""
# Locate config file
def default_config_path():
    if sys.platform == 'darwin':
        config_path = Path('~/Library/Application Support/verbosity/config.toml').expanduser()
    elif sys.platform == 'linux':
        config_path = Path('~/.config/verbosity/config.toml').expanduser()
    else:
        raise OSError(f'Operating system {sys.platform} is unrecognized and a default config location cannot be determined. Please pass the location of the config file to the --config argument in order locate the config file.')
    return config_path

def load_config(config_path=None):
    if config_path is None:
        config_path = default_config_path()
    return Path(config_path).expanduser



# Default config error
raise FileNotFoundError(f'There is no config.toml file at the default config file location: {config_path}. If file has not been created, copy config.example.toml to this location and enter the necessary values for the keys. If file has been created, check this path and, if using a non-default path, pass that file location to the --config argument.')

# Custom --config error
raise FileNotFoundError(f'There is no config.toml file at the pass --config location: {config_path}. If file has not been created, copy config.example.toml to this location and enter the necessary values for the keys. If file has been created, check to ensure that this is the correct path for this file.')

"""
2
 **Read Config File**: The config file identified can be opened and read.
"""
raise PermissionError(f'You do not have permission to access the config.toml file at {config_path}. Ensure you have the permisions to access the config.toml file at that location. You my also use a different configuration file path by passing that file location to the --config argument.')

'''
3
**Key Present**: There is a value listed, potentially including the empty "" value. 
    - Note on the [data] question—testing for this and addressing it seems pedantic. The goal here is not to ensure that every possible edge case is addressed. This is a minimum viable product as part of a research computing project rather than a fully polished production product where we want to enforce proper formatting. 
'''

value = config.get('data', {}).vet('data_root')

raise ConfigError(f'No data_root key included in config.toml file at {config_path}. Please review this file and ensuire that there is a value for the data_root key.')

'''
4
**Value Not Empty**: The default of data_root = "" can lead to `Path("")` being the current directory, which would be a valid path but not the correct one and messages pointing to it would not be obvious. This tests that the value isn't empty.
    - raise ConfigError(f'The data_root key has no value. Enter the path to the data directory in the data_root key in the config.toml file at {config_path}.')
'''
raise ConfigError(f'The data_root key has no value. Enter the path to the data directory in the data_root key in the config.toml file at {config_path}.')

'''
5
 **Expansion Correct**: The ~ expander correctly points to a real directory
    - expand(~).is_directory()'''

'''
6
**Path Exists**: The path doesn't exist
'''
raise FileNotFoundError(f'The path {data_path} does not exist. PLease review config.toml in {config_path} and ensure that the data_root key has a valid path value.')

'''
7
**Is a Directory**: The path exists but points to a file rather than a directory. 
'''
raise NotADirectoryError(f'The path {data_path} is not a directory. Please review config.toml in {config_path} and ensure that the data_root key points to a valid data directory.')


'''
8
**Manifest Present**: That exists and points to a valid directory but the directory does not contain the manifest-md5.txt file
'''
raise ConfigError(f'The directory {data_path} does not contain the required manifest-md5.txt file. Please review config.toml in {config_path} and ensure that the data_root key points to the correct data directory.')

'''
9
 **Data Path Success**: The loader should return the correct configuration
    - setup: a temporary folder containing a manifest, and a config whose data_root is that folder's full path.
    - load_config(...) == expected_path
'''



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
