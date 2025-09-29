#!/usr/bin/env python

import requests

def request(url):
    try:
        return requests.get("https://" + url)
    except requests.exceptions.ConnectionError:
        pass

target_url = "google.com"

with open("PycharmProjects/PythonProject/Crawler/subdomains-wordlist.txt","r") as wordlist_file:
    for line in wordlist_file:
        word = line.strip()
        test_url = str(word) + "." + target_url
        response = request(test_url)
        if response :
            print("[+] Discovered subdomain ---> " + test_url)