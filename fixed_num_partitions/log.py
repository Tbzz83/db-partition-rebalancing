import logging
import sys

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

_handler = logging.StreamHandler(sys.stdout)
_handler.setFormatter(
    logging.Formatter("%(asctime)s %(name)s (%(levelname)s) %(message)s")
)
logger.addHandler(_handler)
