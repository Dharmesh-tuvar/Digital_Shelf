# from fastapi import FastAPI
# from fastapi import FastAPI, Form
# from fastapi.responses import HTMLResponse
#
# app = FastAPI()
#
# @app.get("/")
# def read_root():
#     return {"Hello" : "World"}
#
# @app.get("/items/{item_id}")
# def read_item(item_id : int, q : str):
#     return {"item_id" : item_id, "q" : q}
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
import requests
import json
from curl_cffi.requests import AsyncSession
# importing libraries
import datetime
import time
import logging
import time
import re
#import mysql.connector
import pymysql.cursors
from rich import print
import pandas as pd
import datetime
import time
import json
import sys
import pandas as pd
import random
import requests
import json
from curl_cffi import requests as cureq
import uuid
import urllib.parse
import random
import string
import secrets
import pytz
import asyncio
import aiohttp

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def home():
    # return """
    # <html>
    #     <body>
    #         <h2>Product Search</h2>
    #
    #         <form action="/search" method="post">
    #             <input
    #                 type="text"
    #                 name="web_pid"
    #                 placeholder="Enter Product PID"
    #                 required
    #             >
    #
    #             <button type="submit">
    #                 Submit
    #             </button>
    #         </form>
    #
    #     </body>
    # </html>
    # """

    return """
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Product Search</title>

            <style>
                *{
                    margin:0;
                    padding:0;
                    box-sizing:border-box;
                    font-family:'Segoe UI',sans-serif;
                }

                body{
                    min-height:100vh;
                    display:flex;
                    justify-content:center;
                    align-items:center;
                    background:linear-gradient(135deg,#2874F0,#4A90E2);
                }

                .container{
                    width:450px;
                    background:#fff;
                    padding:40px;
                    border-radius:20px;
                    box-shadow:0 15px 35px rgba(0,0,0,0.25);
                    text-align:center;
                }

                .logo{
                    font-size:60px;
                    margin-bottom:15px;
                }

                h2{
                    color:#222;
                    margin-bottom:10px;
                }

                p{
                    color:#666;
                    margin-bottom:25px;
                }

                input{
                    width:100%;
                    padding:15px;
                    border:2px solid #ddd;
                    border-radius:10px;
                    font-size:16px;
                    margin-bottom:20px;
                    outline:none;
                }

                input:focus{
                    border-color:#2874F0;
                }

                button{
                    width:100%;
                    padding:15px;
                    border:none;
                    border-radius:10px;
                    background:#2874F0;
                    color:white;
                    font-size:16px;
                    font-weight:bold;
                    cursor:pointer;
                }

                button:hover{
                    background:#1b5fd1;
                }

                .footer{
                    margin-top:20px;
                    color:#888;
                    font-size:13px;
                }
            </style>
        </head>

        <body>

            <div class="container">

                <div class="logo">🛒</div>

                <h2>Product Search</h2>

                <p>Enter Product PID to get product details</p>

                <form action="/search" method="post">

                    <input
                        type="text"
                        name="web_pid"
                        placeholder="Enter Product PID (Example: 71KUIARPTF)"
                        required
                    >

                    <button type="submit">
                        🔍 Search Product
                    </button>

                </form>

                <div class="footer">
                    FastAPI Product Scraper
                </div>

            </div>

        </body>
        </html>
        """


def generate_device_id():
    return secrets.token_hex(8)

def generate_tid():
    return str(uuid.uuid4())

def generate_fake_session_id():
    session_id = str(uuid.uuid4())  # Generate random UUID for the session
    additional_chars = ''.join(random.choices(string.ascii_letters + string.digits, k=16))
    fake_session_id = f"s:{session_id}.{additional_chars}"
    return fake_session_id

import uuid

def generate_token():
    parts = [
        str(uuid.uuid4()),
        str(uuid.uuid4()),
        str(uuid.uuid4()),
        str(uuid.uuid4())[:4],
        str(uuid.uuid4()).replace("-", "")[:12]
    ]
    return "-".join(parts)

# Example
for _ in range(5):
    print(generate_token())

# -----------------------------------
from urllib.parse import unquote

def get_session_tokens(session):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
    }

    session.get(
        "https://www.swiggy.com/instamart/",
        headers=headers,
        impersonate="chrome110"
    )

    def extract(val):
        val = session.get(val or "")
        if val.startswith("s:"):
            return val.split("s:")[1].split(".")[0]
        return val

    device_id = extract(session.cookies.get("deviceId"))
    tid = extract(session.cookies.get("tid"))
    sid = extract(session.cookies.get("sid"))

    return {
        "device_id": device_id,
        "tid": tid,
        "sid": sid
    }


#  ------new function
async def get_waf_token(session):
    headers_2 = {
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9,hi;q=0.8',
        'cache-control': 'no-cache',
        'content-type': 'text/plain;charset=UTF-8',
        'origin': 'https://www.swiggy.com',
        'pragma': 'no-cache',
        'priority': 'u=1, i',
        'referer': 'https://www.swiggy.com/',
        'sec-ch-ua': '"Chromium";v="146", "Not-A.Brand";v="24", "Google Chrome";v="146"',
        'sec-ch-ua-mobile': '?1',
        'sec-ch-ua-platform': '"Android"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'cross-site',
        'user-agent': 'Mozilla/5.0 (Linux; Android 11.0; Surface Duo) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Mobile Safari/537.36',
    }

    data_2 = '{"existing_token":"f1a1e45e-8294-44c7-a8e9-fe3b035d5817:BQoAYN4nIi0XAAAA:WB4cnf4/rbBTitxN1bF9xGuJCSOTAupDAIiVreR1GR9ULi4+ApqOqIT+L5FlNz4vXLBcSEwWWRjspY4WXghlMmHHqxcNKESZYb+qKlU8iGpqC+yLqkB0f1aa6WKkOHPtbEZyU+dDowpm3zTWhvRqe2m1vHbSJ4/Bf6kjx3ZDgwQowYBStTeKS0yI9g+QRW0XetY68INeXcBwW8TmevWVFgS5RP8zg63nqrJcS6XE+E5pAFgSTHSe","awswaf_session_storage":"f1a1e45e-8294-44c7-a8e9-fe3b035d5817:BQoAYN4nIi4XAAAA:WwdY0CisJPgUQVFATJs7NIbrqdnrW95lYQ+WHxj4lZjLU3FbQNLruyTodgCAxyH0eobdnKKOC6Sw67eZo4KkGbjXwvoFZro9I3g9qB8qTN02yP5FGnKpC6SN/HWNm97MMGlHRNcSXkIA0YRi//tb74a31WPdf++xlXYHAbeHpGylYVp0GVXwPOyYXG2OlQSEPLpDdVNoX4Bwk08sYxXz3XFE6c/NbJZQZWxnpIuazBdW3sY2w0zRCf9+1SDSAcMKeKXefqZ5pqz0mqc9wnDBeYrhVfLxpNSUimtdMulnKZBhpHA5tfV33CUDfGorI4CpmBRqmfbBVaySTb1EwD3Vk585cwzeuNYtbGb+BbgjOx9mif2h4vDBwUUbbd35AqUJjMm4Cp3D2rHKXwo0l7aBnn+gF+9NoeeGTL3azNkfcSuvQW1oq21OzjHCrlXN8/7pJdsFiBXYCHjuOluH/ByVpm+GodFiGKll2Y2LQr7mQYP5k2FrrljV7B7F7Box19sMNw==","client":"Browser","signals":[{"name":"Zoey","value":{"Present":"qX1JtUWj04BMRrzG::f8af9cc8c136ab20c9a838da358891b9::0f31dd56fd577fa2d46046b583fce2d7521a5e8dd5201e412acce989a6c22ee7927419067e32da891fc57586a79b1ae4b1f8a80a047340cbbb11fc90dbadd2842ad3d1bc94bddbe443c4afc1ba1b49466d8acb39005d2eda8a13fbf34c4b8755058c753fbeaad382e474b9ca6bd22716a805ca82446beaf7b55de378ab30cb16c15bdf66cc01d09d425071531c68a5387c062ea16bb6a0df73f18cf982dd57795cfa1435aedcd15d51fbed9ed060f080adea62484ac8a306ca26ee3bfa4ed28e473dbeecc6343182a1b85839e165809ce2fecd194b24894a2d5e9f552604550b27577728e24a3de5be5748b28f907ba149446eb97487d597cb117a7deae771fcc083a80d1aa02ec81e71b4a8cb1f17b9e715de0a2bb6feb7f9fe625b635c40233bd019c7a21ab56fe7ad43f3b307546e868d44790f954e6c18f9414afbad8e5e8e6247a2f208b2100e78ece6e4ae38a783321981d62e9922d1bd150b104d62abd6fda24d9000caf40014b0c469b644332cc61512e0ef2ea90cc19ed181e1d5d58136163bef0735306df78aa093ab4e9b9d738c5c6857ff56a3cd5149eb8b7df1ad9e00a516e58474d5187650e12585c61ca85ba840e89fb2e741fc75725dbf33b9c7e58d5508f519b2ee529b434fcfcca0f6135f216c936087e7963be9318fb4515098f7c59e31c0549f70e71d0bc0"}}],"checksum":"81E5A7BD","metrics":[{"name":"12","value":0.19999980926513672,"unit":"2"},{"name":"200","value":1,"unit":"2"},{"name":"201","value":0,"unit":"2"},{"name":"13","value":2.4000000953674316,"unit":"2"},{"name":"10","value":0,"unit":"4"},{"name":"9","value":0,"unit":"4"},{"name":"11","value":6,"unit":"2"}]}'

    response_2 = await session.post(
        'https://b67f7794189c.edge.sdk.awswaf.com/b67f7794189c/5504ea1b6187/telemetry',
        headers=headers_2,
        data=data_2,
    )

    return response_2.json()['token']

def generate_token():
    return f"{uuid.uuid4()}{uuid.uuid4()}-{uuid.uuid4()}-{uuid.uuid4()}"

token = generate_token()


def convert_count(count_str):
        if isinstance(count_str, str):
            count_str = count_str.lower().replace(",", "")
            if "k" in count_str:
                return int(float(count_str.replace("k", "")) * 1000)
            elif "m" in count_str:
                return int(float(count_str.replace("m", "")) * 1000000)
            else:
                return int(float(count_str))
        return count_str

def random_swiggy_user_agent() -> str:
    app_ver = f"5.{random.randint(60, 80)}"
    android_ver = random.randint(9, 14)
    devices = [
        ("Pixel 6", "TQ3A.230805.001"),
        ("Pixel 7", "UQ1A.240105.001"),
        ("Samsung Galaxy S21", "SP1A.210812.016"),
        ("Samsung Galaxy S22", "TP1A.220624.014"),
        ("OnePlus 8", "RKQ1.201217.002"),
        ("OnePlus 9", "SKQ1.211019.001"),
        ("Redmi Note 9 Pro", "QKQ1.200512.002"),
        ("Redmi Note 10", "RKQ1.201105.002"),
        ("Realme 8 Pro", "RKQ1.201217.002"),
        ("Nothing Phone (1)", "TP1A.220624.014"),
    ]
    model, build = random.choice(devices)
    return f"Swiggy-Android/{app_ver} (Linux; Android {android_ver}; {model} Build/{build})"


def generate_device_id():
    return secrets.token_hex(8)

def generate_tid():
    return str(uuid.uuid4())

def generate_fake_session_id():
    session_id = str(uuid.uuid4())  # Generate random UUID for the session
    additional_chars = ''.join(random.choices(string.ascii_letters + string.digits, k=16))
    fake_session_id = f"s:{session_id}.{additional_chars}"
    return fake_session_id

def scrape_product(web_pid,):

    browser_list = [
        "chrome100",
        "chrome110",
        "chrome120",
        "firefox120",
    ]



    import random

    headers = {
        "Accept": "application/json",
        "accessibility_enabled": "false",
        "app-version": "4.86.1",
        "Cache-Control": "no-store",
        "Connection": "keep-alive",
        "Content-Type": "application/json; charset=utf-8",
        "current-latitude": "31.24916",
        "current-longitude": "121.4878983",
        "deviceId": f"{generate_device_id()}",
        # "encoded-location-context": "eyJjaXR5SWQiOiIxMDQ1OSIsImNpdHlOYW1lIjoiTm9pZGEgMSIsInpvbmVJZCI6IjI4MzEiLCJnZW9ab25lSWRzIjpbIjI4MzEiXX0=",
        "encoded-loyalty-context": "/wYAAHNOYVBwWQCcAQCi3L2xrgaoCAEQARrqBRABGgYICRAFKgAaJggCEAUaDlNVUEVSX09ORV9DT1JFKhAiDjYSAAwaBBADDS4AA4ouABg4CAsQAhoXGUQ8SU1fR1NfTU9WXzM5OSoZIl4bAAwaOAgBQjoABERGBToAMUo6ABkbHBo6CAwQAhoYMnQABExOGXUEGiJiHACgGgYIAhAGKgAaNAgKEAYaFUdJRlRJTkdfTUVNX1JBSU5fUExVUyoXIhVSGQAQGjgIAhA+7gAZmULuABkbHBo8CAEQBhoZLlcAHEZSRUVfREVMCXQEGyJmHQAcGkAIDBAGGhsuPgAkTEFURV9OSUdIVAlABB0ibh8AHBo2CAsQBhoWLkIAEFNVUkdFCT0EGCJaGgAsGgYIDRACKgAaOAgKQvoAAFI5cwAZOugBGRsFQilyQZMAFUF6DEZPT0Qx6RBfTE1fNyFyUhkARbYAAYaIAvA+IAEqAQE6DAj+p+XNBhCAvZWIAkIZEhdCVVNJTkVTU19MSU5FX0lOU1RBTUFSVFIDENtRWgoKCDgwNjQ0NTY5",

        "faw-flags": "1354",

        "Host": "disc.swiggy.com",
        # "latitude": "28.552531",
        # "longitude": "77.345882",
        "os-version": "9",
        "pl-version": "105",
        "screen-name": "store-item-view-instamart",
        "sid": f"{generate_fake_session_id}",
        "swuid": f"{generate_device_id()}",
        "Tid": f"{generate_tid()}",
        "token": f"{token}",
        "User-Agent": "Swiggy-Android",
        "version-code": "1695",
        "versionCode": "1695",
        # "x-aws-waf-token": f'{waf_token}',
        "x-aws-waf-token": f'd5fa0f06-c684-449c-996d-ceb8feb52565:BQoAZN096bMAAAAA:gSgSDNCaOQrOv5U1WRUteftRLoq2lxtOHOrQQuc0vD+4Z3DwrUgZneTxIr0bKh4bKoo/tc/B5tM1Y7dL6vdP1fgUSxrL4vVm1rf/p8OF8YSCXMWGT2nm',
        "X-NETWORK-QUALITY": "GOOD"
    }



    params = {
        "lat": '28.4124',
        "lng": '77.0501',
        "pod_id": '1389633',
        "sec_pod_id": "",
        # "meta_info": "eyJwb2RzIjpbeyJwb2RfaWQiOiIxMzgzMTM0Iiwic2xhIjo0NywicHJpb3JpdHkiOjEsImJ1Y2tldF9pZCI6IjEiLCJzZXJ2aWNlYWJpbGl0eV9zdGF0dXMiOjIsIml0ZW1fZnVsZmlsbWVudF9wcmlvcml0eSI6MX1dfQ==",
        "product.product_id": web_pid,
        # "product":"7Z1AHCAPQ2",
        "page_name": "product",
        # "product.parent_product_id": "PP8VVOYNES"
    }

    random_browser = random.choice(browser_list)

    response = cureq.get(
        "https://disc.swiggy.com/api/v1/instamart/product",
        params=params,
        headers=headers,
        impersonate=random_browser,
        # impersonate="chrome110",
        timeout=5
    )
    print(response.status_code)

    if response.status_code==200:

        data = json.loads(response.text)

        # variants = data['success']['cards'][0]['card']['card']['gridElements']['infoWithStyle']['items'][0]['variations']
        # for var in variants:

        grammage = data['success']['cards'][0]['card']['card']['gridElements']['infoWithStyle']['items'][0]['variations'][0]['quantityDescription']
            # print('----',grammage)

        mrp = data['success']['cards'][0]['card']['card']['gridElements']['infoWithStyle']['items'][0]['variations'][0]['price']['mrp']['units']
        sp = data['success']['cards'][0]['card']['card']['gridElements']['infoWithStyle']['items'][0]['variations'][0]['price']['offerPrice']['units']
        discountValue = data['success']['cards'][0]['card']['card']['gridElements']['infoWithStyle']['items'][0]['variations'][0]['price']['discountValue']['units']

        osa_status = data['success']['cards'][0]['card']['card']['gridElements']['infoWithStyle']['items'][0]['variations'][0]['inventory']['inStock']

        produc_name = data['success']['cards'][0]['card']['card']['gridElements']['infoWithStyle']['items'][0]['displayName']
        brand = data['success']['cards'][0]['card']['card']['gridElements']['infoWithStyle']['items'][0]['brand' \
                                                                                                         '']
        try:
            pdp_rating_value = data['success']['cards'][0]['card']['card']['gridElements']['infoWithStyle']['items'][0]['variations'][0][
                'rating']['value']
        except:
            pdp_rating_value = '0'
        try:
            rating_count_num = \
            data['success']['cards'][0]['card']['card']['gridElements']['infoWithStyle']['items'][0]['variations'][0][
                'rating']['count']
            # Convert "14.9k" ? 14900, "1.2M" ? 1200000, else just number
            pdp_rating_count = convert_count(rating_count_num)
        except:
            pdp_rating_count = '0'

        if osa_status:
            stock_status = 'INSTOCK'
        else:
            stock_status = 'OOS'

        product = {
            "web_pid": web_pid,
            "name": produc_name,
            "brand": brand,
            "Grammage": grammage,
            "price_rp": mrp,
            "price_sp": sp,
            "discountValue": discountValue,
            "rating": pdp_rating_value,
            "stock_status": stock_status
        }

        html_content = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <title>Product Details</title>
    
                <style>
                    * {{
                        margin: 0;
                        padding: 0;
                        box-sizing: border-box;
                        font-family: Arial, sans-serif;
                    }}
    
                    body {{
                        background: #f4f6f9;
                        display: flex;
                        justify-content: center;
                        align-items: center;
                        min-height: 100vh;
                    }}
    
                    .card {{
                        width: 500px;
                        background: white;
                        border-radius: 15px;
                        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
                        overflow: hidden;
                    }}
    
                    .header {{
                        background: #2874F0;
                        color: white;
                        padding: 20px;
                        text-align: center;
                    }}
    
                    .product-body {{
                        padding: 20px;
                    }}
    
                    .product-name {{
                        font-size: 24px;
                        font-weight: bold;
                        color: #333;
                        margin-bottom: 10px;
                    }}
    
                    .brand {{
                        color: #666;
                        margin-bottom: 15px;
                    }}
    
                    .row {{
                        display: flex;
                        justify-content: space-between;
                        padding: 10px 0;
                        border-bottom: 1px solid #eee;
                    }}
    
                    .label {{
                        font-weight: bold;
                        color: #555;
                    }}
    
                    .value {{
                        color: #222;
                    }}
    
                    .price {{
                        color: #2e7d32;
                        font-size: 22px;
                        font-weight: bold;
                    }}
    
                    .rating {{
                        background: #388e3c;
                        color: white;
                        padding: 5px 10px;
                        border-radius: 5px;
                    }}
    
                    .stock {{
                        background: #4caf50;
                        color: white;
                        padding: 5px 10px;
                        border-radius: 5px;
                    }}
    
                    .footer {{
                        text-align: center;
                        padding: 15px;
                        background: #fafafa;
                    }}
    
                    .btn {{
                        background: #ff9f00;
                        color: white;
                        border: none;
                        padding: 12px 25px;
                        border-radius: 8px;
                        cursor: pointer;
                        font-size: 16px;
                    }}
    
                    .btn:hover {{
                        background: #fb8c00;
                    }}
                </style>
            </head>
            <body>
    
                <div class="card">
    
                    <div class="header">
                        <h2>Product Details</h2>
                    </div>
    
                    <div class="product-body">
    
                        <div class="product-name">{product['name']}</div>
    
                        <div class="brand">
                            Brand: <strong>{product['brand']}</strong>
                        </div>
    
                        <div class="row">
                            <span class="label">Product ID</span>
                            <span class="value">{product['web_pid']}</span>
                        </div>
    
                        <div class="row">
                            <span class="label">Pack Size</span>
                            <span class="value">{product['Grammage']}</span>
                        </div>
    
                        <div class="row">
                            <span class="label">MRP</span>
                            <span class="price">₹{product['price_rp']}</span>
                        </div>
    
                        <div class="row">
                            <span class="label">Selling Price</span>
                            <span class="price">₹{product['price_sp']}</span>
                        </div>
    
                        <div class="row">
                            <span class="label">Discount</span>
                            <span class="value">{product['discountValue']}%</span>
                        </div>
    
                        <div class="row">
                            <span class="label">Rating</span>
                            <span class="rating">⭐ {product['rating']}</span>
                        </div>
    
                        <div class="row">
                            <span class="label">Availability</span>
                            <span class="stock">{product['stock_status']}</span>
                        </div>
    
                    </div>
    
                    <div class="footer" onclick="window.history.back()">
                        <button class="btn" onclick="goBack()">← Back</button>
                    </div>
                    
                    
    
                </div>
    
            </body>
            </html>
            """

        return HTMLResponse(content=html_content)

    else:
        return response.text

@app.post("/search")
def search_product(web_pid: str = Form(...)):

    data = scrape_product(web_pid)

    return data

# scrape_product('5DMEFBCGC6')