# Smart Home IoT Monitor

A simulated ESP32 sends temperature and humidity to a web dashboard, with an alert above 30 C.

## Architecture
```mermaid
flowchart LR
  A[ESP32 + DHT22 in Wokwi] -->|MQTT| B[HiveMQ public broker]
  B -->|MQTT| C[Flask backend in Docker]
  C --> D[(SQLite volume)]
  E[Web dashboard in nginx] -->|HTTP /api/latest| C
```

Topic: `daarsh1104/smarthome/sensor`

Payload: `{"temperature":25.0,"humidity":40.0,"alert":false}`

The data is simulated. The public broker is used because online Wokwi cannot reach a broker on my laptop.

## Requirements
Docker Desktop, Git, a Wokwi account. Python 3.12 or newer for local tests.

## Run
1. In the project folder: `docker compose up -d --build`
2. Check: `docker compose ps` (backend should be healthy)
3. Create a Wokwi ESP32 project with the files in `firmware/`, then press play
4. Open http://localhost:8081
5. Stop: `docker compose down`

## Test
    pip install -r backend/requirements.txt
    python -m pytest backend -v

GitHub Actions runs the tests and builds the Docker images on every push and pull request.

## Demonstration
Show a normal reading, raise the Wokwi temperature above 30 C, then show the red LED and the dashboard alert.

## Screenshots
See `docs/screenshots`.

## Contribution
Individual project: firmware, backend, dashboard, Docker, CI and documentation.

## Data flow
The ESP32 reads the DHT22 every 3 seconds and publishes JSON over MQTT. The Flask backend subscribes, saves each reading in SQLite and serves the latest one. The dashboard requests it every 3 seconds.

## Troubleshooting
- Firmware files were committed empty: saved the code and committed a fix.
- Backend files were missing on the Docker branch: restored them from `feature/dashboard`.
- Port 8080 was already in use: moved the dashboard to port 8081.
