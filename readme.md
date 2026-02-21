# AI Shop Assistant

An intelligent shopping assistant powered by AI that helps you make better purchasing decisions by analyzing product information, comparing products, and suggesting alternatives.

## Features

- **Product Summarization**: Get concise summaries of product features, pros, and cons
- **Product Comparison**: Compare two products side-by-side with detailed analysis
- **Smart Suggestions**: Receive recommendations for alternative products based on your interests
- **Web Scraping**: Automatically extract product information from e-commerce URLs (Amazon, eBay, etc.)
- **Interactive UI**: User-friendly Streamlit interface for seamless interaction

## Architecture

The project consists of two main components:

1. **Backend (FastAPI)**: AI-powered API running on Kaggle with Mistral LLM
2. **Frontend (Streamlit)**: Web interface for user interaction

## Getting Started

### Prerequisites

- Python 3.8+
- Kaggle account (for running the backend notebook)
- Ngrok account and auth token

### Backend Setup (Kaggle Notebook)

1. Upload `SHOP_backend.ipynb` to Kaggle
2. **Important**: Add your Ngrok authentication token in the notebook:
   ```python
   NGROK_AUTH_TOKEN = "YOUR_NGROK_AUTH_TOKEN_HERE"
   ```
3. Enable GPU accelerator in Kaggle (Settings → Accelerator → GPU T4 x2)
4. Run all cells in the notebook
5. Copy the ngrok public URL displayed after running the last cell

### Frontend Setup (Local)

1. Install required dependencies:
   ```bash
   pip install streamlit requests
   ```

2. Run the Streamlit app:
   ```bash
   streamlit run SHOP_frontend.py
   ```

3. Paste your ngrok URL from the Kaggle notebook into the sidebar

## Usage

1. **Analyze a Product**:
   - Paste a product URL (Amazon, eBay, etc.) in the input field
   - Click "Analyze Product"
   - If scraping fails, use the manual entry option

2. **Generate Summary**:
   - Navigate to the "Summary" tab
   - Click "Generate Summary" to get AI-powered insights

3. **Compare Products**:
   - Go to the "Compare" tab
   - Enter a second product URL
   - Click "Fetch Second Product" then "Run Comparison"

4. **Get Suggestions**:
   - Visit the "Suggestions" tab
   - Click "Get Recommendations" for alternative products

## Screenshots

### Product Summary
![Product Summary](images/summary.png)

### Product Comparison
![Product Comparison](images/comparison.png)

### Product Suggestions
![Product Suggestions](images/suggestion.png)


## Technology Stack

- **Frontend**: Streamlit
- **Backend**: FastAPI, Uvicorn
- **AI Model**: Mistral-Nemo-Instruct-2407
- **Web Scraping**: BeautifulSoup4, Requests
- **Tunneling**: Ngrok
- **ML Framework**: Transformers, PyTorch

## Project Structure

```
├── SHOP_frontend.py                 # Streamlit frontend application
├── SHOP_backend.ipynb               # Kaggle backend notebook
└── README.md                        
```

## API Endpoints

- `GET /` - Health check
- `POST /scrape` - Scrape product data from URL
- `POST /summarize` - Generate product summary
- `POST /compare` - Compare two products
- `POST /suggest` - Get product suggestions

## Limitations

- Web scraping may be blocked by some e-commerce sites
- The backend requires GPU resources (runs best on Kaggle)
- Ngrok free tier has connection limits
- Response times depend on model inference speed

## Security Note

**Never commit your Ngrok auth token to version control**. Always use environment variables or configuration files that are excluded from git.

## License

This project is for educational purposes.

## Author

Created as a final project for training course.

## Acknowledgments

- Mistral AI for the language model
- Streamlit for the frontend framework
- Kaggle for providing free GPU resources