

import logging
import requests

# Configure logging
logging.basicConfig(
    filename="pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def extract(url):
    try:
        logging.info("Starting API request")
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        logging.info("API request successful")
        return response.json()

    except requests.exceptions.Timeout:
        logging.error("Request timed out")
        raise

    except requests.exceptions.RequestException as e:
        logging.error(f"Request failed: {e}")
        raise


if __name__ == "__main__":
    logging.info("Pipeline started")

    try:
        data = extract("https://jsonplaceholder.typicode.com/posts")
        print(f"Fetched {len(data)} records")

    except Exception:
        logging.critical("Pipeline stopped due to failure")

    else:
        logging.info("Pipeline completed successfully")