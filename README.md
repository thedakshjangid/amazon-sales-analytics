# Amazon Sales Data Analytics & Inventory System

This repository contains the backend API and database schemas for the **Amazon Sales Data Analytics & Inventory System**, a robust data engineering project designed to manage inventory and provide actionable sales insights via ETL pipelines.

## Overview

The system bridges a Flask-driven REST API with a MySQL relational database to structure data movement, reduce manual tracking overhead, and validate incoming data streams. It is built with a focus on data quality, structured data movement, and automated reporting.

## Key Features

- **Relational Database Design**: Engineered a normalized MySQL schema for tracking inventory levels, product metadata, and Amazon sales records.
- **REST API (Flask)**: Secure and structured endpoints for data ingestion, ensuring that all data movement between the application layer and the database is validated.
- **Data Validation**: Implemented strict validation checks at the API layer to prevent dirty data from corrupting the sales analytics tables.
- **Power BI / Power Query Integration**: Raw sales datasets are ingested, cleaned, and consistency-checked using Power Query ETL transformations before being served to interactive Power BI dashboards.
- **SQL Exploratory Data Analysis (EDA)**: Complex SQL queries to identify data patterns, surface sales trends, and reconcile inventory discrepancies.

## Technologies Used

- **Backend**: Python, Flask
- **Database**: MySQL, SQLAlchemy
- **Data Analytics & ETL**: Power BI, Power Query, SQL
- **Data Engineering**: Data Validation, Data Reconciliation, Exploratory Data Analysis

## System Architecture

1. **Ingestion**: Raw sales and inventory data is pushed via the Flask REST API.
2. **Validation**: Python scripts validate data types, handle missing values, and execute reconciliation checks against existing inventory counts.
3. **Storage**: Validated data is committed to the MySQL database.
4. **ETL & Visualization**: Power BI connects to the MySQL instance, pulling data via Power Query for final cleaning and visualization.

## Setup Instructions

1. Clone the repository:
   ```bash
   git clone https://github.com/thedakshjangid/amazon-sales-analytics.git
   cd amazon-sales-analytics
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Initialize the database:
   ```bash
   mysql -u root -p < schema.sql
   ```

4. Run the Flask application:
   ```bash
   python app.py
   ```

## Future Enhancements
- Migration of the ETL pipeline to Databricks for distributed processing.
- Implementation of automated data quality checks using Great Expectations.
