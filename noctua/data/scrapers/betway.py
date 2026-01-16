from ..base_scraper import BaseScraper
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from time import sleep
import pandas as pd

class BetWayScraper(BaseScraper):
    def __init__(self):
        super().__init__()
        self.url = 'https://www.betway.com.ng/sport'

    def scrape(self):    
        self.driver.get(self.url)
        print("Connecting to Betway")
        try:
            cookies = WebDriverWait(self.driver, 2).until(EC.element_to_be_clickable((By.XPATH, '//button[@id="cookiePopupClose"]')))
            cookies.click()
        except:
            pass
        data_1X2 = []
        data_double_chance = []
        data_btts = []
        data_dnb = []
        upcoming = WebDriverWait(self.driver, 2).until(EC.element_to_be_clickable((By.XPATH, '//button[@value="upcoming"]')))
        upcoming.click()
        bet_type = self.driver.find_element(By.XPATH, '//div[@class="market-filter-box filtersBox"]')
        bet_type.click()
        outcome_1X2 = self.driver.find_element(By.XPATH, '//span[text()="Match Result (1X2)"]')
        outcome_1X2.click()
        sleep(5)
        events = self.driver.find_elements(By.XPATH, '//div[@class="row eventRow"]')
        fixtures = [event.get_attribute("data-eventtitle") for event in events]
        events_time = [event.get_attribute("data-eventdate") for event in events]
        odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="row eventRow"]/div/div/div/div[@class="outcome-pricedecimal "]')]
        odds = [odds[x:x+2] for x in range(0, len(odds), 2)]
        draw_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="row eventRow"]/div[@data-elementtype="outcomeRow"]/div[@class="outcomeBtnShort outcomebuttonDivoutcomeBtnShort outcomebuttonDiv"]/div/div[@class="outcome-pricedecimal drawPriceDecimal"]')]
        bet_type.click()
        outcome_double_chance = self.driver.find_element(By.XPATH, '//span[text()="Double Chance"]')
        outcome_double_chance.click() 
        for event in range(len(events)):
            try:
                event_time = events_time[event].split(' ')
                event_time = event_time[1]
                fixture = fixtures[event]
                home_win = odds[event][0]
                away_win = odds[event][1]
                draw = draw_odds[event]
            except IndexError:
                continue
            event_time = self.validate_field(event_time)
            fixture = self.validate_field(fixture)
            home_win = self.validate_field(home_win)
            draw = self.validate_field(draw)
            away_win = self.validate_field(away_win)
            data = {
                "Bookmaker": "Betway",
                "Time": event_time,
                "Fixtures": fixture,
                "1": home_win,
                "X": draw,
                "2": away_win,
            }
            data_1X2.append(data)  
        sleep(5)
        events = self.driver.find_elements(By.XPATH, '//div[@class="row eventRow"]')
        fixtures = [event.get_attribute("data-eventtitle") for event in events]
        events_time = [event.get_attribute("data-eventdate") for event in events]
        double_chances_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="row eventRow"]/div/div/div/div[@class="outcome-pricedecimal "]')]
        double_chances_odds = [double_chances_odds[x:x+3] for x in range(0, len(double_chances_odds), 3)]
        bet_type.click()
        outcome_btts = self.driver.find_element(By.XPATH, '//span[text()="Both Teams to Score (GG/NG)"]')
        outcome_btts.click()
        for event in range(len(events)):
            try:
                event_time = events_time[event].split(' ')
                event_time = event_time[1]
                fixture = fixtures[event]
                home_or_draw = double_chances_odds[event][0]
                home_or_away = double_chances_odds[event][1]
                away_or_draw = double_chances_odds[event][2]
            except IndexError:
                continue
            event_time = self.validate_field(event_time)
            fixture = self.validate_field(fixture)
            home_or_draw = self.validate_field(home_or_draw)
            home_or_away = self.validate_field(home_or_away)
            away_or_draw = self.validate_field(away_or_draw)
            data = {
                "Bookmaker": "Betway",
                "Time": event_time,
                "Fixtures": fixture,
                "1X": home_or_draw,
                "12": home_or_away,
                "X2": away_or_draw,
            }
            data_double_chance.append(data)
        sleep(5)
        events = self.driver.find_elements(By.XPATH, '//div[@class="row eventRow"]')
        fixtures = [event.get_attribute("data-eventtitle") for event in events]
        events_time = [event.get_attribute("data-eventdate") for event in events]
        btts_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="row eventRow"]/div/div/div/div[@class="outcome-pricedecimal "]')]        
        btts_odds = [btts_odds[x:x+2] for x in range(0, len(btts_odds), 2)]
        bet_type.click()
        outcome_dnb = self.driver.find_element(By.XPATH, '//span[text()="Draw No Bet"]')
        outcome_dnb.click()  
        for event in range(len(events)):
            try:
                event_time = events_time[event].split(' ')
                event_time = event_time[1]
                fixture = fixtures[event]
                btts_gg = btts_odds[event][0]
                btts_ng = btts_odds[event][1]
            except IndexError:
                continue
            event_time = self.validate_field(event_time)
            fixture = self.validate_field(fixture)
            btts_gg = self.validate_field(btts_gg)
            btts_ng = self.validate_field(btts_ng) 
            data = {
                "Bookmaker": "Betway",
                "Time": event_time,
                "Fixtures": fixture,
                "GG": btts_gg,
                "NG": btts_ng,
            }
            data_btts.append(data)  
        sleep(5)
        events = self.driver.find_elements(By.XPATH, '//div[@class="row eventRow"]')
        fixtures = [event.get_attribute("data-eventtitle") for event in events]
        events_time = [event.get_attribute("data-eventdate") for event in events]
        dnb_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="row eventRow"]/div/div/div/div[@class="outcome-pricedecimal "]')]        
        dnb_odds = [dnb_odds[x:x+2] for x in range(0, len(dnb_odds), 2)]
        for event in range(len(events)):
            try:
                event_time = events_time[event].split(' ')
                event_time = event_time[1]
                fixture = fixtures[event]
                dnb_1 = dnb_odds[event][0]
                dnb_2 = dnb_odds[event][1]
            except IndexError:
                continue
            event_time = self.validate_field(event_time)
            fixture = self.validate_field(fixture)
            dnb_1 = self.validate_field(dnb_1)
            dnb_2 = self.validate_field(dnb_2)
            data = {
                "Bookmaker": "Betway",
                "Time": event_time,
                "Fixtures": fixture,
                "1 DNB": dnb_1,
                "2 DNB": dnb_2,
            }
            data_dnb.append(data)
        df = pd.DataFrame(data_1X2)
        self.dfs_1X2.append(df)
        df = pd.DataFrame(data_double_chance)
        self.dfs_double_chance.append(df)
        df = pd.DataFrame(data_btts)
        self.dfs_btts.append(df)
        df = pd.DataFrame(data_dnb)
        self.dfs_dnb.append(df)
