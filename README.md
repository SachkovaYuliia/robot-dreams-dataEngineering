# Robot Dreams Data Engineering

## Sales ETL Pipeline (Job1 + Job2)

This project implements a two-stage ETL pipeline for downloading sales data from an external API, saving it locally in JSON format, and converting it into Avro format for further processing or analytics.

The project contains:

- **Job1:** Downloads sales data for a given date and saves it to local disk in JSON format.
- **Job2:** Converts raw JSON files from Job1 into Avro format using a predefined schema.
- **Full test suite** for BLL, DAL, and API layers.
