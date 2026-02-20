# PoE Level Tracker

A lightweight Python app to monitor **Current Level** and **Area Level** in *Path of Exile*.  

## Features

- Updates levels every second from `LatestClient.txt`.  
- Displays status: `Ok` (green) or `Underlevel` (red).  
- Tracks all four Labs, changing color when levels are sufficient.  
- Dynamic icons: Gray → paused, Green → active & ok, Red → active & underlevel.  
- Start/Stop buttons to control updates.  

## Requirements

- Python 3.12+  
- PySide6  

## Usage

1. Place `gray.ico`, `green.ico`, `red.ico` in the same folder as the script.  
2. Run:  

```bash
python tracker.py
```
Or use the prebuilt .exe in the dist folder (Windows).
