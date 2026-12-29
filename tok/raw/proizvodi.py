# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE brzakorpa_dev.raw.raw_proizvodi AS
# MAGIC SELECT *,
# MAGIC        _metadata.file_name AS ime_fajla
# MAGIC FROM read_files('/Volumes/brzakorpa_dev/raw/fajlovi/proizvodi.csv', format => 'csv', sep => ';', header => true, inferColumnTypes => false, multiline => true);
