# Modern Lakehouse Pipeline with Delta Live Tables

This repository contains a **modern lakehouse architecture** implementation using **Delta Live Tables (DLT)** to process **real-time streaming data** from multiple sources and create **analytical datasets** for **business intelligence and reporting**.

## Pipeline Overview
This pipeline implements a modern lakehouse architecture using Delta Live Tables to process streaming data from multiple sources and create analytical datasets for business intelligence and reporting.

##  Architecture Components

| Layer       | Purpose |
|-------------|---------|
| **Bronze**  | Raw data ingestion from multiple streaming sources |
| **Silver**  | Cleaned and standardized datasets with applied business logic |
| **Gold**    | Aggregated, analytics-ready tables for BI dashboards & reporting |

![Pipeline Architecture](./pipeline.png)
Delta Live Tables Pipeline Architecture - Real-time data processing from bronze to gold layers


## Features

Real-time Processing: Streaming tables for continuous data ingestion
Data Quality Enforcement: Built-in expectations with fail/drop/warn policies
Automated Testing: Continuous data quality monitoring and alerts
Scalable Architecture: Auto-scaling compute resources
Declarative Design: Infrastructure as code approach
Star Schema: Dimensional modeling for analytics workloads
Data Lineage: Complete visibility into data transformations


## Technologies Used

Databricks Delta Live Tables

Apache Spark

Delta Lake

Python / SQL

Databricks Workflows

BI Tool Integration 


## 📂 Pipeline Flow

```mermaid
graph TD
    A[Raw Data Sources] --> B[Bronze Layer: Streaming Tables]
    B --> C[Silver Layer: Cleaned & Standardized Views]
    C --> D[Gold Layer: Business Analytics Tables]
    D --> E[BI Dashboards & Reporting]
