# Enterprise AI Adoption & ROI Dashboard 🚀

![Dashboard Preview](asset/dash1.png)
![Dashboard Preview](asset/dash2.png)

## 📌 Project Overview
The **Enterprise AI Adoption & ROI Dashboard** is a data-driven web application built with Streamlit and Python. It is designed to help organizations monitor internal AI tool utilization, analyze cost-efficiency, and track the overall business impact across various departments. 

This project serves as a comprehensive demonstration of data processing, synthetic data generation, and interactive data visualization techniques, making it an excellent portfolio piece for a Data Analyst or Business Intelligence role.

## 🎯 Key Features
- **KPI Tracking**: High-level metrics tracking Total Provisioned Licenses, Active Utilization Rate, Total Hours Saved, and Total License Cost.
- **Interactive Visualizations**:
  - **Adoption by Department**: Grouped bar chart comparing active, provisioned, and suspended licenses across departments.
  - **Efficiency Impact by Tool**: Pie chart breaking down estimated hours saved by AI tool (e.g., MS Copilot, ChatGPT Enterprise, Claude for Work).
  - **License Spend**: Horizontal bar chart detailing monthly costs per department.
  - **Time Savings Trend**: Line chart tracking the trend of hours saved over a 6-month period.
- **Dynamic Filtering**: Sidebar controls allowing users to slice data by Month, Department, and specific AI Tools.
- **Raw Data Viewer**: An expandable section to inspect the filtered dataset directly.

## 🛠️ Technology Stack
- **Python**: Core programming language.
- **Streamlit**: Web framework for building the interactive dashboard UI.
- **Pandas & NumPy**: Data manipulation, aggregation, and synthetic data generation.
- **Plotly**: Creating rich, interactive, and aesthetically pleasing visualizations (`plotly.express` and `plotly.graph_objects`).

## 📁 Project Structure
```text
AI_Dashboard_App/
│
├── app.py                  # Main Streamlit dashboard application
├── requirements.txt        # Python package dependencies
├── ai_adoption_data.csv    # Dataset
└── asset/                  # Directory for images and static assets
```

## 🚀 Getting Started

### Prerequisites
Ensure you have Python 3.8+ installed. 

### 1. Clone the repository
```bash
git clone <your-github-repo-url>
cd AI_Dashboard_App
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Generate the Dataset
Run the data generation script to create a fresh `ai_adoption_data.csv` file with 2,000 records spanning the last 6 months.
```bash
python generate_data.py
```

### 4. Run the Dashboard
Launch the Streamlit app to view the dashboard in your browser.
```bash
streamlit run app.py
```

## 📊 Data Generation Details
The `generate_data.py` script mimics realistic enterprise scenarios with the following parameters:
- **Departments**: Sales, R&D, HR, IT, Marketing, Finance, Operations (with customized distribution weights).
- **AI Tools**: MS Copilot, ChatGPT Enterprise, Claude for Work (each with distinct monthly costs).
- **Metrics Calculated**: Days active in a month, prompts generated, and a realistic estimation of hours saved based on prompt volume.

## 💼 Business Value & Use Case
This project addresses a critical, modern business need: quantifying the return on investment (ROI) for enterprise AI tools. By analyzing utilization rates against license costs and time saved, decision-makers can identify under-utilized resources, champion successful adoptions, and optimize their technology budgets.


## 📬 Contact / About Me
- Name: Jecab Ramesh Yadav
- LinkedIn: [www.linkedin.com/in/jecab-yadav](https://www.linkedin.com/in/jecab-yadav)


