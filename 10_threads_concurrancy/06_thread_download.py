import threading
import requests
import time

def download(url):
    print(f"downloading start")
    req = requests.get(url)
    size = len( req.content)
    print(f"downloading start  size {size} bytes")
urls = ["https://www.google.com/search?q=imges&oq=imges&gs_lcrp=EgZjaHJvbWUyBggAEEUYOTIJCAEQABgKGIAEMgkIAhAAGAoYgAQyCwgDEAAYChgLGIAEMgkIBBAAGAoYgAQyCQgFEAAYChiABDIJCAYQABgKGIAEMhEIBxAAGAoYCxiDARixAxiABDIRCAgQABgKGAsYgwEYsQMYgAQyFQgJEAAYChiDARixAxiABBiKBRi0B9IBCDE3MDZqMGo3qAIIsAIB&sourceid=chrome&source=chrome.ob&ie=UTF-8#sv=CAMSaRowKg54MThLUkJnQ0pmang0TTIOeDE4S1JCZ0NKZmp4NE06DldkNmNQTmM5NzFmOGlNIAQqLwobX1VtTTJhNFM2RXZhUnNlTVB2WjI0MFFnXzg2Eg54MThLUkJnQ0pmang0TRgAMAFQBRgHILPy8cIFSggQAhgBIAIoAQ","https://www.google.com/search?q=imges&oq=imges&gs_lcrp=EgZjaHJvbWUyBggAEEUYOTIJCAEQABgKGIAEMgkIAhAAGAoYgAQyCwgDEAAYChgLGIAEMgkIBBAAGAoYgAQyCQgFEAAYChiABDIJCAYQABgKGIAEMhEIBxAAGAoYCxiDARixAxiABDIRCAgQABgKGAsYgwEYsQMYgAQyFQgJEAAYChiDARixAxiABBiKBRi0B9IBCDE3MDZqMGo3qAIIsAIB&sourceid=chrome&source=chrome.ob&ie=UTF-8#sv=CAMSaRowKg54MThLUkJnQ0pmang0TTIOeDE4S1JCZ0NKZmp4NE06DldkNmNQTmM5NzFmOGlNIAQqLwobX1VtTTJhNFM2RXZhUnNlTVB2WjI0MFFnXzg2Eg54MThLUkJnQ0pmang0TRgAMAFQBRgHILPy8cIFSggQAhgBIAIoAQ","https://www.google.com/search?q=imges&oq=imges&gs_lcrp=EgZjaHJvbWUyBggAEEUYOTIJCAEQABgKGIAEMgkIAhAAGAoYgAQyCwgDEAAYChgLGIAEMgkIBBAAGAoYgAQyCQgFEAAYChiABDIJCAYQABgKGIAEMhEIBxAAGAoYCxiDARixAxiABDIRCAgQABgKGAsYgwEYsQMYgAQyFQgJEAAYChiDARixAxiABBiKBRi0B9IBCDE3MDZqMGo3qAIIsAIB&sourceid=chrome&source=chrome.ob&ie=UTF-8#sv=CAMSaRowKg54MThLUkJnQ0pmang0TTIOeDE4S1JCZ0NKZmp4NE06DldkNmNQTmM5NzFmOGlNIAQqLwobX1VtTTJhNFM2RXZhUnNlTVB2WjI0MFFnXzg2Eg54MThLUkJnQ0pmang0TRgAMAFQBRgHILPy8cIFSggQAhgBIAIoAQ"]
threads = []
start = time.time()
for url in urls:
    t1= threading.Thread(target=download, args =( url,))
    t1.start()
    threads.append(t1)
for t in  threads :
    t.join()
    
end = time.time()
print(f"Time taken in downloading is {end-start:.2f}")