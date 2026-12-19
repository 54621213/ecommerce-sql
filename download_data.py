from pathlib import Path
import requests
import io, zipfile

URL = "https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip"
DEST = Path(__file__).resolve().parent / "data" / "raw" / "online_retail_ii.xlsx"


def main():
    response = requests.get(URL, timeout=(20, 120))
    response.raise_for_status()
    data = response.content
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        workbook = next(n for n in archive.namelist() if n.lower().endswith('.xlsx'))
        data = archive.read(workbook)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_bytes(data)
    print(DEST)


if __name__ == "__main__":
    main()
