import asyncio
import random
import os
import pandas as pd
from playwright.async_api import async_playwright
from playwright_stealth import Stealth
from bs4 import BeautifulSoup
from datetime import datetime

# Configuration
BASE_URL = "https://batdongsan.com.vn/ban-can-ho-chung-cu-ha-noi"
USER_DATA_DIR = "./playwright_user_data"
OUTPUT_FILE = "data/raw_batdongsan_ha_noi_deep.csv"
START_PAGE = 1
END_PAGE = 1000  # For testing
DEEP_CRAWL = True

# List of all expected fields to ensure consistent CSV header
COLUMNS = [
    'title', 'link', 'price_list', 'area_list', 'location_list', 'date_list',
    'price_detail', 'area_detail', 'project', 'bedrooms', 'bathrooms', 
    'direction', 'balcony_direction', 'legal', 'furniture', 'address',
    'listing_id', 'date_posted', 'date_expires', 'listing_type', 'description', 
    'crawl_date'
]

async def extract_detail_data(html):
    soup = BeautifulSoup(html, 'lxml')
    details = {col: None for col in COLUMNS} # Initialize all as None
    
    # Description
    desc_el = soup.select_one('.re__detail-content') or soup.find('div', itemprop="description")
    if desc_el:
        details['description'] = desc_el.get_text(strip=True, separator='\n')
    
    # Summary Short Info (Price, Area, Date, ID)
    items = soup.select('.re__pr-short-info-item')
    for item in items:
        title = item.select_one('.re__pr-short-info-title').get_text(strip=True).lower() if item.select_one('.re__pr-short-info-title') else ""
        value = item.select_one('.re__pr-short-info-value').get_text(strip=True) if item.select_one('.re__pr-short-info-value') else ""
        
        if 'mức giá' in title: details['price_detail'] = value
        elif 'diện tích' in title: details['area_detail'] = value
        elif 'ngày đăng' in title: details['date_posted'] = value
        elif 'ngày hết hạn' in title: details['date_expires'] = value
        elif 'mã tin' in title: details['listing_id'] = value
        elif 'loại tin' in title: details['listing_type'] = value
        elif 'phòng ngủ' in title: details['bedrooms'] = value

    # Technical Specs Table
    specs = soup.select('.re__pr-specs-content-item') or soup.select('.re__pr-specs-content-item-title')
    for spec in specs:
        # Some versions use classes, some use simple structure
        name_el = spec.select_one('.re__pr-specs-res-name') or spec.select_one('.re__pr-specs-content-item-title')
        value_el = spec.select_one('.re__pr-specs-res-value') or spec.select_one('.re__pr-specs-content-item-value')
        
        if name_el and value_el:
            name = name_el.get_text(strip=True).lower()
            value = value_el.get_text(strip=True)
            
            if 'dự án' in name: details['project'] = value
            elif 'phòng ngủ' in name: details['bedrooms'] = value
            elif 'số toilet' in name or 'wc' in name: details['bathrooms'] = value
            elif 'hướng nhà' in name: details['direction'] = value
            elif 'hướng ban công' in name: details['balcony_direction'] = value
            elif 'pháp lý' in name: details['legal'] = value
            elif 'nội thất' in name: details['furniture'] = value
            elif 'diện tích' in name and not details['area_detail']: details['area_detail'] = value

    # Address
    # Sometimes in re__pr-short-info-item or breadcrumbs
    addr_el = soup.find('span', string=lambda x: x and 'Địa chỉ' in x)
    if addr_el:
        details['address'] = addr_el.find_next_sibling('span').get_text(strip=True) if addr_el.find_next_sibling('span') else None
    
    # Project link
    proj_el = soup.select_one('.re__project-link') or soup.select_one('.re__pr-project a')
    if proj_el and not details['project']:
        details['project'] = proj_el.get_text(strip=True)

    return details

async def extract_page_listings(html):
    soup = BeautifulSoup(html, 'lxml')
    listings = []
    cards = soup.select('div.re__card-full-container') or soup.select('div.js__card')
    
    for card in cards:
        try:
            link_el = card.select_one('a.js__product-link-for-product-id')
            if not link_el: continue
            
            listings.append({
                'title': card.select_one('h3.re__card-title').get_text(strip=True) if card.select_one('h3.re__card-title') else None,
                'link': "https://batdongsan.com.vn" + link_el['href'],
                'price_list': card.select_one('span.re__card-config-price').get_text(strip=True) if card.select_one('span.re__card-config-price') else None,
                'area_list': card.select_one('span.re__card-config-area').get_text(strip=True) if card.select_one('span.re__card-config-area') else None,
                'location_list': card.select_one('div.re__card-location').get_text(strip=True) if card.select_one('div.re__card-location') else None,
                'date_list': card.select_one('span.re__card-published-info-published-at').get_text(strip=True) if card.select_one('span.re__card-published-info-published-at') else None,
            })
        except Exception as e:
            print(f"Error parsing card: {e}")
            
    return listings

async def crawl():
    os.makedirs("data", exist_ok=True)
    
    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(
            user_data_dir=USER_DATA_DIR,
            headless=False,
            args=["--disable-blink-features=AutomationControlled"]
        )
        
        page = await context.new_page()
        await Stealth().apply_stealth_async(page)
        
        for i in range(START_PAGE, END_PAGE + 1):
            list_url = f"{BASE_URL}/p{i}" if i > 1 else BASE_URL
            print(f"\n--- Crawling page {i}: {list_url} ---")
            
            try:
                await page.goto(list_url, wait_until="domcontentloaded", timeout=60000)
                
                # Check for Cloudflare
                if "security verification" in (await page.content()).lower():
                    print("!!! VUI LÒNG XÁC MINH TRÊN TRÌNH DUYỆT ĐỂ TIẾP TỤC !!!")
                    await page.wait_for_selector('div.re__card-full-container', timeout=600000)
                
                await asyncio.sleep(random.uniform(2, 4))
                
                html = await page.content()
                listings = await extract_page_listings(html)
                print(f"Loaded {len(listings)} items from page {i}")
                
                for idx, item in enumerate(listings):
                    # Prepare skeleton with all columns
                    row = {col: None for col in COLUMNS}
                    row.update(item) # Populate list data
                    
                    if DEEP_CRAWL:
                        print(f"  -> Deep crawling [{idx+1}/{len(listings)}]: {item['link']}")
                        try:
                            # Visit detail page
                            await page.goto(item['link'], wait_until="domcontentloaded", timeout=60000)
                            
                            # Small wait for dynamic components
                            await asyncio.sleep(random.uniform(2, 3))
                            
                            # Handle Cloudflare on detail page too!
                            if "security verification" in (await page.content()).lower():
                                print("     !!! Verification triggered on detail page. Please solve it !!!")
                                # Wait for any common detail page element
                                await page.wait_for_selector('.re__detail-content, .re__pr-specs-content', timeout=300000)
                            
                            detail_html = await page.content()
                            details = await extract_detail_data(detail_html)
                            row.update(details) # Deep merge
                            
                        except Exception as e:
                            print(f"     Error deep crawling {item['link']}: {e}")
                    
                    row['crawl_date'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    
                    # Manual row filtering to keep order and remove extraneous keys if any
                    final_row = {col: row.get(col) for col in COLUMNS}
                    
                    df = pd.DataFrame([final_row])
                    df.to_csv(OUTPUT_FILE, mode='a', index=False, header=not os.path.exists(OUTPUT_FILE))
                
            except Exception as e:
                print(f"Error on page {i}: {e}")
                break
                
        await context.close()
        print(f"\nFinished! Advanced data saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    asyncio.run(crawl())
