## Running with Docker

1. Clone the repo
2. Create a `.env` file with your API key:
ANTHROPIC_API_KEY=your_key
3. Build the image:
docker build -t mcp-drug-info .
4. Run the container:
docker run -it --env-file .env mcp-drug-info