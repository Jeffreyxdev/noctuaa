from selenium import webdriver
from selenium_stealth import stealth
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from time import sleep
import pandas as pd
from abc import ABC, abstractmethod


class WebBrowser:
    """Creating the web driver class"""
    def __init__(self):
        self.chrome_options = webdriver.ChromeOptions()
        self.driver = self.create_driver()

    def create_options(self):
        arg_window_size = '--window-size=1000,800'
        self.chrome_options.add_argument(arg_window_size)
        self.chrome_options.add_argument('start-maximized')
        self.chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        self.chrome_options.add_experimental_option('excludeSwitches',
                                                    ['enable-automation'])
        self.chrome_options.add_experimental_option('useAutomationExtension',
                                                    False)
        return self.chrome_options

    def create_driver(self):
        self.create_options()
        driver = webdriver.Chrome(options=self.chrome_options)
        stealth(
            driver,
            user_agent=
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) '
            'Chrome/83.0.4103.53 Safari/537.36',
            languages=['en-US', 'en'],
            vendor='Google Inc.',
            platform='Win32',
            webgl_vendor='Intel Inc.',
            renderer='Intel Iris OpenGL Engine',
            fix_hairline=False,
            run_on_insecure_origins=False,
        )
        return driver

    def quit(self):
        self.driver.quit()


class BaseScraper(WebBrowser):
    def __init__(self):
        super().__init__()
        self.dfs_1X2 = []
        self.dfs_double_chance = []
        self.dfs_total_goals = []
        self.dfs_btts = []
        self.dfs_dnb = []
        self.dfs_odd_even = []
        self.fixture_list = []

    def validate_field(self, field):
        if field:
            x = field
            if x == "-" or x == "1X" or x == "X2" or x == "12":
                field = None
        else:
            field = None
        return field

    @abstractmethod
    def scrape(self):
        pass

    def get_data(self):
        return {
            '1X2': self.create_df_1X2(),
            'DoubleChance': self.create_df_double_chance(),
            'TotalGoals': self.create_df_total_goals(),
            'BTTS': self.create_df_btts(),
            'DNB': self.create_df_dnb(),
            'OddEven': self.create_df_odd_even()
        }

    def create_df_1X2(self):
        if not self.dfs_1X2: return pd.DataFrame()
        df = pd.concat(self.dfs_1X2)
        df['1'] = pd.to_numeric(df['1'], errors='coerce')
        df['X'] = pd.to_numeric(df['X'], errors='coerce')
        df['2'] = pd.to_numeric(df['2'], errors='coerce')
        return df
  
    def create_df_double_chance(self):
        if not self.dfs_double_chance: return pd.DataFrame()
        df = pd.concat(self.dfs_double_chance)
        df['1X'] = pd.to_numeric(df['1X'], errors='coerce')
        df['12'] = pd.to_numeric(df['12'], errors='coerce')
        df['X2'] = pd.to_numeric(df['X2'], errors='coerce')
        return df
    
    def create_df_total_goals(self):
        if not self.dfs_total_goals: return pd.DataFrame()
        df = pd.concat(self.dfs_total_goals)
        df['Over'] = pd.to_numeric(df['Over'], errors='coerce')
        df['Under'] = pd.to_numeric(df['Under'], errors='coerce')
        return df
    
    def create_df_btts(self):
        if not self.dfs_btts: return pd.DataFrame()
        df = pd.concat(self.dfs_btts)
        df['GG'] = pd.to_numeric(df['GG'], errors='coerce')
        df['NG'] = pd.to_numeric(df['NG'], errors='coerce') 
        return df
    
    def create_df_dnb(self):
        if not self.dfs_dnb: return pd.DataFrame()
        df = pd.concat(self.dfs_dnb)
        df['1 DNB'] = pd.to_numeric(df['1 DNB'], errors='coerce')
        df['2 DNB'] = pd.to_numeric(df['2 DNB'], errors='coerce')  
        return df
    
    def create_df_odd_even(self):
        if not self.dfs_odd_even: return pd.DataFrame()
        df = pd.concat(self.dfs_odd_even)
        df['Odd'] = pd.to_numeric(df['Odd'], errors='coerce')
        df['Even'] = pd.to_numeric(df['Even'], errors='coerce') 
        return df 
        self.url_sportybet = 'https://www.sportybet.com/ng/sport/football/upcoming?time=24'
        self.url_bet9ja = 'https://web.bet9ja.com/Sport/OddsToday.aspx?IDSport=590'
        self.url_betking = 'https://www.betking.com/sports/s/event/date/0/1/0/0'
        self.url_betway = 'https://www.betway.com.ng/sport'
        
    def bookmakers(self):
        try:
            self.betking()
            self.bet9ja()
            self.sportybet()
            self.betway()
        except Exception as e:
            print(e)
            print("[ERROR!] - Something Went Wrong, Scraping Incomplete... Please Try Again.")
            
