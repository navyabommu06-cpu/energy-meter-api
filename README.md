###### \# Energy Meter Data API

###### 

###### A small backend project that simulates smart electricity meters sending readings to an API. The API stores the readings, shows usage summaries and flags high usage.

###### 

###### \## Features

###### 

###### \- Receive meter readings (meter ID, timestamp, power in kW) through a REST API

###### \- Store readings in a SQLite database

###### \- View all readings for a meter

###### \- Get a summary for a meter: total readings, average kW and peak kW

###### \- List high-usage alerts above a limit (default 5 kW)

###### \- A simulator script that sends random readings every 3 seconds

###### \- Runs in a Docker container

###### 

###### \## Tech Stack

###### 

###### Python, FastAPI, SQLite, Docker, Git/GitHub

###### 

###### \## API Endpoints

###### 

###### | Method | Endpoint | Description |

###### |--------|----------|-------------|

###### | POST | `/readings` | Save a new reading |

###### | GET | `/readings/{meter\_id}` | List all readings for a meter |

###### | GET | `/meters/{meter\_id}/summary` | Total readings, average and peak kW |

###### | GET | `/alerts?limit\_kw=5` | Readings above the limit |

###### 

###### Example request body for `POST /readings`:

###### 

###### ```json

###### {

###### &#x20; "meter\_id": "M001",

###### &#x20; "ts": "2026-12-01T10:00:00",

###### &#x20; "kw": 2.5

###### }

###### ```

###### 

###### \## How to Run

###### 

###### \### Option 1: Run with Docker

###### 

###### ```

###### docker build -t energy-meter-api .

###### docker run -p 8000:8000 energy-meter-api

###### ```

###### 

###### \### Option 2: Run locally

###### 

###### ```

###### python -m venv venv

###### venv\\Scripts\\activate

###### pip install -r requirements.txt

###### uvicorn main:app --reload

###### ```

###### 

###### Then open http://127.0.0.1:8000/docs to try the API in your browser.

###### 

###### \### Run the meter simulator

###### 

###### In a second terminal, with the server running:

###### 

###### ```

###### pip install requests

###### python simulator.py

###### ```

###### 

###### \## Project Structure

###### 

###### ```

###### main.py            API and database code

###### simulator.py       Simulated meter that sends readings

###### requirements.txt   Python packages for the API

###### Dockerfile         Instructions to build the Docker image

###### ```

###### 

###### \## What I Learned

###### 

###### \- Building REST APIs with FastAPI

###### \- Saving and querying data with SQLite

###### \- Packaging an application with Docker

###### \- Using Git and GitHub to track my work

