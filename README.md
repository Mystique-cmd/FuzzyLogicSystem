# Fuzzy Logic Irrigation System

This project implements a fuzzy logic system to determine the optimal amount of water to irrigate crops based on soil moisture, temperature, and humidity.

## Live Link

[https://fuzzylogicsystem-njaasxkrhcmiljkq7jzjmm.streamlit.app/]

## Requirements

*   Python 3
*   NumPy
*   scikit-fuzzy
*   Streamlit
*   Plotly

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install the required libraries:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

This project now includes a Streamlit application for interactive use.

To run the Streamlit application:

```bash
streamlit run app.py
```

This command will start the Streamlit server and open the application in your default web browser. You can then interact with the application to get the recommended irrigation level based on the input parameters and visualize the fuzzy logic system.

## Fuzzy Logic System

### Input Variables

*   **Soil Moisture (`soil_moisture`)**:
    *   **Universe**: 0 to 100%
    *   **Fuzzy Sets**:
        *   `dry`: Trapezoidal membership function [0, 0, 20, 40]
        *   `moist`: Triangular membership function [30, 50, 70]
        *   `wet`: Trapezoidal membership function [60, 80, 100, 100]

*   **Temperature (`temperature`)**:
    *   **Universe**: 0 to 50°C
    *   **Fuzzy Sets**:
        *   `cold`: Trapezoidal membership function [0, 0, 10, 20]
        *   `warm`: Triangular membership function [15, 25, 35]
        *   `hot`: Trapezoidal membership function [30, 40, 50, 50]

*   **Humidity (`humidity`)**:
    *   **Universe**: 0 to 100%
    *   **Fuzzy Sets**:
        *   `low`: Trapezoidal membership function [0, 0, 25, 50]
        *   `medium`: Triangular membership function [40, 60, 80]
        *   `high`: Trapezoidal membership function [70, 90, 100, 100]

### Output Variable

*   **Irrigation (`irrigation`)**:
    *   **Universe**: 0 to 100 (represents the irrigation level)
    *   **Fuzzy Sets**:
        *   `low`: Trapezoidal membership function [0, 0, 20, 40]
        *   `medium`: Triangular membership function [30, 50, 70]
        *   `high`: Trapezoidal membership function [60, 80, 100, 100]

### Rules

The fuzzy logic system uses the following rules to determine the irrigation level:

1.  IF `soil_moisture` is `dry` AND (`temperature` is `hot` OR `temperature` is `warm`) THEN `irrigation` is `high`.
2.  IF `soil_moisture` is `moist` AND `temperature` is `hot` THEN `irrigation` is `high`.
3.  IF `soil_moisture` is `dry` AND `temperature` is `cold` THEN `irrigation` is `medium`.
4.  IF `soil_moisture` is `moist` AND `temperature` is `warm` AND `humidity` is `low` THEN `irrigation` is `medium`.
5.  IF `soil_moisture` is `moist` AND `temperature` is `warm` AND `humidity` is `medium` THEN `irrigation` is `medium`.
6.  IF `soil_moisture` is `moist` AND `temperature` is `warm` AND `humidity` is `high` THEN `irrigation` is `low`.
7.  IF `soil_moisture` is `wet` THEN `irrigation` is `low`.
8.  IF `humidity` is `high` THEN `irrigation` is `low`.
9.  IF `soil_moisture` is `moist` AND `temperature` is `cold` THEN `irrigation` is `low`.
