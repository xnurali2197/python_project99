class URLShortener:
    def __init__(self):
        self.url_map = {}
        self.id_counter = 0

    def shorten(self, original_url):
        self.id_counter += 1
        short_url = f"http://short.url/{self.id_counter}"
        self.url_map[short_url] = original_url
        return short_url

    def get_original_url(self, short_url):
        return self.url_map.get(short_url)

    def delete_url(self, short_url):
        if short_url in self.url_map:
            del self.url_map[short_url]
        else:
            raise ValueError("URL not found")

    def update_url(self, short_url, new_url):
        if short_url in self.url_map:
            self.url_map[short_url] = new_url
        else:
            raise ValueError("URL not found")

    def get_all_urls(self):
        return self.url_map

class URLValidator:
    def __init__(self):
        self.valid_protocols = ["http", "https"]

    def is_valid_url(self, url):
        parts = url.split("://")
        if len(parts) < 2:
            return False
        protocol = parts[0]
        if protocol not in self.valid_protocols:
            return False
        return True

class URLHandler:
    def __init__(self):
        self.shortener = URLShortener()
        self.validator = URLValidator()

    def handle_url(self, url):
        if not self.validator.is_valid_url(url):
            raise ValueError("Invalid URL")
        short_url = self.shortener.shorten(url)
        return short_url

    def get_original_url(self, short_url):
        return self.shortener.get_original_url(short_url)

    def delete_url(self, short_url):
        self.shortener.delete_url(short_url)

    def update_url(self, short_url, new_url):
        self.shortener.update_url(short_url, new_url)

    def get_all_urls(self):
        return self.shortener.get_all_urls()

def main():
    handler = URLHandler()
    while True:
        print("1. Shorten URL")
        print("2. Get original URL")
        print("3. Delete URL")
        print("4. Update URL")
        print("5. Get all URLs")
        choice = input("Enter your choice: ")
        if choice == "1":
            url = input("Enter URL: ")
            short_url = handler.handle_url(url)
            print(f"Short URL: {short_url}")
        elif choice == "2":
            short_url = input("Enter short URL: ")
            original_url = handler.get_original_url(short_url)
            print(f"Original URL: {original_url}")
        elif choice == "3":
            short_url = input("Enter short URL: ")
            handler.delete_url(short_url)
            print("URL deleted")
        elif choice == "4":
            short_url = input("Enter short URL: ")
            new_url = input("Enter new URL: ")
            handler.update_url(short_url, new_url)
            print("URL updated")
        elif choice == "5":
            urls = handler.get_all_urls()
            for short_url, original_url in urls.items():
                print(f"{short_url}: {original_url}")
        else:
            break

if __name__ == "__main__":
    main()