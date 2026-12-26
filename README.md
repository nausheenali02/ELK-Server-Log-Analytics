# ELK Server Log Analytics

A server log monitoring and analytics project built using the **ELK Stack (Elasticsearch, Logstash, and Kibana)**. It collects, processes, stores, and visualizes server log data through an interactive Kibana dashboard.

## Project Overview

The objective of this project is to analyze server activity and monitor important performance indicators, including:

- Total incoming requests
- Successful HTTP requests (2xx)
- Client errors (4xx)
- Server errors (5xx)
- Average response time
- Most frequently accessed endpoints
- Top client IP addresses
- Requests by HTTP method
- Requests by deployment environment

The project uses a generated dataset of **5,000 synthetic server log records**.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Generate synthetic server logs |
| Elasticsearch 8.17.4 | Store and index log records |
| Logstash 8.17.4 | Process and ingest log data |
| Kibana 8.17.4 | Visualize and analyze logs |
| Docker | Run the ELK services |
| JSON | Store log records and Elasticsearch queries |

## Project Structure

```text
ELK_Server_Log_Analytics/
│
├── dataset/
│   └── server_logs.json
│
├── logstash/
│   └── logstash.conf
│
├── queries/
│   └── elasticsearch_queries.json
│
├── dashboards/
│
├── documentation/
│
├── docker-compose.yml
├── generate_logs.py
├── requirements.txt
└── README.md
```

## System Architecture

The project follows this data pipeline:

```text
Python Log Generator
        |
        v
Synthetic Server Logs
        |
        v
     Logstash
        |
        v
  Elasticsearch
        |
        v
      Kibana
        |
        v
Interactive Analytics Dashboard
```

### How It Works

1. **Log Generation:** Python generates 5,000 synthetic server log records.
2. **Log Ingestion:** Logstash reads the JSON log file.
3. **Data Processing:** Logstash parses timestamps, converts numeric fields, and assigns log levels based on HTTP status codes.
4. **Data Storage:** Processed records are indexed in Elasticsearch under `server-logs`.
5. **Visualization:** Kibana connects to Elasticsearch through a data view and displays interactive visualizations.

## Dataset Description

The dataset contains the following fields:

| Field | Description |
|---|---|
| `@timestamp` | Date and time of the request |
| `ip_address` | Client IP address |
| `method` | HTTP request method |
| `endpoint` | Requested API endpoint |
| `status_code` | HTTP response status code |
| `response_time_ms` | Server response time in milliseconds |
| `user_agent` | Client browser or application information |
| `bytes_sent` | Response size in bytes |
| `environment` | Deployment environment |
| `request_id` | Unique request identifier |

## Kibana Dashboard

The dashboard is named **ELK Server Log Analytics Dashboard**.

It contains 11 visualizations:

1. Total Requests
2. Successful Requests (2xx)
3. Client Errors (4xx)
4. Server Errors (5xx)
5. Average Response Time
6. HTTP Status Code Distribution
7. Requests Over Time
8. Top 10 Client IP Addresses
9. Top 10 Endpoints by Request Count
10. Requests by HTTP Method
11. Requests by Environment

## Key Analysis Results

The following results were obtained from Elasticsearch aggregation and count queries:

| Metric | Result |
|---|---:|
| Total log records | 5,000 |
| Successful responses (2xx) | 3,158 |
| Redirect responses (3xx) | 127 |
| Client errors (4xx) | 1,155 |
| Server errors (5xx) | 560 |
| Average response time | 1,448.73 ms |

The HTTP status code categories reconcile to the total of 5,000 records.

## Elasticsearch Queries

The project includes reusable Elasticsearch queries in:

`queries/elasticsearch_queries.json`

These queries cover:

- Total log count
- Successful requests
- Client errors
- Server errors
- Average response time
- Top client IP addresses
- Top endpoints
- Requests by HTTP method
- Requests by environment

They can be executed in **Kibana → Dev Tools → Console**.

## Installation and Setup

### Prerequisites

- Python 3
- Docker Desktop
- Visual Studio Code (recommended)
- A web browser

### 1. Clone or Download the Project

```bash
git clone https://github.com/nausheenali02/ELK-Server-Log-Analytics
cd ELK_Server_Log_Analytics
```

If you already have the project locally, open its directory in Terminal.

### 2. Generate the Dataset

```bash
python generate_logs.py
```

This generates the synthetic server logs in `dataset/server_logs.json`.

### 3. Start the ELK Stack

Make sure Docker Desktop is running, then execute:

```bash
docker compose up -d
```

### 4. Verify Running Containers

```bash
docker compose ps
```

### 5. Verify Elasticsearch

Open:

`http://localhost:9200`

Or run:

```bash
curl http://localhost:9200
```

### 6. Open Kibana

Visit:

`http://localhost:5601`

Create or select the `server-logs*` data view using `@timestamp` as the time field.

### 7. Verify Indexed Records

```bash
curl "http://localhost:9200/server-logs/_count?pretty"
```

The expected record count is 5,000.

## Useful Docker Commands

Start services:

```bash
docker compose up -d
```

Check services:

```bash
docker compose ps
```

View logs:

```bash
docker compose logs -f
```

Stop services:

```bash
docker compose down
```

Stop services and remove containers:

```bash
docker compose down
```

The Elasticsearch data volume is retained when using the command above.

## Project Limitations

- The dataset contains synthetic data rather than real production server logs.
- The setup is intended for local demonstration and learning.
- Elasticsearch security is disabled in the local Docker configuration.
- The project does not currently include real-time production log collection.

## Future Enhancements

- Integrate real-time server log collection.
- Add alerts for abnormal error rates.
- Implement anomaly detection using machine learning.
- Monitor response-time patterns and unusual traffic.
- Add authentication and secure deployment.
- Deploy the ELK Stack on a cloud platform.

## Conclusion

This project demonstrates how the ELK Stack can be used to ingest, process, store, and visualize server logs. It provides practical experience with Docker-based deployment, Elasticsearch queries, Logstash processing pipelines, and Kibana dashboards for server monitoring and analytics.

---

**Project:** ELK Server Log Analytics  
**Dataset:** 5,000 synthetic server log records  
**Stack:** Elasticsearch, Logstash, Kibana, Python, Docker
