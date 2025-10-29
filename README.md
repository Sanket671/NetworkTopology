# Network Topology Analyzer and Visualizer

A sophisticated web application for visualizing, analyzing, and optimizing different network topologies. This tool helps network engineers and students understand the characteristics, performance metrics, and trade-offs of various network topologies.

## 🌟 Features

- **Interactive Topology Visualization**
  - Support for Star, Mesh, and Bus topologies
  - Dynamic visualization using NetworkX and Matplotlib
  - Export visualizations as PNG files

- **Comprehensive Network Analysis**
  - Performance metrics calculation
  - Cost analysis and breakdown
  - Failure impact simulation
  - Expert recommendations based on network size

- **Real-time Performance Metrics**
  - Latency analysis
  - Reliability assessment
  - Scalability evaluation
  - Cost efficiency calculation
  - Cable requirements estimation

- **Cost Analysis**
  - Total implementation cost
  - Device costs breakdown
  - Cabling costs calculation
  - Installation cost estimation

## 🚀 Technologies Used

- **Backend**
  - Python 3.x
  - Flask 2.3.3 (Web Framework)
  - NetworkX 3.1 (Network/Graph Operations)
  - Matplotlib 3.7.2 (Visualization)

- **Frontend**
  - HTML5
  - CSS3
  - JavaScript (Vanilla)

## 📋 Prerequisites

- Python 3.x
- pip (Python package manager)

## 💻 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Sanket671/NetworkTopology.git
   cd NetworkTopology
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Unix/MacOS:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 🎯 Usage

1. **Start the application**
   ```bash
   python app.py
   ```

2. **Access the web interface**
   - Open your browser and navigate to `http://localhost:5000`
   - The application will start in debug mode with threading enabled

3. **Using the Interface**
   - Select the number of devices (1-20)
   - Choose a topology type (Star, Mesh, or Bus)
   - Click "Generate & Analyze" to visualize and analyze the topology
   - Use "Export as PNG" to save the visualization

## 🔍 Topology Types

### Star Topology
- All devices connected to a central hub
- **Pros:**
  - Easy to install and manage
  - Cost-effective for small networks
  - Simple troubleshooting
- **Cons:**
  - Single point of failure (hub)
  - Limited scalability
  - Hub performance bottleneck

### Mesh Topology
- Every device connected to every other device
- **Pros:**
  - Highly reliable
  - No single point of failure
  - Excellent redundancy
- **Cons:**
  - Very expensive
  - Complex installation
  - Difficult to manage at scale

### Bus Topology
- All devices connected to a single backbone cable
- **Pros:**
  - Simple and cost-effective
  - Easy to implement
  - Works well for small networks
- **Cons:**
  - Single cable failure affects all devices
  - Performance degrades with more devices
  - Limited scalability

## 📊 Analysis Features

1. **Performance Metrics**
   - Network latency assessment
   - Reliability analysis
   - Scalability evaluation
   - Network efficiency metrics
   - Connection requirements

2. **Cost Analysis**
   - Total implementation cost
   - Equipment cost breakdown
   - Cabling requirements and costs
   - Installation cost estimation

3. **Failure Impact Analysis**
   - Component failure simulation
   - Affected devices identification
   - Network resilience assessment

4. **Expert Recommendations**
   - Topology suitability analysis
   - Scaling considerations
   - Best practices suggestions
   - Performance optimization tips

## 🛠️ Technical Implementation

### Backend Components
- Flask routes for handling requests
- NetworkX for topology creation and analysis
- Matplotlib for visualization generation
- Custom algorithms for:
  - Performance metric calculations
  - Cost analysis
  - Failure impact simulation

### Frontend Components
- Responsive design
- Interactive user interface
- Real-time analysis display
- Dynamic visualization rendering

## 🤝 Contributing

Feel free to fork the repository and submit pull requests. For major changes, please open an issue first to discuss the proposed changes.

## 📜 License

This project is licensed under the MIT License - see the LICENSE file for details.

## ✨ Acknowledgments

- NetworkX team for the graph visualization library
- Flask team for the web framework
- The open-source community for various tools and libraries

---

Created with ❤️ by [Sanket671](https://github.com/Sanket671)