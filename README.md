# Fuzzy Logic Irrigation System

This project implements a fuzzy logic system to determine the optimal amount of water to irrigate crops based on soil moisture, temperature, and humidity.

## Requirements

*   Python 3
*   NumPy
*   scikit-fuzzy
*   Matplotlib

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

Run the `fuzzy_irrigation.py` script with the following command-line arguments:

```bash
python3 fuzzy_irrigation.py --soil-moisture <value> --temperature <value> --humidity <value>
```

*   `--soil-moisture`: The soil moisture level (0-100%).
*   `--temperature`: The temperature in Celsius (0-50°C).
*   `--humidity`: The humidity level (0-100%).

## Example

```bash
python3 fuzzy_irrigation.py --soil-moisture 35 --temperature 32 --humidity 30
```

**Output:**

```
Recommended Irrigation Level: 66.23456790123457
Output graph saved to irrigation_output.png
```

## Output Graph

The script will generate an output graph named `irrigation_output.png` that visualizes the fuzzy logic control system's output. The graph shows the membership functions for the `irrigation` variable and the defuzzified output value.

![Irrigation Output Graph](irrigation_output.png)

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
