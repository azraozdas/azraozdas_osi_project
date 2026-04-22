# OSI Model Data Flow Visualization

A Python program that shows how data flows through all 7 layers of the OSI
(Open Systems Interconnection) model using a console-based simulation.

## Project Information
**Name:** Azra Ozdas  
**Matriculation Number:** 47786847  
**Project Title:** Visualizing Data Flow Through the OSI Model  
**Subject:** IT Platform  
**Task:** Mini Project  

## Overview
- Shows how a single message is encapsulated from Application → Physical.
- Then decapsulates the same data from Physical → Application.
- Console output displays each OSI layer step by step with transformations and validations.

## Features
- User enters a message.
- Encapsulation through every OSI layer:
  - Application: HTTP-like message formatting
  - Presentation: Base64 encryption and UTF-8 encoding
  - Session: random Session ID attachment
  - Transport: segmentation (10 characters), ports, and checksum
  - Network: IP addressing and packet creation
  - Data Link: MAC addressing and frame check sequence
  - Physical: conversion of data into binary
- Reverse decapsulation recovers the original message and verifies data integrity.

## Requirements
- Python 3.6 or higher  
- No external libraries needed (only Python standard library)

## How to Run

### Terminal
```bash
python osi_model_visualization.py
```

### IDE Run Button

1. Open `osi_model_visualization.py` in your IDE (PyCharm, VS Code, Thonny, Spyder, etc.).
2. Click the ▶️ Run / Start button.

In both cases the console will prompt you to enter a message and then display each OSI layer step by step.

## Project Structure

```
azraozdas_osi_project/
├── osi_model_visualization.py   # Main implementation
└── README.md                    # This file
```

## Notes

- Encapsulation order: Application → Presentation → Session → Transport → Network → Data Link → Physical.
- Decapsulation reverses that order automatically.
- No extra setup beyond Python itself.

