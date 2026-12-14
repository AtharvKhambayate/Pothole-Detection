# RoadWatch – Smart Pothole Monitoring System

Flask application for administering GPS pothole reports from STM32/MPU6050/NEO-6M devices connected through an ESP8266. It includes a protected admin workspace, Leaflet map, repair workflow, notifications, CSV export, analytics, and a JSON hardware endpoint.

## Requirements

- Python 3.10 or later (tested with Python 3.11)
- Internet access in the browser for Bootstrap, Chart.js, Leaflet, map tiles, and web fonts

## Windows setup

Open PowerShell in this project folder:

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

For a local development run, the values in `.env.example` work as-is. Replace `SECRET_KEY`, `DEVICE_API_KEY`, and `ADMIN_PASSWORD` before exposing the app to a network. Keep `.env` private; it is excluded from Git.

Initialize the SQLite database and create the administrator:

```powershell
python -m flask --app run.py init-db --seed-demo
```

`--seed-demo` is optional. It creates a small set of **simulated** records, all visibly tagged `DEMO`; the coordinates and acceleration values are not real hardware readings. Omit the option for an empty database. Re-running initialization does not duplicate the demo set or replace the existing administrator password.

Run the app:

```powershell
python run.py
```

Open <http://127.0.0.1:5000>.

### Local administrator

- Email: `admin@roadwatch.local`
- Password: `RoadWatch!2026`

These are development-only credentials. Change the password in Settings and set a private `ADMIN_PASSWORD` before initializing a new deployment. Passwords are stored as Werkzeug hashes, not plaintext.

## Hardware API

Send `POST /api/potholes` with `Content-Type: application/json` and the configured API key in `X-API-Key`. The device key is set in `.env` as `DEVICE_API_KEY`.

```json
{
  "device_id": "STM32_001",
  "latitude": 18.5211,
  "longitude": 73.8512,
  "acceleration_x": 1.25,
  "acceleration_y": 0.85,
  "acceleration_z": 2.4,
  "detection_status": "Pothole Detected"
}
```

The coordinates above are illustrative only. Send actual GPS fixes from the device. Values must be finite numbers and latitude/longitude must be within valid ranges. Each accepted report gets a generated ID and server timestamp, starts at `Newly Detected`, and generates an in-app notification. Exact matching live readings from the same device within 60 seconds are acknowledged as duplicates instead of inserted again.

Example PowerShell request:

```powershell
$headers = @{ "X-API-Key" = "dev-device-key-change-me" }
$body = @{
  device_id = "STM32_001"
  latitude = 18.5211
  longitude = 73.8512
  acceleration_x = 1.25
  acceleration_y = 0.85
  acceleration_z = 2.4
  detection_status = "Pothole Detected"
} | ConvertTo-Json
Invoke-RestMethod -Uri http://127.0.0.1:5000/api/potholes -Method Post -Headers $headers -ContentType "application/json" -Body $body
```

Success returns HTTP `201` with the generated `pothole_id`; a duplicate returns HTTP `200`. Invalid JSON/fields/coordinates return HTTP `400`; an absent or incorrect API key returns HTTP `401`.

## Features

- Admin login/logout, hashed passwords, session-protected pages, and CSRF validation on browser form submissions.
- Dashboard counts, seven-day chart, recent reports, and unread notification badge.
- OpenStreetMap/Leaflet pins with status colors, sensor and timestamp popups, Google Maps links, and status/source filters.
- Search/date/status-filtered records, repair status updates, confirmed deletion, record detail, and CSV export.
- Daily, weekly, and monthly analytics plus repair status distribution.
- Local notifications with single/all mark-as-read actions.
- Account name/password settings. Email notification delivery is intentionally not required.

## Database and deployment

SQLite is used by default at Flask's instance database path (`instance/roadwatch.db`). SQLAlchemy models use portable scalar types and relationships. For PostgreSQL, install a PostgreSQL driver (for example `psycopg[binary]`) and set `DATABASE_URL` to a SQLAlchemy PostgreSQL URL. Use a production WSGI server, HTTPS, private random secrets, and a deployment-grade admin/API-key rotation process before network deployment. The built-in Flask development server is for local development only.