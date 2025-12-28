# 🧠 Burnout & Routine Analysis System

## 📌 Project Overview

This project is a **data-driven burnout and routine analysis system** built using **Python, Pandas, and Matplotlib**. It analyzes daily routines of **working students and early-career professionals** to estimate burnout risk and visualize how lifestyle factors influence mental well-being.

The system is inspired by **real-world academic and workplace surveys**, where routine data is collected and analyzed to support wellness decisions.

> ⚠️ **Disclaimer:** This project is for educational and analytical purposes only. It does **not** provide medical or clinical diagnoses.

---

## 🎯 Objectives

* Analyze daily routine patterns (work, sleep, stress, exercise, screen time)
* Compute a burnout score using behavioral logic
* Classify individuals into burnout categories
* Visually compare **manageable vs overstressed routines**
* Demonstrate applied data analysis using Python

---

## 🧪 Dataset Description

The dataset is a **simulated research-style CSV file**, modeled after surveys conducted in:

* Academic institutions
* Offices
* IT internships

### Key Features:

* `Work_Hours` – Daily working/study hours
* `Sleep_Hours` – Average sleep duration
* `Stress_Level` – Self-reported stress (1–10)
* `Exercise_Hours` – Daily physical activity
* `Screen_Time` – Daily screen exposure
* `Breaks_Per_Day` – Short rest intervals

This structure mirrors how real-world wellness data is collected via tools like **Google Forms**.

---

## 🧠 Burnout Scoring Logic

The burnout score is calculated using a **weighted behavioral model**:

* Increased burnout factors:

  * Work hours
  * Stress level
  * Screen time

* Reduced burnout factors:

  * Sleep
  * Exercise
  * Breaks

This logic reflects common findings in workplace and educational wellness research.

---

## 📊 Visualizations

The project generates the following charts:

1. **Bar Chart** – Burnout score per individual
2. **Pie Chart** – Distribution of burnout categories
3. **Line Graph Comparison** –

   * Manageable routine vs Overstressed routine
   * Shows how lifestyle balance affects burnout risk

These visuals help transform raw data into **clear, human-centered insights**.

---

## 📁 Project Structure

```
project/
│
├── data/
│   └── mental_health_data.csv
│
├── visuals/
│   ├── burnout_bar_chart.png
│   ├── burnout_pie_chart.png
│   └── routine_comparison_line.png
│
├── report/
│   └── burnout_report.csv
│
└── burnout_analysis.py
```

---

## 🛠 Technologies Used

* **Python 3**
* **Pandas** – data handling and analysis
* **Matplotlib** – data visualization

---

## 🚀 How to Run the Project

1. Clone or download the repository
2. Install required libraries:

   ```bash
   pip install pandas matplotlib
   ```
3. Run the analysis script:

   ```bash
   python burnout_analysis.py
   ```
4. View generated charts in the `visuals/` folder
5. Check the final report in the `report/` folder

---

## 📈 Real-World Relevance

This project demonstrates how data analytics can be applied to:

* Student wellness monitoring
* Workplace burnout awareness
* HR and academic research support

It reflects the **early stages of how wellness analytics tools are built** in industry.

---

## 🔮 Future Improvements

* Normalize data for fairer comparisons
* Add personalized wellness recommendations
* Integrate Google Forms for real data collection
* Extend analysis with machine learning models

---

## 👤 Author

**[Syeda Kaneez Fatima]**
Computer Science Student | Aspiring Data Scientist

---

⭐ *If you found this project insightful, feel free to star the repository and share feedback!*
