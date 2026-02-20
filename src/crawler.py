# -*- coding: utf-8 -*-
"""
爬虫模块 - 获取安居客二手房数据
功能：从安居客网站爬取北京市东城区、海淀区、通州区、怀柔区的二手房数据
数据来源：安居客移动端网站 (m.anjuke.com)

策略：列表页获取房源链接 + 详情页获取完整信息（楼层、年代、装修等）
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import numpy as np
import time
import random
import re
import os
from datetime import datetime

# 尝试导入fake_useragent
try:
    from fake_useragent import UserAgent
    HAS_FAKE_UA = True
except ImportError:
    HAS_FAKE_UA = False


class CrawlerConfig:
    """爬虫配置类"""
    
    # 城区URL路径映射
    DISTRICT_PATHS = {
        '东城区': 'dongchenga',
        '海淀区': 'haidian',
        '通州区': 'tongzhou',
        '怀柔区': 'huairou'
    }
    
    # 安居客移动端基础URL
    BASE_URL = 'https://m.anjuke.com/bj/sale/'
    
    # User-Agent池
    USER_AGENTS = [
        'Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1',
        'Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1',
    ]
    
    @staticmethod
    def get_random_ua():
        if HAS_FAKE_UA:
            try:
                return UserAgent().random
            except:
                pass
        return random.choice(CrawlerConfig.USER_AGENTS)
    
    @staticmethod
    def get_headers(referer=None):
        return {
            'User-Agent': CrawlerConfig.get_random_ua(),
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Referer': referer or 'https://m.anjuke.com/bj/',
        }
    
    @staticmethod
    def random_delay(min_sec=1.0, max_sec=2.5):
        delay = random.uniform(min_sec, max_sec)
        time.sleep(delay)


class AnjukeCrawler:
    """
    安居客二手房爬虫类
    
    采用两步爬取策略：
    1. 列表页：获取房源链接和基本信息
    2. 详情页：获取楼层、年代、装修、小区等完整信息
    """
    
    def __init__(self):
        self.session = requests.Session()
        self.data = []
        
    def _make_request(self, url, max_retries=3):
        """发送HTTP请求"""
        for attempt in range(max_retries):
            try:
                CrawlerConfig.random_delay()
                headers = CrawlerConfig.get_headers()
                response = self.session.get(url, headers=headers, timeout=15)
                
                if response.status_code == 200:
                    return response
                elif response.status_code == 403:
                    print(f"        ⚠️ 反爬限制(403)，等待重试... ({attempt + 1}/{max_retries})")
                    time.sleep(random.uniform(10, 20))
                else:
                    print(f"        ⚠️ HTTP {response.status_code}")
                    time.sleep(3)
            except Exception as e:
                print(f"        ❌ 请求错误: {e}")
                time.sleep(3)
        return None
    
    def parse_list_page(self, html_content, district_name):
        """
        解析列表页，获取房源基本信息和详情页链接
        """
        houses = []
        soup = BeautifulSoup(html_content, 'lxml')
        
        # 查找所有房源项 <li class="item-wrap">
        items = soup.select('li.item-wrap')
        
        for item in items:
            try:
                house = {}
                
                # 获取详情页链接
                link = item.select_one('a.cell-wrap')
                if link:
                    href = link.get('href', '')
                    if href and '/sale/' in href:
                        house['链接'] = href if href.startswith('http') else 'https://m.anjuke.com' + href
                    else:
                        continue
                else:
                    continue
                
                # 标题
                title = item.select_one('.content-title')
                house['标题'] = title.get_text(strip=True) if title else ''
                
                # 描述信息
                desc_items = item.select('.desc-wrap-community .content-desc')
                desc_texts = [d.get_text(strip=True) for d in desc_items if d.get_text(strip=True)]
                
                orientations = ['南北', '东西', '南', '北', '东', '西', '东南', '西南', '东北', '西北']
                
                for text in desc_texts:
                    if '室' in text and '厅' in text:
                        house['户型'] = text
                    elif '㎡' in text:
                        house['建筑面积'] = text
                    elif text in orientations:
                        house['朝向'] = text
                
                # 区域
                for text in reversed(desc_texts):
                    if text not in orientations and '室' not in text and '㎡' not in text and text not in ['东城', '海淀', '通州', '怀柔']:
                        house['区域'] = text
                        break
                
                house['城区'] = district_name
                
                # 标签
                tags = item.select('.highlight-tag')
                tag_texts = [t.get_text(strip=True) for t in tags]
                house['标签'] = ','.join(tag_texts)
                
                # 总价
                price = item.select_one('.content-price')
                house['总价(万)'] = price.get_text(strip=True) if price else ''
                
                # 单价
                unit_price = item.select_one('.house-avg-price')
                house['单价(元/平)'] = unit_price.get_text(strip=True) if unit_price else ''
                
                if house.get('链接') and house.get('总价(万)'):
                    houses.append(house)
                    
            except Exception as e:
                continue
        
        return houses
    
    def parse_detail_page(self, html_content):
        """
        解析详情页，获取楼层、年代、装修、小区等完整信息
        
        数据来源：
        1. meta keywords: 包含年代、朝向、装修、建筑类型
        2. houseinfo-list: 包含楼层、装修、年代、小区等
        """
        detail = {}
        soup = BeautifulSoup(html_content, 'lxml')
        
        try:
            # 1. 从meta keywords提取信息
            # 格式: "御墅临枫二手房，870万，2室2厅1卫，130平米，66924.0元/平米，2006年，南北，精装修，普通住宅"
            keywords_meta = soup.select_one('meta[name="keywords"]')
            if keywords_meta:
                keywords = keywords_meta.get('content', '')
                parts = [p.strip() for p in keywords.split('，')]
                
                for part in parts:
                    # 年代 (如 "2006年")
                    if re.match(r'^\d{4}年$', part):
                        detail['建筑年代'] = part
                    # 装修 (如 "精装修"、"简装修"、"毛坯")
                    elif '装修' in part or part in ['精装', '简装', '毛坯', '豪装']:
                        detail['装修'] = part
                    # 建筑类型 (如 "普通住宅"、"公寓"、"别墅")
                    elif '住宅' in part or '公寓' in part or '别墅' in part or '平房' in part:
                        detail['建筑类型'] = part
                    # 小区名称 (如 "御墅临枫二手房")
                    elif '二手房' in part:
                        detail['小区名称'] = part.replace('二手房', '')
            
            # 2. 从houseinfo-list提取详细信息
            # 结构: <li><div class="list-item"><span class="title">楼层</span><span class="text">低层(共6层)</span></div></li>
            for li in soup.select('.houseinfo-list li'):
                list_items = li.select('.list-item')
                for item in list_items:
                    title_span = item.select_one('.title')
                    text_span = item.select_one('.text')
                    
                    if title_span and text_span:
                        key = title_span.get_text(strip=True)
                        value = text_span.get_text(strip=True)
                        
                        if key == '楼层' and value:
                            detail['楼层'] = value
                        elif key == '装修' and value:
                            detail['装修'] = value
                        elif key == '年代' and value:
                            detail['建筑年代'] = value
                        elif key == '小区' and value:
                            detail['小区名称'] = value
                        elif key == '类型' and value:
                            detail['建筑类型'] = value
                        elif key == '朝向' and value:
                            detail['朝向'] = value
            
            # 3. 从标题推断电梯信息
            title_elem = soup.select_one('h1')
            title_text = title_elem.get_text(strip=True) if title_elem else ''
            full_text = soup.get_text()
            
            if '电梯' in title_text or '电梯' in full_text[:2000]:
                detail['电梯'] = '有电梯'
            else:
                detail['电梯'] = '未知'
                
        except Exception as e:
            pass
        
        return detail
    
    def crawl_district(self, district_name, max_pages=100, target_count=3000, output_file='beijing_housing_raw_data.csv'):
        """
        爬取指定城区数据
        每10条保存一次，支持断点续爬
        """
        print(f"\n{'='*60}")
        print(f"开始爬取: {district_name}")
        print(f"{'='*60}")
        
        district_path = CrawlerConfig.DISTRICT_PATHS.get(district_name)
        if not district_path:
            print(f"  ❌ 未知城区: {district_name}")
            return []
        
        # 读取已有数据和进度
        all_existing_data = []
        district_data = []
        start_page = 1
        crawled_urls = set()
        
        progress_file = f'.progress_{district_name}.txt'
        
        if os.path.exists(output_file):
            try:
                existing_df = pd.read_csv(output_file)
                all_existing_data = existing_df.to_dict('records')
                # 获取当前城区已爬取的数据
                district_existing = existing_df[existing_df['城区'] == district_name]
                district_data = district_existing.to_dict('records')
                crawled_urls = set(district_existing['链接'].tolist())
                print(f"  📂 已有 {len(district_data)} 条{district_name}数据")
            except Exception as e:
                print(f"  ⚠️ 读取已有数据失败: {e}")
        
        # 读取进度文件
        if os.path.exists(progress_file):
            try:
                with open(progress_file, 'r') as f:
                    start_page = int(f.read().strip())
                print(f"  📍 从第 {start_page} 页继续")
            except:
                pass
        
        if len(district_data) >= target_count:
            print(f"  ✅ 已达目标 {target_count} 条，跳过")
            return district_data
        
        page = start_page
        failures = 0
        empty_pages = 0
        items_since_last_save = 0
        
        while page <= max_pages and len(district_data) < target_count:
            # 构建列表页URL
            if page == 1:
                url = f"{CrawlerConfig.BASE_URL}{district_path}/"
            else:
                url = f"{CrawlerConfig.BASE_URL}{district_path}/p{page}/"
            
            print(f"\n  📄 第{page}页: {url}")
            
            response = self._make_request(url)
            
            if not response:
                failures += 1
                if failures >= 3:
                    print(f"  ❌ 连续失败3次，保存进度后停止")
                    # 保存进度
                    with open(progress_file, 'w') as f:
                        f.write(str(page))
                    break
                page += 1
                continue
            
            failures = 0
            
            # 解析列表页
            houses = self.parse_list_page(response.text, district_name)
            
            if not houses:
                empty_pages += 1
                print(f"    ⚠️ 未提取到数据")
                if empty_pages >= 3:
                    print(f"  ⚠️ 连续3页无数据，可能已到最后")
                    break
                page += 1
                continue
            else:
                empty_pages = 0
                # 过滤已爬取的URL
                new_houses = [h for h in houses if h.get('链接') not in crawled_urls]
                print(f"    发现 {len(houses)} 条房源，新房源 {len(new_houses)} 条")
            
            # 访问每个详情页获取完整信息
            for i, house in enumerate(new_houses):
                if len(district_data) >= target_count:
                    break
                
                detail_url = house.get('链接', '')
                if not detail_url or detail_url in crawled_urls:
                    continue
                
                # 获取详情页
                detail_response = self._make_request(detail_url)
                
                if detail_response:
                    detail = self.parse_detail_page(detail_response.text)
                    house.update(detail)
                    district_data.append(house)
                    crawled_urls.add(detail_url)
                    items_since_last_save += 1
                    
                    # 显示进度
                    floor_info = house.get('楼层', '未知')[:10]
                    year_info = house.get('建筑年代', '未知')
                    print(f"      [{len(district_data)}] ✅ {house.get('小区名称', '')[:8]} | {house.get('总价(万)', '')}万 | {floor_info} | {year_info}")
                    
                    # 每10条保存一次并随机停顿
                    if items_since_last_save >= 10:
                        # 合并数据并保存
                        other_data = [d for d in all_existing_data if d.get('城区') != district_name]
                        save_data = other_data + district_data
                        save_df = pd.DataFrame(save_data)
                        save_df.to_csv(output_file, index=False, encoding='utf-8-sig')
                        
                        # 保存进度
                        with open(progress_file, 'w') as f:
                            f.write(str(page))
                        
                        # 随机停顿3-8秒
                        pause_time = random.uniform(3, 8)
                        print(f"      💾 已保存 {len(save_data)} 条，休息 {pause_time:.1f} 秒...")
                        time.sleep(pause_time)
                        items_since_last_save = 0
                else:
                    # 详情页获取失败，仍保存基本信息
                    district_data.append(house)
                    crawled_urls.add(detail_url)
                    items_since_last_save += 1
                    print(f"      [{len(district_data)}] ⚠️ {house.get('标题', '')[:15]} (详情获取失败)")
            
            print(f"  📊 {district_name}已获取: {len(district_data)} 条")
            
            # 保存当前页进度
            with open(progress_file, 'w') as f:
                f.write(str(page + 1))
            
            if len(district_data) >= target_count:
                print(f"  ✅ 已达目标 {target_count} 条")
                break
            
            page += 1
            
            # 每5页额外休息
            if page % 5 == 0:
                pause_time = random.uniform(8, 15)
                print(f"  💤 每5页休息 {pause_time:.1f} 秒...")
                time.sleep(pause_time)
        
        # 最终保存
        other_data = [d for d in all_existing_data if d.get('城区') != district_name]
        save_data = other_data + district_data
        save_df = pd.DataFrame(save_data)
        save_df.to_csv(output_file, index=False, encoding='utf-8-sig')
        
        # 清理进度文件
        if os.path.exists(progress_file):
            os.remove(progress_file)
        
        print(f"\n{district_name} 完成，共 {len(district_data)} 条")
        return district_data
    
    def crawl_all_districts(self, target_per_district=3000, output_file='beijing_housing_raw_data.csv'):
        """
        爬取所有城区
        每爬完一个城区就保存一次，支持断点续爬
        """
        all_data = []
        district_names = list(CrawlerConfig.DISTRICT_PATHS.keys())
        
        # 检查是否有已存在的数据文件
        completed_districts = set()
        if os.path.exists(output_file):
            try:
                existing_df = pd.read_csv(output_file)
                all_data = existing_df.to_dict('records')
                # 检查每个城区是否已达标
                for district in district_names:
                    district_count = len(existing_df[existing_df['城区'] == district])
                    if district_count >= target_per_district:
                        completed_districts.add(district)
                print(f"\n📂 发现已有数据文件，共 {len(all_data)} 条")
                print(f"   已完成城区: {completed_districts if completed_districts else '无'}")
            except Exception as e:
                print(f"⚠️ 读取已有文件失败: {e}，将重新开始")
        
        for i, district_name in enumerate(district_names):
            # 跳过已完成的城区
            if district_name in completed_districts:
                print(f"\n⏭️ 跳过已完成城区: {district_name}")
                continue
            
            data = self.crawl_district(district_name, target_count=target_per_district, output_file=output_file)
            
            # 重新读取最新数据
            if os.path.exists(output_file):
                try:
                    all_data = pd.read_csv(output_file).to_dict('records')
                except:
                    pass
            
            if i < len(district_names) - 1:
                remaining = [d for d in district_names[i+1:] if d not in completed_districts]
                if remaining:
                    pause_time = random.uniform(15, 25)
                    print(f"\n{'='*40}")
                    print(f"休息 {pause_time:.1f} 秒后继续下一城区...")
                    print(f"剩余城区: {remaining}")
                    print(f"{'='*40}")
                    time.sleep(pause_time)
        
        self.data = all_data
        return all_data


def run_crawler(output_file='beijing_housing_raw_data.csv', target_per_district=3000):
    """
    运行爬虫
    
    参数:
        output_file: 输出文件名
        target_per_district: 每个城区目标数据量（默认3000条）
    """
    print("="*70)
    print("           安居客北京二手房数据爬虫")
    print("           (列表页+详情页双重爬取)")
    print("="*70)
    print(f"时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"目标: {', '.join(CrawlerConfig.DISTRICT_PATHS.keys())}")
    print(f"每区目标: {target_per_district} 条")
    print(f"输出文件: {output_file}")
    print("="*70)
    
    crawler = AnjukeCrawler()
    data = crawler.crawl_all_districts(target_per_district, output_file)
    
    df = pd.DataFrame(data)
    
    if len(df) > 0:
        # 最终保存
        df.to_csv(output_file, index=False, encoding='utf-8-sig')
        print(f"\n{'='*70}")
        print(f"爬取完成！")
        print(f"{'='*70}")
        print(f"总数据量: {len(df)} 条")
        print(f"保存至: {output_file}")
        print(f"\n各城区数据量:")
        print(df['城区'].value_counts())
        print(f"\n数据字段: {list(df.columns)}")
        
        # 检查关键字段的填充率
        print(f"\n关键字段填充率:")
        key_fields = ['楼层', '建筑年代', '装修', '小区名称', '建筑类型', '电梯']
        for field in key_fields:
            if field in df.columns:
                filled = df[field].notna().sum()
                rate = filled / len(df) * 100
                print(f"  {field}: {filled}/{len(df)} ({rate:.1f}%)")
    else:
        print("\n⚠️ 未获取到数据")
    
    return df


if __name__ == '__main__':
    run_crawler()