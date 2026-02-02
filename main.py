"""
Morocco Product Price Search Agent
Main entry point for the product search agent
"""

from agent.product_searcher import ProductSearchAgent
from agent.utils import display_results


def main():
    """Main function to run the product search agent"""
    print("=" * 60)
    print("Morocco Product Price Search Agent")
    print("=" * 60)
    
    # Get user input
    product_name = input("\nEnter product name to search: ").strip()
    
    if not product_name:
        print("Error: Product name cannot be empty")
        return
    
    # Initialize the agent
    agent = ProductSearchAgent()
    
    # Search for products
    print(f"\nSearching for '{product_name}' in Morocco...")
    results = agent.search_products(product_name)
    
    if not results:
        print("No products found.")
        return
    
    # Display results ordered by price (cheapest to most expensive)
    display_results(results)
    
    # Save results to file
    save_option = input("\nDo you want to save results to file? (y/n): ").strip().lower()
    if save_option == 'y':
        agent.save_results(results, product_name)
        print("Results saved successfully!")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nSearch cancelled by user.")
    except Exception as e:
        print(f"\nError occurred: {str(e)}")
