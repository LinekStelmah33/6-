
from pydantic import BaseModel
import os

class Settings(BaseModel):
    bot_token: str
    tz: str = "Europe/Moscow"

    @classmethod
    def from_env(cls):
        return cls(bot_token=os.environ["BOT_TOKEN"], tz=os.environ.get("TZ", "Europe/Moscow"))
