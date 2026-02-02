# Morocco Product Price Search Agent

A simple Python agent for searching products across Moroccan e-commerce sites and comparing prices, automatically ordering results from cheapest to most expensive.

## Features

- 🔍 Search products across multiple Moroccan e-commerce platforms
- 💰 Automatic price comparison (cheapest to most expensive)
- 📊 Clean formatted results display
- 💾 Save results to JSON files
- 🛒 Support for multiple stores (Jumia, Marjane, and more)

## Installation

1. Clone or download this project

2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Run the agent:

```bash
python main.py
```

Then enter the product name you want to search for when prompted.

### Example

```
Morocco Product Price Search Agent
========================================

Enter product name to search: laptop

Searching for 'laptop' in Morocco...
  → Searching Jumia...
  → Searching Marjane...
  → Searching other stores...

Found 3 products (sorted by price - cheapest first)
========================================

#1
  Product:      laptop - Basic Model
  Price:        299.99 MAD
  Store:        Store A
  Availability: In Stock
  URL:          https://example.com/product1
```

## Project Structure

```
Agent/
├── main.py                      # Main entry point
├── agent/
│   ├── __init__.py             # Package initializer
│   ├── product_searcher.py     # Main search agent class
│   └── utils.py                # Utility functions
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Extending the Agent

### Adding New E-commerce Sites

To add support for a new Moroccan e-commerce site:

1. Open `agent/product_searcher.py`
2. Add a new method following this pattern:

```python
def _search_site_name(self, product_name: str) -> List[Dict]:
    """Search SiteName Morocco"""
    products = []
    try:
        # Add your scraping logic here
        # Return products in this format:
        # {
        #     'name': 'Product Name',
        #     'price': 299.99,
        #     'currency': 'MAD',
        #     'store': 'Store Name',
        #     'url': 'https://...',
        #     'availability': 'In Stock'
        # }
    except Exception as e:
        print(f"Error: {e}")
    return products
```

3. Call the new method in `search_products()`:

```python
all_products.extend(self._search_site_name(product_name))
```

## Configuration

Currently uses mock data for demonstration. To enable real scraping:

1. Review and comply with each website's terms of service
2. Implement proper scraping logic in each `_search_*` method
3. Consider using APIs where available
4. Add rate limiting to be respectful of servers

## Dependencies

- `requests` - HTTP requests
- `beautifulsoup4` - HTML parsing
- `lxml` - XML/HTML parser
- `pandas` - Data manipulation (optional)
- `aiohttp` - Async HTTP (optional, for faster scraping)

## Notes

- Always respect websites' `robots.txt` and terms of service
- Consider rate limiting to avoid overloading servers
- Some sites may require authentication or have anti-scraping measures
- Prices are displayed in MAD (Moroccan Dirham)

## Future Enhancements

- [ ] Add more Moroccan e-commerce sites
- [ ] Implement price tracking over time
- [ ] Add price alerts
- [ ] Export to CSV/Excel
- [ ] Web interface (Flask/FastAPI)
- [ ] Real-time price monitoring
- [ ] Product comparison charts

## License

This project is for educational purposes. Make sure to comply with all applicable laws and terms of service when scraping websites.

## Contributing

Feel free to add support for more Moroccan e-commerce sites or improve the existing functionality!
