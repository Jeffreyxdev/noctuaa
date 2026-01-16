from ..base_scraper import BaseScraper
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from time import sleep
import pandas as pd

class BetKingScraper(BaseScraper):
    def __init__(self):
        super().__init__()
        self.url = 'https://www.betking.com/sports/s/event/date/0/1/0/0'

    def scrape(self):
        self.driver.get(self.url)
        print("Connecting to Betking")
        sleep(5)
        try:
            cookies = self.driver.find_element(By.XPATH, '//a[@id="cookieBoxClose"]')
            cookies.click()
        except:
            pass
        data_1X2 = []
        data_double_chance = []
        data_total_goals = []
        data_btts = []
        data_dnb = []
        data_odd_even = []
        home_odds = []
        draw_odds = []
        away_odds = []
        home_or_draw_odds = []
        home_or_away_odds = []
        away_or_draw_odds = []
        over_odds = []
        under_odds = []
        events = self.driver.find_elements(By.XPATH, '//span[@ng-mouseleave="sportsCtrl.cancelEventPerc()"]')      
        fixtures = [fixture.text.replace('-', 'v') for fixture in events]
        odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@ng-if="(odd != null && odd.isOddValue)"] | //div[@ng-if="odd == null"]')]
        odds = [odds[x:x+8] for x in range(0, len(odds), 8)]
        events_time = [elem.text for elem in self.driver.find_elements(By.XPATH, '//td[@class="eventDate col-1"]')]
        btts_elem = self.driver.find_element(By.XPATH, '//div[text()="GG/NG"]')
        btts_elem.click()
        sleep(5)
        for event in range(len(events)):
            try:
                home_odd = odds[event][0]
                home_odds.append(home_odd)
                draw_odd = odds[event][1]
                draw_odds.append(draw_odd)
                away_odd = odds[event][2]
                away_odds.append(away_odd)
                home_or_draw_odd = odds[event][3]
                home_or_draw_odds.append(home_or_draw_odd)
                home_or_away_odd = odds[event][4]
                home_or_away_odds.append(home_or_away_odd)
                away_or_draw_odd = odds[event][5]
                away_or_draw_odds.append(away_or_draw_odd)
                over_odd = odds[event][6]
                over_odds.append(over_odd)
                under_odd = odds[event][7]
                under_odds.append(under_odd)
            except IndexError:
                continue
        for event in range(len(events)):
            try:
                event_time = events_time[event]
                fixture = fixtures[event]
                home_win = home_odds[event]
                draw = draw_odds[event]
                away_win = away_odds[event]
                home_or_draw = home_or_draw_odds[event]
                home_or_away = home_or_away_odds[event]
                away_or_draw = away_or_draw_odds[event]
                over = over_odds[event]
                under = under_odds[event]
            except IndexError:
                continue
            event_time = self.validate_field(event_time)
            fixture = self.validate_field(fixture)
            home_win = self.validate_field(home_win)
            draw = self.validate_field(draw)
            away_win = self.validate_field(away_win)
            home_or_draw = self.validate_field(home_or_draw)
            home_or_away = self.validate_field(home_or_away)
            away_or_draw = self.validate_field(away_or_draw)
            over = self.validate_field(over)
            under = self.validate_field(under)
            data = {
                "Bookmaker": "Betking",
                "Time": event_time,
                "Fixtures": fixture,
                "1": home_win,
                "X": draw,
                "2": away_win,
            }
            data_1X2.append(data)
            data = {
                "Bookmaker": "Betking",
                "Time": event_time,
                "Fixtures": fixture,
                "1X": home_or_draw,
                "12": home_or_away,
                "X2": away_or_draw,            
            }
            data_double_chance.append(data)
            data = {
                "Bookmaker": "Betking",
                "Time": event_time,
                "Fixtures": fixture,
                "Over": over,
                "Under": under,            
            }
            data_total_goals.append(data)
        events = self.driver.find_elements(By.XPATH, '//span[@ng-mouseleave="sportsCtrl.cancelEventPerc()"]')      
        fixtures = [fixture.text.replace('-', 'v') for fixture in events]
        btts_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@ng-if="(odd != null && odd.isOddValue)"] | //div[@ng-if="odd == null"]')]
        btts_odds = [btts_odds[x:x+2] for x in range(0, len(btts_odds), 2)]
        events_time = [elem.text for elem in self.driver.find_elements(By.XPATH, '//td[@class="eventDate col-1"]')]
        dnb_elem = self.driver.find_element(By.XPATH, '//div[text()="DNB"]')
        dnb_elem.click()
        sleep(5)
        for event in range(len(events)):
            try:
                event_time = events_time[event]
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
                "Bookmaker": "Betking",
                "Time": event_time,
                "Fixtures": fixture,
                "GG": btts_gg,
                "NG": btts_ng,
            }
            data_btts.append(data) 
        events = self.driver.find_elements(By.XPATH, '//span[@ng-mouseleave="sportsCtrl.cancelEventPerc()"]')      
        fixtures = [fixture.text.replace('-', 'v') for fixture in events]
        dnb_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@ng-if="(odd != null && odd.isOddValue)"] | //div[@ng-if="odd == null"]')]
        dnb_odds = [dnb_odds[x:x+2] for x in range(0, len(dnb_odds), 2)]
        events_time = [elem.text for elem in self.driver.find_elements(By.XPATH, '//td[@class="eventDate col-1"]')]
        odd_even_elem = self.driver.find_element(By.XPATH, '//div[text()="Odd/Even"]')
        odd_even_elem.click()
        sleep(5)
        for event in range(len(events)):
            try:
                event_time = events_time[event]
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
                "Bookmaker": "Betking",
                "Time": event_time,
                "Fixtures": fixture,
                "1 DNB": dnb_1,
                "2 DNB": dnb_2,
            }
            data_dnb.append(data)
        events = self.driver.find_elements(By.XPATH, '//span[@ng-mouseleave="sportsCtrl.cancelEventPerc()"]')      
        fixtures = [fixture.text.replace('-', 'v') for fixture in events]
        odd_even_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@ng-if="(odd != null && odd.isOddValue)"] | //div[@ng-if="odd == null"]')]
        odd_even_odds = [odd_even_odds[x:x+2] for x in range(0, len(odd_even_odds), 2)]
        events_time = [elem.text for elem in self.driver.find_elements(By.XPATH, '//td[@class="eventDate col-1"]')]
        for event in range(len(events)):
            try:
                event_time = events_time[event]
                fixture = fixtures[event]
                odd = odd_even_odds[event][0]
                even = odd_even_odds[event][1]
            except IndexError:
                continue
            event_time = self.validate_field(event_time)
            fixture = self.validate_field(fixture)
            odd = self.validate_field(odd)
            even = self.validate_field(even)
            data = {
                "Bookmaker": "Betking",
                "Time": event_time,
                "Fixtures": fixture,
                "Odd": odd,
                "Even": even,
            }
            data_odd_even.append(data)
        df = pd.DataFrame(data_1X2)
        self.dfs_1X2.append(df)
        df = pd.DataFrame(data_double_chance)
        self.dfs_double_chance.append(df)
        df = pd.DataFrame(data_total_goals)
        self.dfs_total_goals.append(df)
        df = pd.DataFrame(data_btts)
        self.dfs_btts.append(df)
        df = pd.DataFrame(data_dnb)
        self.dfs_dnb.append(df)
        df = pd.DataFrame(data_odd_even)
        self.dfs_odd_even.append(df)
