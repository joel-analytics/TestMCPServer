# Oracle Sales MCP Server

An easy-to-use Model Context Protocol (MCP) server that provides AI models (LLMs) with direct access to Oracle sales data in an ADW schema. This server demonstrates how to bridge the gap between AI language models and enterprise databases using the MCP protocol.

## Features

- 🔍 Query sales data by region with natural language
- 📊 Get total sales amounts and analytics
- 🎯 Smart filtering of sales records
- 🔒 Secure database access with environment variables
- 🚀 Easy setup and deployment

## Quick Start

1. Clone the repository:
```bash
git clone https://github.com/joel-analytics/oracle-sales-mcp
cd oracle-sales-mcp
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
```

3. Install the package:
```bash
pip install .
```

4. Create a `.env` file with your Oracle database credentials:
```
ORACLE_USER=your_username
ORACLE_PASSWORD=your_password
ORACLE_DSN=your_connection_string
```

5. Run the server:
```bash
python -m oracle_sales_mcp.server
```

## Architecture

### Key Components

1. **MCP Protocol Layer**
   - Handles natural language requests from AI models
   - Translates queries into structured database operations
   - Manages context and conversation state
   - Provides standardized response formatting

2. **Database Interface**
   - Secure Oracle database connection management
   - Query optimization and execution
   - Result set handling and pagination
   - Error handling and recovery

3. **Business Logic Layer**
   - Sales data analytics and aggregation
   - Data validation and transformation
   - Business rules enforcement
   - Security and access control

### Security Features

- Environment-based configuration
- Connection pooling and timeout management
- Query parameter sanitization
- Rate limiting and request validation

## Using with AI Models

This MCP server enables AI models to interact with enterprise data naturally and securely.

### Basic Querying

```python
from mcp_client import MCPClient

# Initialize the client
client = MCPClient("http://localhost:8000")

# Simple queries
sales_march = client.query("Show me total sales by region for March 2025")
top_regions = client.query("What are the top 3 performing regions this year?")
daily_trends = client.query("Show me daily sales trends for the South East region")
```

### Advanced Analytics

```python
# Complex analysis with context
analysis = client.query("""
Analyze the sales patterns in London and identify:
1. Peak trading days
2. Average transaction values
3. Year-over-year growth
4. Seasonal trends
""")

# Comparative analysis
comparison = client.query("""
Compare performance between South East and North West regions:
- Transaction volumes
- Average sale amounts
- Customer activity patterns
- Growth trends
""")

# Weather impact analysis
weather_impact = client.query("""
How did weather patterns affect sales across regions in March 2025?
Consider:
- Daily transaction volumes
- Regional variations
- Extreme weather days
""")
```

### Data Transformation

```python
# Export and format data
export = client.query("""
Generate a monthly sales report for Q1 2025 with:
- Regional breakdowns
- Performance metrics
- Growth indicators
- Highlight anomalies
Format as a structured JSON response
""")

# Statistical analysis
stats = client.query("""
Calculate key statistical measures for each region:
- Mean and median sales
- Standard deviation
- Confidence intervals
- Outlier detection
""")
```

### Real-world Use Cases

1. **Sales Performance Monitoring**
   ```python
   # Real-time monitoring
   alerts = client.query("""
   Monitor sales activities and alert if:
   - Transactions drop below daily average
   - Unusual patterns detected
   - Regional anomalies identified
   """)
   ```

2. **Strategic Planning**
   ```python
   # Growth analysis
   strategy = client.query("""
   Analyze growth opportunities:
   - Identify high-potential regions
   - Compare YoY performance
   - Project future trends
   """)
   ```

3. **Customer Insights**
   ```python
   # Transaction patterns
   insights = client.query("""
   Analyze customer behavior:
   - Peak transaction times
   - Average purchase values
   - Regional preferences
   """)
   ```

## Development

This project showcases how to:
- Build scalable MCP servers with Python
- Connect securely to Oracle databases
- Handle enterprise data in AI applications
- Implement natural language interfaces
- Process complex analytical queries

### Tech Stack

- Python 3.8+ for robust server implementation
- oracledb for reliable database connectivity
- python-dotenv for secure configuration management
- Advanced query optimization
- Comprehensive error handling

## Installation from Source

For development or customization:

```bash
git clone https://github.com/joel-analytics/oracle-sales-mcp
cd oracle-sales-mcp
pip install -e .
```

## Extending the Server

### Adding New Capabilities

1. **Custom Analytics**
   ```python
   @mcp_server.register("analyze_trends")
   async def analyze_sales_trends(query: str) -> dict:
       """Add custom trend analysis capability."""
       # Your implementation here
   ```

2. **Data Transformations**
   ```python
   @mcp_server.register("transform_data")
   async def transform_sales_data(data: dict, format: str) -> dict:
       """Add custom data transformation capability."""
       # Your implementation here
   ```

3. **Integration Points**
   ```python
   @mcp_server.register("external_integration")
   async def integrate_external_data(source: str, data: dict) -> dict:
       """Add external data integration capability."""
       # Your implementation here
   ```

### Best Practices

1. **Query Optimization**
   - Use parameterized queries
   - Implement query caching
   - Optimize large result sets
   - Monitor query performance

2. **Error Handling**
   - Implement comprehensive error catching
   - Provide meaningful error messages
   - Log errors for debugging
   - Handle database connection issues

3. **Security**
   - Validate all inputs
   - Implement rate limiting
   - Use connection pooling
   - Monitor access patterns

4. **Performance**
   - Cache frequent queries
   - Use async/await patterns
   - Implement pagination
   - Monitor resource usage

## Contributing

Contributions are welcome! Please check our contribution guidelines in CONTRIBUTING.md.

### Areas for Contribution

1. **New Features**
   - Additional analytics capabilities
   - Enhanced data transformations
   - New integration points
   - Performance improvements

2. **Documentation**
   - Usage examples
   - API documentation
   - Performance tips
   - Deployment guides

3. **Testing**
   - Unit tests
   - Integration tests
   - Performance benchmarks
   - Security testing

