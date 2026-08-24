# YouTube Trends

`youtube_parser.py` collects the most popular YouTube videos for selected countries and saves them to an Excel workbook.

The script uses the YouTube Data API v3 endpoint `videos.list` with `chart=mostPopular`. It reads only public video data, so an API key is sufficient; OAuth is not required.

## What the script does

For every country in `COUNTRIES`, the script:

1. Requests up to `TOP_N` popular videos from YouTube.
2. Prints each video's title and view count to the console.
3. Adds the results to an Excel worksheet named `YouTube Trends`.
4. Saves the workbook in the local `output` folder.

Each report has a unique filename, for example:

```text
output/youtube_trends_2026-08-24_14-30-00.xlsx
```

The workbook contains these columns:

- Country
- Video title
- Publication date
- View count
- YouTube URL

## Requirements

- Python 3.9 or later
- A Google account and a Google Cloud project
- YouTube Data API v3 enabled for that project
- A YouTube Data API key

Install the Python packages:

```powershell
python -m pip install -r requirements.txt
```

## Run from PowerShell

Open PowerShell in the project directory and run:

```powershell
cd D:\Python\my_progs\Youtube_Trends
$env:YOUTUBE_API_KEY = "your_api_key"
python .\youtube_parser.py
```

`$env:YOUTUBE_API_KEY` exists only in the current PowerShell window. Set it again when opening a new terminal.

## Run from PyCharm

1. Open **Run → Edit Configurations**.
2. Select the configuration for `youtube_parser.py`.
3. In **Environment variables**, add:

   ```text
   YOUTUBE_API_KEY=your_api_key
   ```

4. Click **Apply**, then **OK**, and run the script.

Do not enter `$env:` in the PyCharm environment-variables field.

## Configuration

Update these constants in `youtube_parser.py` if needed:

| Constant | Purpose |
| --- | --- |
| `COUNTRIES` | Country names and their ISO 3166-1 alpha-2 codes. |
| `TOP_N` | Number of videos to request for each country. Valid range: 1–50. |
| `OUTPUT_DIR` | Folder where Excel reports are created. |

Example:

```python
COUNTRIES = {
    "Ukraine": "UA",
    "Poland": "PL",
}
TOP_N = 5
```

## Tests

Run the two unit tests without making a YouTube API request:

```powershell
python -m unittest discover -s tests -v
```

## Troubleshooting

| Message or symptom | Cause and solution |
| --- | --- |
| `No module named 'googleapiclient'` | Install the required packages using `python -m pip install -r requirements.txt`. |
| `No YOUTUBE_API_KEY` | Define the environment variable before starting the script, or add it to the PyCharm run configuration. |
| `HttpError 403` | Check that YouTube Data API v3 is enabled, the key is valid, restricted to this API, and the project has available quota. |
| No videos for a country | The API returned no trending videos for that region at that moment. |

## Security

Never store an API key inside `youtube_parser.py`, commit it to Git, or share it in screenshots or messages. Restrict the key to **YouTube Data API v3** in Google Cloud. If the key is exposed, delete it and create a replacement key.

## Project files

```text
Youtube_Trends/
├── .gitignore           # Git exclusions for reports, secrets, and cache files
├── requirements.txt     # Python dependencies
├── youtube_parser.py    # Application script
├── README.md            # Project documentation
├── tests/               # Unit tests
└── output/              # Generated Excel reports (created after the first run)
```
