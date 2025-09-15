import requests
from bs4 import BeautifulSoup

# URL of the product you want to scrape
# Replace with a real product URL
PRODUCT_URL = "https://www.meesho.com/7feet-money-plant-home-decor-string-lights-battery-operated-waterproof-lights-vine-garland-hanging-for-wall-bedroom-window-wedding-festival-party-warm-white/p/7wcj6i" 

# Headers to mimic a browser visit
HEADERS = ({'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.212 Safari/537.36'})

def scrape_product_data(url):
    """Fetches product title, description, and image URL."""
    try:
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status() # Raises an exception for bad status codes
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # NOTE: These selectors will change depending on the website.
        # Use your browser's "Inspect" tool to find the right ones.
        title = soup.find('span', {'class': 'B_NuCI'}).get_text(strip=True)
        # Find the main product image. Often the first one in a specific div.
        image_url = soup.find('img', {'class': '_396cs4'}).get('src')
        
        print(f"Title: {title}")
        print(f"Image URL: {image_url}")
        
        return {"title": title, "image_url": image_url}

    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL: {e}")
        return None
    except AttributeError:
        print("Error: Could not find one of the elements. The website structure may have changed.")
        return None


if __name__ == "__main__":
    scraped_data = scrape_product_data(PRODUCT_URL)
    if scraped_data:
        # Save the image for the next phase
        img_data = requests.get(scraped_data['image_url']).content
        with open('product_image.jpg', 'wb') as handler:
            handler.write(img_data)
        print("Product image saved as product_image.jpg")