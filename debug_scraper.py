import requests

# Paste the EXACT same URL you are using in your Streamlit app
URL = "https://bluetokaicoffee.com/products/attikan-estate" # <--- YOUR URL HERE

# Use the same headers as your function
HEADERS = ({'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.212 Safari/537.36'})

try:
    response = requests.get(URL, headers=HEADERS)
    response.raise_for_status() # Check for HTTP errors like 403/404

    # Save the HTML content to a file
    with open("output.html", "w", encoding="utf-8") as f:
        f.write(response.text)
    
    print("SUCCESS: HTML content saved to output.html")
    print("Now open output.html in your browser to see what the script sees.")

except Exception as e:
    print(f"FAILED: An error occurred: {e}")