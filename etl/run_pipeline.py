from etl.extract.extract import extract_data
from etl.transform.transform import transform_data
from etl.load.loader import load_data

def run():
    extract_data()
    transform_data()
    load_data()

if __name__ == "__main__":
    run()