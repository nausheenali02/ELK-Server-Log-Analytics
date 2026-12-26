# ELK Server Log Analytics — Project Report

## 1. Introduction

Server logs contain valuable information about application activity, request patterns, errors, and system performance. Analyzing these logs helps identify application issues, understand traffic patterns, and monitor server behavior.

The **ELK Server Log Analytics** project demonstrates how the ELK Stack — Elasticsearch, Logstash, and Kibana — can be used to process, store, search, and visualize server log data.

The project uses Python to generate a synthetic dataset containing 5,000 server log records. Logstash processes the records, Elasticsearch stores them, and Kibana provides an interactive dashboard for analysis.

## 2. Project Objectives

The main objectives are:

- Generate a structured server log dataset.
- Configure a log ingestion pipeline using Logstash.
- Store and index processed records in Elasticsearch.
- Perform data analysis using Elasticsearch queries.
- Create an interactive Kibana dashboard.
- Monitor HTTP response codes and server response times.
- Identify frequently accessed endpoints and client IP addresses.
- Analyze traffic across HTTP methods and deployment environments.

## 3. Technologies Used

| Technology | Version / Details | Purpose |
|---|---|---|
| Python | Python 3 | Synthetic log generation |
| Elasticsearch | 8.17.4 | Log storage and indexing |
| Logstash | 8.17.4 | Log ingestion and processing |
| Kibana | 8.17.4 | Data exploration and visualization |
| Docker | Docker Compose | Containerized ELK deployment |
| JSON | JSON format | Dataset and query configuration |

## 4. System Architecture

The system follows a pipeline-based architecture:

**Python → JSON Dataset → Logstash → Elasticsearch → Kibana Dashboard**

### 4.1 Python Log Generator

The Python script `generate_logs.py` generates 5,000 synthetic server log records.

Each record contains request information such as timestamp, client IP address, HTTP method, endpoint, status code, response time, and environment.

### 4.2 Logstash Processing

Logstash reads the JSON file from the project dataset directory.

The pipeline performs the following operations:

1. Reads the JSON records using the file input plugin.
2. Parses JSON data.
3. Processes timestamps into the Elasticsearch date field.
4. Converts status codes and byte counts into integer values.
5. Converts response time into a numeric value.
6. Assigns a log level based on the HTTP status code:
   - INFO for status codes below 400.
   - WARNING for status codes from 400 to 499.
   - ERROR for status codes from 500 onwards.
7. Sends processed records to Elasticsearch.

The request ID is used as the Elasticsearch document ID.

### 4.3 Elasticsearch Storage

Elasticsearch stores the processed records in an index named:

`server-logs`

It provides search and aggregation capabilities for analyzing the dataset.

The indexed records can be accessed through Elasticsearch APIs and Kibana Dev Tools.

### 4.4 Kibana Visualization

Kibana connects to Elasticsearch through a data view named `Server Logs`, using the index pattern `server-logs*`.

The timestamp field `@timestamp` is configured as the time field.

Kibana is used to explore records, execute queries, and create the analytics dashboard.

## 5. Dataset Description

The project uses a synthetic dataset containing **5,000 server log records**.

### Dataset Fields

| Field | Description |
|---|---|
| `@timestamp` | Timestamp of the request |
| `ip_address` | Client IP address |
| `method` | HTTP method |
| `endpoint` | Requested endpoint |
| `status_code` | HTTP response status code |
| `response_time_ms` | Response time in milliseconds |
| `user_agent` | Browser or application information |
| `bytes_sent` | Number of response bytes |
| `environment` | Deployment environment |
| `request_id` | Unique request identifier |

The dataset represents requests across different HTTP methods, endpoints, client IP addresses, and environments such as production and staging.

**Note:** The records are synthetically generated for demonstration purposes and do not represent actual production traffic.

## 6. Implementation

### 6.1 Dataset Generation

The script `generate_logs.py` creates the server log records and saves them to:

`dataset/server_logs.json`

The generated dataset contains 5,000 records.

### 6.2 Docker-Based ELK Deployment

Docker Compose is used to run the three ELK services:

- Elasticsearch: port 9200
- Kibana: port 5601
- Logstash: configured for log ingestion and pipeline monitoring

The services use version 8.17.4 images.

### 6.3 Log Ingestion

The Logstash configuration is stored in:

`logstash/logstash.conf`

It reads the generated JSON dataset, applies transformations, and sends records to the Elasticsearch `server-logs` index.

### 6.4 Data Verification

Elasticsearch was verified using its REST API.

The following request checks the number of indexed records:

```http
GET server-logs/_count
```

**Result:** 5,000 records.

## 7. Elasticsearch Query Analysis

Several Elasticsearch queries were executed through Kibana Dev Tools.

### 7.1 Total Server Logs

```http
GET server-logs/_count
```

Result: 5,000 records.

### 7.2 Successful Requests (2xx)

```http
GET server-logs/_count
{
  "query": {
    "range": {
      "status_code": {
        "gte": 200,
        "lt": 300
      }
    }
  }
}
```

Result: 3,158 requests.

### 7.3 Client Errors (4xx)

```http
GET server-logs/_count
{
  "query": {
    "range": {
      "status_code": {
        "gte": 400,
        "lt": 500
      }
    }
  }
}
```

Result: 1,155 requests.

### 7.4 Server Errors (5xx)

```http
GET server-logs/_count
{
  "query": {
    "range": {
      "status_code": {
        "gte": 500,
        "lt": 600
      }
    }
  }
}
```

Result: 560 requests.

### 7.5 Average Response Time

```http
GET server-logs/_search
{
  "size": 0,
  "aggs": {
    "average_response_time": {
      "avg": {
        "field": "response_time_ms"
      }
    }
  }
}
```

Result: Approximately 1,448.73 milliseconds.

### 7.6 Top IP Addresses

A terms aggregation on `ip_address.keyword` identifies the client IP addresses generating the highest number of requests.

### 7.7 Top Endpoints

A terms aggregation on `endpoint.keyword` identifies the most frequently accessed endpoints.

### 7.8 Requests by HTTP Method

A terms aggregation on `method.keyword` groups requests by HTTP method.

### 7.9 Requests by Environment

A terms aggregation on `environment.keyword` compares requests across deployment environments.

The complete reusable query collection is available in:

`queries/elasticsearch_queries.json`

## 8. Kibana Dashboard

The project includes an interactive dashboard named:

**ELK Server Log Analytics Dashboard**

It contains 11 visualizations.

| No. | Visualization | Purpose |
|---:|---|---|
| 1 | Total Requests | Displays total request count |
| 2 | Successful Requests (2xx) | Displays successful HTTP responses |
| 3 | Client Errors (4xx) | Displays client-side errors |
| 4 | Server Errors (5xx) | Displays server-side errors |
| 5 | Average Response Time | Displays average response time |
| 6 | HTTP Status Code Distribution | Shows the distribution of response codes |
| 7 | Requests Over Time | Shows request trends over time |
| 8 | Top 10 Client IP Addresses | Identifies high-traffic client IPs |
| 9 | Top 10 Endpoints by Request Count | Identifies frequently accessed endpoints |
| 10 | Requests by HTTP Method | Compares HTTP methods |
| 11 | Requests by Environment | Compares production and staging traffic |

The dashboard provides a consolidated view of server activity and helps users explore traffic patterns and errors.

## 9. Key Results and Observations

The Elasticsearch analysis produced the following results:

| Metric | Value |
|---|---:|
| Total requests | 5,000 |
| Successful responses (2xx) | 3,158 |
| Redirect responses (3xx) | 127 |
| Client errors (4xx) | 1,155 |
| Server errors (5xx) | 560 |
| Average response time | 1,448.73 ms |

### Observations

1. Successful 2xx responses account for the largest response category.
2. Client and server errors can be examined separately to understand different types of request failures.
3. The average response time provides an overall performance indicator.
4. Endpoint aggregations help identify frequently accessed application routes.
5. HTTP method and environment aggregations provide an overview of request distribution.

The response categories reconcile to the total dataset:

3,158 + 127 + 1,155 + 560 = 5,000.

## 10. Project Directory Structure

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
│   └── project_report.md
│
├── docker-compose.yml
├── generate_logs.py
├── requirements.txt
└── README.md
```

## 11. Limitations

- The project uses synthetic rather than real production logs.
- The current setup is designed for local execution and demonstration.
- Elasticsearch security is disabled in the local configuration.
- The project does not currently include automated alerting or machine learning-based anomaly detection.

## 12. Future Scope

The project can be extended through:

- Real-time log ingestion from live applications.
- Automated alerts for high error rates.
- Machine learning-based anomaly detection.
- Advanced monitoring of response-time trends.
- Role-based access and secure Elasticsearch configuration.
- Cloud deployment and centralized monitoring.
- Integration with additional monitoring and reporting tools.

## 13. Conclusion

The ELK Server Log Analytics project demonstrates an end-to-end log analytics workflow using Python, Docker, Logstash, Elasticsearch, and Kibana.

It provides practical experience in generating structured data, configuring ingestion pipelines, indexing records, writing Elasticsearch queries, and building interactive dashboards.

The resulting dashboard helps summarize server activity, analyze HTTP responses, monitor response times, and identify traffic patterns.

---

**Project Name:** ELK Server Log Analytics  
**Dataset Size:** 5,000 synthetic records  
**ELK Version:** 8.17.4  
**Primary Output:** Interactive Kibana dashboard  
**Status:** Local implementation and data verification completed
