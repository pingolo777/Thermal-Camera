#!/bin/bash
sleep 5
source /home/Pi/Thermal_Camera/env/bin/activate
/home/Pi/Thermal_Camera/env/bin/python /home/Pi/Thermal_Camera/main.py > /home/Pi/Thermal_Camera/log.txt 2>&1
