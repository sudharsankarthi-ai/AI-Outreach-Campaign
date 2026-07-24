import time
from functools import wraps
from logger import logger


def retry(max_attempts=3, delay=2):
    """
    Retry a function if it raises an exception.
    """

    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):

            for attempt in range(1, max_attempts + 1):

                try:
                    return func(*args, **kwargs)

                except Exception as e:

                    logger.warning(
                        f"Attempt {attempt}/{max_attempts} failed: {e}"
                    )

                    if attempt == max_attempts:
                        logger.error("Maximum retry attempts reached.")
                        raise

                    logger.info(f"Retrying in {delay} seconds...")
                    time.sleep(delay)

        return wrapper

    return decorator