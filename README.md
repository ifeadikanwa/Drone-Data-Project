# Drone Telemetry | Real-Time Big Data Analytics

Eastern Michigan University | COSC 473 – Big Data II | Fall 2026

## Project Overview

A collaborative drone telemetry system integrating physical drone sensors, cloud storage, distributed stream processing, and data visualization.

## Milestone 1 — Data Collection and Cloud Integration

- Physical drone sensor data collection.
- Flight speed estimation using three-dimensional position data.
- CSV generation and AWS S3 integration.
- Sensor monitoring and unit testing.

## Milestone 2 — Real-Time Distributed Stream Processing

- Extended the original implementation using Apache Kafka and Apache Spark.
- Developed physical and simulated drone telemetry producers.
- Implemented PySpark Structured Streaming consumers with 10-second aggregation windows.
- Generated visualizations for battery, altitude, pitch, roll, and yaw.

## Technologies

Python, Apache Kafka, Apache Spark, PySpark, AWS S3, Boto3, Pandas, Matplotlib, CoDrone EDU.

## Simulation Results

![Battery](milestone-2/results/average_battery.png)

![Altitude](milestone-2/results/average_height.png)

![Pitch](milestone-2/results/average_pitch.png)

![Roll](milestone-2/results/average_roll.png)

![Yaw](milestone-2/results/average_yaw.png)
