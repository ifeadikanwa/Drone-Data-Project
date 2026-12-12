cat > milestone-3/README.md <<'EOF'
# Drone Telemetry – Real-Time Big Data Analytics

COSC 473 – Big Data II
Eastern Michigan University | Fall 2026

## Project Overview

A real-time drone telemetry processing pipeline integrating physical drone sensors, simulated flight data, Apache Kafka, and Apache Spark Structured Streaming.

## Features

- Real-time physical and simulated drone telemetry collection.
- Kafka-based data ingestion and streaming.
- PySpark processing with 10-second aggregation windows.
- Flight speed estimation from three-dimensional position data.
- CSV storage and AWS S3 integration.
- Telemetry visualization using Pandas and Matplotlib.
- Unit testing for speed calculation.

## Architecture

Drone Sensors / Simulation
    -> Kafka Producer
    -> Kafka Topic (drone_telemetry)
    -> Spark Structured Streaming
    -> Aggregated CSV Data
    -> Visualization

## Technologies

Python, Apache Kafka, Apache Spark, PySpark,
AWS S3, Boto3, Pandas, Matplotlib, CoDrone EDU.

## Simulation Results

![Average Height](results/average_height.png)
![Average Battery](results/average_battery.png)
![Average Pitch](results/average_pitch.png)
![Average Roll](results/average_roll.png)
![Average Yaw](results/average_yaw.png)
EOF
