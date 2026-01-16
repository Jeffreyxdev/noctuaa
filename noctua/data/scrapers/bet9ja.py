from ..base_scraper import BaseScraper
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from time import sleep
import pandas as pd

class Bet9jaScraper(BaseScraper):
    def __init__(self):
        super().__init__()
        self.url = 'https://web.bet9ja.com/Sport/OddsToday.aspx?IDSport=590'
        
    def scrape(self):
        self.driver.get(self.url)
        print("Connecting to Bet9ja")
        try:
            close_ad = WebDriverWait(self.driver, 2).until(EC.element_to_be_clickable((By.XPATH, '//button[@class="novasdk-inbox-app-widget__close"]')))
            close_ad.click()
        except:
            pass
        data_1X2 = []
        data_double_chance = []
        data_total_goals = []
        data_btts = []
        data_dnb = []
        data_odd_even = []
        events = self.driver.find_elements(By.XPATH, '//div[@class="Event ng-binding"]')
        fixtures = [fixture.text.replace('-', 'v') for fixture in events]
        events_time = [elem.text for elem in self.driver.find_elements(By.XPATH, '//span[@ng-bind="subEvent.StrOraInizio"]')]
        home_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c1 g1 "]')]
        draw_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c2 g1 "]')]
        away_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c3 g1 "]')]
        home_or_draw_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c4 g1 "] | //div[@class="odd  r1 c4 g0 empty"]')]
        home_or_away_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c5 g1 "] | //div[@class="odd  r1 c5 g0 empty"]')]
        away_or_draw_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c6 g1 "] | //div[@class="odd  r1 c6 g0 empty"]')]
        over_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c7 g1 "] | //div[@class="odd  r1 c7 g0 empty"]')]
        under_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c8 g1 "] | //div[@class="odd  r1 c8 g0 empty"]')]
        btts = self.driver.find_element(By.XPATH, '//span[@class="ng-binding"] [text()="GG / NG"]')
        btts.click()
        sleep(5)
        for event in range(len(events)):
            try:
                event_time = events_time[event]
                fixture = fixtures[event]
                home_win = home_odds[event]
                if '1\n' in home_win:
                    home_win = home_win.replace('1\n', '')
                draw = draw_odds[event]
                if 'X\n' in draw:
                    draw = draw.replace('X\n', '')
                away_win = away_odds[event]
                if '2\n' in away_win:
                    away_win = away_win.replace('2\n', '')
                home_or_draw = home_or_draw_odds[event]
                if '1X\n' in home_or_draw:
                    home_or_draw = home_or_draw.replace('1X\n', '')
                home_or_away = home_or_away_odds[event]
                if '12\n' in home_or_away:
                    home_or_away = home_or_away.replace('12\n', '')
                away_or_draw = away_or_draw_odds[event]
                if 'X2\n' in away_or_draw:
                    away_or_draw = away_or_draw.replace('X2\n', '')
                over = over_odds[event]
                if 'Over\n' in over:
                    over = over.replace('Over\n', '')
                under = under_odds[event]
                if 'Under\n' in under:
                    under = under.replace('Under\n', '')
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
                "Bookmaker": "Bet9ja",
                "Time": event_time,
                "Fixtures": fixture,
                "1": home_win,
                "X": draw,
                "2": away_win,
            }
            data_1X2.append(data)
            data = {
                "Bookmaker": "Bet9ja",
                "Time": event_time,
                "Fixtures": fixture,
                "1X": home_or_draw,
                "12": home_or_away,
                "X2": away_or_draw,
            }
            data_double_chance.append(data)
            data = {
                "Bookmaker": "Bet9ja",
                "Time": event_time,
                "Fixtures": fixture,
                "Over": over,
                "Under": under,
            }
            data_total_goals.append(data)        
        events = self.driver.find_elements(By.XPATH, '//div[@class="Event ng-binding"]')
        fixtures = [fixture.text.replace('-', 'v') for fixture in events]
        events_time = [elem.text for elem in self.driver.find_elements(By.XPATH, '//span[@ng-bind="subEvent.StrOraInizio"]')]
        btts_gg_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c1 g1 "] | //div[@class="odd  r1 c1 g0 empty"]')]
        btts_ng_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c2 g1 "] | //div[@class="odd  r1 c2 g0 empty"]')]
        dnb = self.driver.find_element(By.XPATH, '//span[@class="ng-binding"] [text()="D N B"]')
        dnb.click()
        sleep(5)
        for event in range(len(events)):
            try:
                event_time = events_time[event]
                fixture = fixtures[event]
                btts_gg = btts_gg_odds[event]
                if 'GG\n' in btts_gg:
                    btts_gg = btts_gg.replace('GG\n', '')
                btts_ng = btts_ng_odds[event]
                if 'NG\n' in btts_ng:
                    btts_ng = btts_ng.replace('NG\n', '')
            except IndexError:
                continue
            event_time = self.validate_field(event_time)
            fixture = self.validate_field(fixture)
            btts_gg = self.validate_field(btts_gg)
            btts_ng = self.validate_field(btts_ng)
            data = {
                "Bookmaker": "Bet9ja",
                "Time": event_time,
                "Fixtures": fixture,
                "GG": btts_gg,
                "NG": btts_ng,
            }
            data_btts.append(data)
        events = self.driver.find_elements(By.XPATH, '//div[@class="Event ng-binding"]')
        fixtures = [fixture.text.replace('-', 'v') for fixture in events]
        events_time = [elem.text for elem in self.driver.find_elements(By.XPATH, '//span[@ng-bind="subEvent.StrOraInizio"]')]
        dnb_1_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c1 g1 "] | //div[@class="odd  r1 c1 g0 empty"]')]
        dnb_2_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c2 g1 "] | //div[@class="odd  r1 c2 g0 empty"]')]
        odd_even = self.driver.find_element(By.XPATH, '//span[@class="ng-binding"] [text()="ODD / EVEN"]')
        odd_even.click()
        sleep(5)
        for event in range(len(events)):
            try:
                event_time = events_time[event]
                fixture = fixtures[event]
                dnb_1 = dnb_1_odds[event]
                if '1 DNB\n' in dnb_1:
                    dnb_1 = dnb_1.replace('1 DNB\n', '')
                dnb_2 = dnb_2_odds[event]
                if '2 DNB\n' in dnb_2:
                    dnb_2 = dnb_2.replace('2 DNB\n', '')
            except IndexError:
                continue
            event_time = self.validate_field(event_time)
            fixture = self.validate_field(fixture)
            dnb_1 = self.validate_field(dnb_1)
            dnb_2 = self.validate_field(dnb_2)
            data = {
                "Bookmaker": "Bet9ja",
                "Time": event_time,
                "Fixtures": fixture,
                "1 DNB": dnb_1,
                "2 DNB": dnb_2,
            }
            data_dnb.append(data)
        events = self.driver.find_elements(By.XPATH, '//div[@class="Event ng-binding"]')
        fixtures = [fixture.text.replace('-', 'v') for fixture in events]
        events_time = [elem.text for elem in self.driver.find_elements(By.XPATH, '//span[@ng-bind="subEvent.StrOraInizio"]')]
        odd_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c1 g1 "] | //div[@class="odd  r1 c1 g0 empty"]')]
        even_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c2 g1 "] | //div[@class="odd  r1 c2 g0 empty"]')]
        for event in range(len(events)):
            try:
                event_time = events_time[event]
                fixture = fixtures[event]
                odd = odd_odds[event]
                if 'Odd\n' in odd:
                    odd = odd.replace('Odd\n', '')
                even = even_odds[event]
                if 'Even\n' in even:
                    even = even.replace('Even\n', '')
            except IndexError:
                continue
            event_time = self.validate_field(event_time)
            fixture = self.validate_field(fixture)
            odd = self.validate_field(odd)
            even = self.validate_field(even)
            data = {
                "Bookmaker": "Bet9ja",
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
