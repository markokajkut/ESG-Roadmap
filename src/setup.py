import pymysql
import streamlit as st
from config import DOTENV_PATH, HOME_DIR

def create_secrets_from_env(secrets_path: str = ".streamlit/secrets.toml") -> None:
    """
    Reads environment variables from a .env file and writes them to a .streamlit/secrets.toml file
    formatted for Streamlit apps.
    
    :param env_path: Path to the .env file
    :param secrets_path: Path to the secrets.toml file to be created
    """
    if not DOTENV_PATH.exists():
        raise FileNotFoundError(f"The .env file at {DOTENV_PATH.as_posix()} does not exist.")
    
    # Read the .env file and parse its contents
    env_data = {}
    with open(DOTENV_PATH, "r") as env_file:
        for line in env_file:
            # Ignore comments and empty lines
            line = line.strip()
            if line and not line.startswith("#"):
                key, value = line.split("=", 1)
                env_data[key.strip()] = value.strip().strip('"')
    
    # Map .env variables to secrets.toml structure
    secrets_data = (
        f'[connections.{env_data.get("DB_DIALECT")}]\n'
        f'dialect = "{env_data.get("DB_DIALECT")}"\n'
        f'host = "{env_data.get("HOSTNAME")}"\n'
        f'database = "{env_data.get("DB_NAME")}"\n'
        f'username = "{env_data.get("USER_NAME")}"\n'
        f'password = "{env_data.get("PASSWORD")}"\n'
        f'db_view = "{env_data.get("DB_VIEW")}"\n'
    )
    secrets_full_path = HOME_DIR / secrets_path
    # Ensure the .streamlit directory exists
    secrets_full_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Write the secrets.toml file
    with open(secrets_full_path, "w") as secrets_file:
        secrets_file.write(secrets_data)

def setup() -> None:
    """ 
    Create .streamlit/secrets.toml from .env, 
    and MySQL Python client
    """
    st.set_page_config(
        page_title="Home",
        page_icon=":material/home:",
        layout="wide"
    )
    # create_secrets_from_env()
    pymysql.install_as_MySQLdb()