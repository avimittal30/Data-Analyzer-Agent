# Data Analyzer Agent 🤖📊

A powerful multi-agent data analysis system built with Microsoft AutoGen framework that automatically analyzes CSV data and generates insightful visualizations using Docker containers.

## 🚀 Features

- **Multi-Agent Architecture**: Utilizes AutoGen's agent framework for collaborative data analysis
- **Docker Integration**: Secure code execution in isolated Docker containers
- **Automatic Visualization**: Generates professional charts and graphs from CSV data
- **OpenAI Integration**: Powered by GPT models for intelligent data interpretation
- **Streamlit UI**: Interactive web interface for easy data upload and analysis
- **Multiple Data Sources**: Support for various CSV formats and data types

## 🏗️ Project Structure

```
Autogen Project/
├── Agents/
│   ├── data_analyser_agent.py     # Main data analysis agent
│   └── code_executor_agent.py     # Code execution agent
├── Config/
│   ├── docker_util.py             # Docker container management
│   └── constants.py               # Configuration constants
├── Models/
│   └── openai_model_client.py     # OpenAI API client setup
├── Teams/
│   └── analyzer_gpt.py            # Agent team orchestration
├── main.py                        # Main application entry point
├── streamlit_app.py               # Web UI application
├── requirements.txt               # Python dependencies
├── iris.csv                       # Sample dataset
└── .env.example                   # Environment variables template
```

## 🛠️ Installation

### Prerequisites

- Python 3.8+
- Docker Desktop
- OpenAI API Key
- Git

### Setup Steps

1. **Clone the repository:**
   ```bash
   git clone https://github.com/avimittal30/Data-Analyzer-Agent.git
   cd Data-Analyzer-Agent
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv autogen-venv
   # On Windows:
   autogen-venv\Scripts\activate
   # On macOS/Linux:
   source autogen-venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env file and add your API keys
   ```

5. **Start Docker Desktop:**
   - Ensure Docker Desktop is running on your system

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory with the following variables:

```bash
OPENAI_API_KEY="your_openai_api_key_here"
GROQ_API_KEY="your_groq_api_key_here"
LANGCHAIN_API_KEY="your_langchain_api_key_here"
LANGCHAIN_PROJECT="Agentic2.0"
LANGCHAIN_TRACING_V2="true"
# Add other API keys as needed
```

### Docker Configuration

The system uses the `amancevice/pandas` Docker image for secure code execution. The Docker configuration is handled automatically in `Config/docker_util.py`.

## 🚀 Usage

### Command Line Interface

Run the main application:

```bash
python main.py
```

The system will:
1. Start a Docker container
2. Load your CSV data
3. Analyze the data using AI agents
4. Generate visualizations
5. Provide insights and recommendations

### Streamlit Web Interface

Launch the web UI:

```bash
streamlit run streamlit_app.py
```

Then open your browser to `http://localhost:8501` to:
- Upload CSV files
- Chat with the AI agents
- View generated visualizations
- Download analysis results

### Example Analysis Tasks

- "Analyze the iris dataset and create a scatter plot"
- "Generate a bar graph showing average sepal length by variety"
- "Perform statistical analysis on the data"
- "Create a correlation matrix visualization"

## 🤖 How It Works

### Agent Architecture

1. **Data Analyzer Agent**: 
   - Examines CSV structure
   - Performs statistical analysis
   - Creates visualizations
   - Provides insights

2. **Code Executor Agent**:
   - Executes Python code safely in Docker
   - Manages dependencies
   - Handles errors and debugging

3. **Team Orchestration**:
   - Coordinates agent collaboration
   - Manages conversation flow
   - Ensures task completion

### Workflow

```mermaid
graph TD
    A[User Query] --> B[Data Analyzer Agent]
    B --> C[Generate Analysis Plan]
    C --> D[Write Python Code]
    D --> E[Code Executor Agent]
    E --> F[Execute in Docker]
    F --> G[Generate Visualization]
    G --> H[Return Results]
```

## 📊 Sample Output

The system can generate various types of visualizations:
- Bar charts and histograms
- Scatter plots and correlation matrices
- Box plots and violin plots
- Statistical summaries and reports

## 🔒 Security Features

- **Docker Isolation**: All code execution happens in secure containers
- **API Key Protection**: Sensitive credentials are excluded from version control
- **Input Validation**: CSV data is validated before processing
- **Error Handling**: Robust error management and logging

## 🧪 Testing

Run with the included sample dataset:

```bash
# The iris.csv file is included for testing
python main.py
```

## 📝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Commit your changes: `git commit -am 'Add feature'`
4. Push to the branch: `git push origin feature-name`
5. Create a Pull Request

## 🐛 Troubleshooting

### Common Issues

**Docker Connection Error:**
- Ensure Docker Desktop is running
- Check Docker daemon is accessible

**API Key Error:**
- Verify your OpenAI API key is valid
- Check the `.env` file configuration

**Module Import Error:**
- Activate the virtual environment
- Install dependencies: `pip install -r requirements.txt`

**Container Timeout:**
- Increase timeout in `Config/constants.py`
- Check Docker resources allocation

## 📋 Requirements

```
autogen-agentchat>=0.6.2
autogen-core>=0.6.2
autogen-ext>=0.6.2
openai>=1.0.0
pandas>=2.0.0
matplotlib>=3.7.0
streamlit>=1.28.0
python-dotenv>=1.0.0
docker>=6.0.0
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Microsoft AutoGen](https://github.com/microsoft/autogen) for the multi-agent framework
- [OpenAI](https://openai.com/) for the GPT models
- [Docker](https://www.docker.com/) for containerization
- [Streamlit](https://streamlit.io/) for the web interface

## 📞 Support

For support and questions:
- Create an issue on GitHub
- Check the documentation
- Review the troubleshooting section

---

**Made with ❤️ by [avimittal30](https://github.com/avimittal30)**
