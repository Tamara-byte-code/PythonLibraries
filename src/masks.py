"""Функции для маскировки банковских реквизитов."""

from src.logger import get_logger

logger = get_logger(__name__)


def get_mask_card_number(card_number: str) -> str:
    """Вернуть маску номера банковской карты."""
    if len(card_number) != 16:
        logger.error("Номер карты должен содержать ровно 16 символов")
        raise ValueError("Номер карты должен содержать ровно 16 символов")
    logger.info("номер карты успешно обработан")

    return f"{card_number[:4]} {card_number[4:6]}** **** {card_number[-4:]}"


def get_mask_account(account_number: str) -> str:
    """Вернуть маску номера банковского счета."""
    if len(account_number) != 20:
        logger.error("Номер счета должен содержать не менее 4 символов")
        raise ValueError("Номер счета должен содержать не менее 4 символов")
    logger.info("номер счета успешно обработан")

    return f"**{account_number[-4:]}"
