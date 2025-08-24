# Task 1: Import the modules
import os 
import yaml

# Task 1: Read the API key
def get_apikey():
    """
    Reads API key from a configuration file.

    This function opens a configuration file named "apikeys.yml", reads the 
    API key for OpenRouter

    Returns: api_key (str): The OpenRouter API key.
    """
    script_dir = "/usercode/"
    file_path = os.path.join(script_dir, "apikeys.yml")

    with open(file_path, 'r') as yamlfile:
        loaded_yamlfile = yaml.safe_load(yamlfile)
        API_KEY = loaded_yamlfile['openrouter']['api_key']
    return API_KEY

if __name__ == "__main__":
    print("API_KEY: ", get_apikey())


if __name__ == "__main__":
    print("API_KEY", get_apikey())