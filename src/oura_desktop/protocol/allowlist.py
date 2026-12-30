from oura_desktop.protocol.commands import auth_nonce_request, battery_request

ALLOWED_MESSAGES = frozenset({battery_request(), auth_nonce_request()})
LOGIN_MESSAGE_START = bytes.fromhex("2f112d")
LOGIN_MESSAGE_LENGTH = 19


class CommandNotAllowedError(Exception):
    """Raised when a specific command is not in the allowed list"""


def is_login_answer(message: bytes) -> bool:
    return message.startswith(LOGIN_MESSAGE_START) and len(message) == LOGIN_MESSAGE_LENGTH


def check_allowed(message: bytes) -> None:
    if message not in ALLOWED_MESSAGES and not is_login_answer(message):
        raise CommandNotAllowedError("This command is not allowed")
