import logging 
logging.basicConfig(
    filename="app.log",
    filemode="a",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s %(filename)s %(lineno)d "
)
a=10
logging.info("python started")
logging.debug(f"{a} hello")

try: result = 10 / 0 
except Exception: 
    logging.error("An error occurred")