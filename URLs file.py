import concurrent.futures
import requests
import os

#### URL KI LISTS JO DOWNLOAD KRNI HAIN ####
urls = [
    'https//www.facebook.com/file1.jpg',
    'https//www.instagram.com/file2.png',
    'https//www.whatsapp.com/file3.jpg'
]

def download_file(url):
    '''ek single file download krnay ka function'''
    try:
        filename = url.split('/')[-1]
        response = requests.get(url, timeout=10)
        response.raise_for_status()            ###ERROR CHK RKTA HAI

        save_path = os.path.join('download', filename)
        os.makedirs('download', exist_ok=True)

        with open(save_path, 'wb') as f:
            f.write(response.content)

        return f'success: {filename}'
    except Exception as e:
        return f'failed: {url} - {e}'

def main():
    with concurrent.futures.ThreadPoolExecutor(max_workers= 5) as executor:
        futures = {executor.submit(download_file, url): url for url in urls}

        for future in concurrent.futures.as_completed(futures):
            result = future.result()
            print(result)

if __name__ == '__main__':
    main()







































































































