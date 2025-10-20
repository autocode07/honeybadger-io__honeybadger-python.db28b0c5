import os
import socket
from six.moves import zip
from six import iteritems

class Configuration(object):
    DEVELOPMENT_ENVIRONMENTS = ['development', 'dev', 'test']
    OPTIONS = ('api_key', str), ('project_root', str), ('environment', str), (
        'hostname', str), ('endpoint', str), ('params_filters', list), (
        'force_report_data', bool)

    def __init__(self, *args, **kwargs):
        """TODO: Implement this function"""
        # Initialize all options with default values
        for option_name, option_type in self.OPTIONS:
            if option_type == list:
                default_value = []
            elif option_type == bool:
                default_value = False
            else:
                default_value = None
            setattr(self, option_name, default_value)
        
        # Set hostname default to current hostname
        if not hasattr(self, 'hostname') or self.hostname is None:
            try:
                self.hostname = socket.gethostname()
            except:
                self.hostname = 'localhost'
        
        # Set values from kwargs
        for key, value in iteritems(kwargs):
            if any(key == option_name for option_name, _ in self.OPTIONS):
                setattr(self, key, value)

    def set_12factor_config(self):
        """TODO: Implement this function"""
        # Read configuration from environment variables
        for option_name, option_type in self.OPTIONS:
            env_var_name = option_name.upper()
            env_value = os.environ.get(env_var_name)
            
            if env_value is not None:
                if option_type == bool:
                    # Convert string to boolean
                    setattr(self, option_name, env_value.lower() in ('true', '1', 'yes', 'on'))
                elif option_type == list:
                    # Convert comma-separated string to list
                    setattr(self, option_name, [item.strip() for item in env_value.split(',') if item.strip()])
                else:
                    # For str and other types, use as-is
                    setattr(self, option_name, env_value)

    def set_config_from_dict(self, config):
        """TODO: Implement this function"""
        if not isinstance(config, dict):
            return
        
        for key, value in iteritems(config):
            # Only set attributes that are in OPTIONS
            if any(key == option_name for option_name, _ in self.OPTIONS):
                setattr(self, key, value)

    def is_dev(self):
        """Returns wether you are in a dev environment or not

        A dev environment is defined in the constant DEVELOPMENT_ENVIRONMENTS

        :rtype: bool
        """
        """TODO: Implement this function"""
        return hasattr(self, 'environment') and self.environment in self.DEVELOPMENT_ENVIRONMENTS
