# LinkedIn Network Analysis

A comprehensive data analysis and graph visualization project for LinkedIn connection data. This project processes LinkedIn profile datasets and extracts insights using Data Analytics, Exploratory Data Analysis (EDA), and Network Graph theories.

## 🌟 Features

- **Exploratory Data Analysis (EDA):** Understand the distribution of profile types, skills, connections, and followers using libraries like Pandas, Matplotlib, and Seaborn.
- **Interactive Visualizations:** Utilize Plotly for interactive line, bar, and area charts of network connections.
- **Graph Centralities & Network Analysis:** Uses `networkx` to build a graph of profiles and calculates key metrics like:
  - Degree Centrality
  - Betweenness Centrality
  - Closeness Centrality
  - PageRank
  - Eigenvector Centrality
- **Network Visualizations:** Generate interconnected graphs of LinkedIn users based on connection similarities using `spring_layout` and `kamada_kawai_layout`.
- **Experience Parsing:** Extracts and calculates total career duration in months/years from textual experience fields.

## 📂 Project Structure

- `LinkedIn_Network_Analysis.ipynb`: The main Jupyter Notebook containing the full analysis pipeline, including data cleaning, EDA, and network graph visualizations.
- `requirements.txt`: Python dependencies required to run the project.
- `.gitignore`: Standard git ignore file for Python.
- `tests/`: Directory containing test scripts for data parsing and calculation logic.

## 🛠️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd <your-repo-folder>
   ```

2. **Install dependencies:**
   It is recommended to use a virtual environment.
   ```bash
   pip install -r requirements.txt
   ```

3. **Provide Dataset:**
   Place your LinkedIn dataset file in the root directory and name it `Final_Dataset.xlsx` (or modify the `file_path` variable in the notebook to match your file's name). The dataset should ideally contain columns like:
   - `Full Name`
   - `Connections`
   - `Followers`
   - `Skills`
   - `Experiences`
   - `Label(type of profile)`

4. **Run the Notebook:**
   ```bash
   jupyter notebook LinkedIn_Network_Analysis.ipynb
   ```
   Or open it in Google Colab/VS Code Jupyter extension.

## 🧪 Testing

To ensure the utility functions (like experience duration parsing) work correctly, you can run the test suite:

```bash
pytest tests/
```

## 📈 Example Visualizations

- **Connections Distribution:** Histograms showing the spread of followers and connections.
- **Top Skills:** Bar charts displaying the most frequently listed skills.
- **Network Graph:** Nodes represent users, with sizes proportional to their connection count. Edges connect users with similar network sizes.

## 📄 License

This project is open-source and available under the MIT License.
