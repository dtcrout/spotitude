"""Load Spotify API credentials and create token."""

import configparser
from urllib.parse import urlparse
from spotipy import util

CONFIG = configparser.ConfigParser()
CONFIG.read("spotitude.config")


class Config:
    def __init__(self):
        self.config = CONFIG["DEFAULT"]
        self.username = self.config["USERNAME"]
        self.scope = self.config["SCOPE"]
        self.redirect_uri = self.config["REDIRECT_URI"]
        self.client_id = self.config["CLIENT_ID"]
        self.client_secret = self.config["CLIENT_SECRET"]

        parsed = urlparse(self.redirect_uri)
        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            raise ValueError(
                "REDIRECT_URI must be a full URL including the scheme, "
                "e.g. http://localhost:8080 or http://127.0.0.1:8080, "
                "and must exactly match the Redirect URI registered in "
                "your Spotify app settings."
            )

    def get_token(self):
        """Get API access token."""
        token = util.prompt_for_user_token(
            self.username,
            self.scope,
            self.client_id,
            self.client_secret,
            self.redirect_uri,
        )
        return token
