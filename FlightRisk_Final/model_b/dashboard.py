from pathlib import Path
from fastapi.responses import FileResponse
from app import app

@app.get('/', include_in_schema=False)
def dashboard():
    return FileResponse(Path(__file__).with_name('FlightRisk_Dashboard.html'), media_type='text/html')
