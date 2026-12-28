# NetWatch - Network Monitoring Dashboard

Developed by JaeQuan Burgess Davis

## Project Overview

NetWatch is a web-based network monitoring application
designed to monitor device connectivity, analyze network
latency, track availability, and display connectivity alerts.

The project demonstrates practical networking, software
development, database management, and troubleshooting skills
relevant to IT infrastructure and Network Operations Centers.

## Features

- Network connectivity monitoring using ICMP
- Automatic refresh every 10 seconds
- Device status dashboard
- Network latency measurements
- Historical performance graphs
- SQLite database storage
- Device availability percentages
- Network connectivity alerts

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- Chart.js
- Git

## Installation on macOS

Create a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
python3 app.py
```

Open your browser and visit:

http://127.0.0.1:5001

## Project Limitations

Network checks occur when the dashboard refreshes.
Availability is calculated from recorded ping results.
A failed ping does not necessarily indicate a service outage.
Chart.js requires internet access to load.

## Future Improvements

- Background network monitoring
- Email notifications
- Custom device management
- Cloud deployment
- User authentication

## Author

JaeQuan Burgess Davis