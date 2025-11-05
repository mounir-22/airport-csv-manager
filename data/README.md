# Sample Data Documentation

## Overview
This folder contains sample data files for testing the Airport CSV Manager application.

## Files

### `sample_data.csv`
Main dataset containing airport operations and safety metrics tracking.

**Description**: Daily tracking of various airport ground operations safety protocols and equipment status.

**Columns**:
- `date`: Date of the recorded observations (YYYY-MM-DD format)
- `Guideman`: Number of guideman protocol incidents
- `Handrails`: Handrail safety violations count
- `Sous effectif`: Understaffing incidents
- `Etat des Equipements`: Equipment status issues
- `3 points de contacts`: Three-point contact violations
- `Chocks`: Wheel chock placement issues
- `Stagging`: Staging area violations
- `Placement Plot`: Plot placement errors
- `Distance PE >< Dolly`: Distance violations between PE and dolly
- `Klaxon`: Klaxon/warning system failures
- `Retard FHP`: FHP delay incidents
- `Ceinture`: Safety belt violations
- `Sortie du compartiment`: Compartment exit protocol violations
- `Vitesse`: Speed limit violations
- `Locks oublie`: Forgotten lock incidents
- `CCD`: CCD system issues
- `Test de stop`: Stop test failures
- `Ok All Clear`: All clear protocol violations
- `Contact Avion`: Aircraft contact incidents
- `Check des regletes PE`: PE ruler check failures
- `Cargo Checklist`: Cargo checklist violations
- `Formateur Present`: Trainer presence requirements
- `Autres`: Other incidents

**Data Range**: October 2024 (31 days)
**Format**: Comma-separated values (CSV)
**Encoding**: UTF-8

## Usage

This sample data is used to:
1. Test the application's CSV editing capabilities
2. Demonstrate report generation features
3. Validate data visualization functions
4. Provide examples for new users

## Privacy & Security

This sample data contains only anonymized operational metrics and does not include:
- Personal identifiable information (PII)
- Sensitive airport security details
- Proprietary operational procedures
- Real incident data

## Customization

Users can replace this sample data with their own CSV files following the same structure, or modify the application to work with different column layouts.