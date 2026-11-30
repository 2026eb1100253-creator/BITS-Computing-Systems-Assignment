# BITS Pilani – Computing Systems Assignment

## Mission 3 – Option 1: Does Workload Affect Performance?

### Project Overview

This project investigates how increasing the workload size affects the execution time of a Python program. The program calculates the sum of squares of integers using three different workload sizes. Each workload is executed three times, and the average execution time is calculated.

### System Configuration

- Device: HP Laptop 15-fd0xxx
- Processor: 13th Gen Intel Core i5-1335U
- Physical cores: 10
- Logical processors: 12
- RAM: 16 GB DDR4, 3200 MT/s
- Storage: NVMe SSD
- Operating system: Windows 11 Home Single Language, 25H2
- Python version: 3.12.10

### Requirements

- Python 3
- No additional libraries required

### How to Run

1. Download the workload_test.py file from this repository.
2. Open Command Prompt.
3. Navigate to the folder containing the downloaded file.
4. Execute the following command:

    python workload_test.py

5. Observe the execution times and average time for each workload.

### Experimental Results

All measurements were obtained by executing the program on my personal laptop. Execution times are measured in seconds.

| Workload | Run 1 | Run 2 | Run 3 | Average |
|---|---:|---:|---:|---:|
| 10,000 | 0.001474 | 0.001176 | 0.001317 | 0.001322 |
| 100,000 | 0.015974 | 0.013937 | 0.016168 | 0.015359 |
| 1,000,000 | 0.070120 | 0.071442 | 0.067564 | 0.069709 |

### Key Findings

- Execution time increased as workload size increased.
- The largest workload required the longest execution time.
- A 100-fold increase in workload resulted in approximately a 52.73-fold increase in average execution time.
- Execution time did not increase in exactly the same proportion as workload size.

### Computing Systems Concepts

This experiment demonstrates the relationship between computational workload, processor performance, operating system scheduling, memory and program execution.

The program uses a sequential loop with approximately linear time complexity, O(n).

### Limitations

Execution times may vary due to background processes, CPU clock speed, operating system scheduling and other system conditions. Only three trials were performed for each workload.

### Conclusion

The experimental results demonstrate that increasing computational workload increases execution time. Actual performance also depends on the system's operating conditions.

### AI Assistance

ChatGPT was used to assist with experimental design, Python code development, interpretation of results and documentation. The program was executed locally, and the reported measurements were obtained from the actual experiment.

### Academic Purpose

This project was developed as part of the BITS Pilani Computing Systems Graded Assignment 1.
